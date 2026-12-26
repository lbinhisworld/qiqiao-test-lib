#!/usr/bin/env python3
"""Deterministically merge an approved EA subgraph into the archive catalog.

Standard library only. Both --warehouse and --pkg-id are required; there is no
default warehouse, so the script never merges into the real catalog by accident.

Gate:
  pending/<pkg_id>/approval_receipt.json is the only release credential.
  decision must be "APPROVED", reviewer must be "human" or "gemini", and
  ea_subgraph_sha256 must equal the SHA-256 of the current ea_subgraph.json bytes.

Same node_id / edge_id:
  absent -> insert
  present and core columns equal (everything except source_refs_json;
  properties_json compared after JSON parse) -> append this pkg_id to the
  existing source_refs_json, de-duplicated, original order kept
  present and core differs -> roll back the whole transaction, write
  conflicts/<pkg_id>.conflict.json, leave pending untouched

Success moves pending/<pkg_id>/ to approved/<pkg_id>/ while the DB transaction
is still open, writes merge_record.json, then commits. A failed move or record
write rolls the database back and restores the directory to pending.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

PKG_RE = re.compile(r"^PKG-[0-9]+$")
SHA_RE = re.compile(r"^[0-9a-fA-F]{64}$")
LAYERS = {"L1", "L2", "L3", "L4"}
SOURCE_TYPES = {"PROJECT_DESIGN", "REVERSE_APP_PKG", "CANONICAL_PATTERN"}
STATUSES = {"LOCKED", "INFERRED", "PENDING"}
REVIEWERS = {"human", "gemini"}
REVIEW_TIME_KEYS = ("reviewed_at", "review_time", "approved_at", "reviewed_time")
TZ = timezone(timedelta(hours=8))

NODE_CORE = (
    "node_id",
    "layer",
    "node_type",
    "label",
    "domain_tag",
    "source_type",
    "status",
    "properties_json",
)
EDGE_CORE = (
    "edge_id",
    "src_node_id",
    "dst_node_id",
    "relation_type",
    "domain_tag",
    "source_type",
    "status",
    "properties_json",
)


class MergeError(Exception):
    """Refusal that must not write the database or move pending."""


class ConflictError(Exception):
    def __init__(self, conflicts: list[dict]):
        super().__init__("core content conflict")
        self.conflicts = conflicts


def now_iso() -> str:
    return datetime.now(TZ).isoformat(timespec="seconds")


def fail(message: str, code: int = 1) -> int:
    print(message, file=sys.stderr)
    return code


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_json_bytes(raw: bytes, label: str):
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise MergeError(f"{label} 不是合法 UTF-8 JSON: {exc}") from exc


def normalize_json_field(value, field: str, expect: str):
    """Return parsed JSON. expect is 'array' or 'any-non-null'."""
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise MergeError(f"{field} 不是合法 JSON 文本: {exc}") from exc
    else:
        parsed = value
    if expect == "array":
        if not isinstance(parsed, list):
            raise MergeError(f"{field} 必须是 JSON 数组或表示数组的 JSON 字符串")
    elif parsed is None:
        raise MergeError(f"{field} 不能为 null")
    return parsed


def dump_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def canonical(value) -> str:
    """Stable JSON text so key order does not matter, while true and 1 stay distinct."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def require_nonempty_str(obj: dict, key: str, where: str) -> str:
    if key not in obj:
        raise MergeError(f"{where} 缺少必填字段 {key}")
    value = obj[key]
    if not isinstance(value, str) or value.strip() == "":
        raise MergeError(f"{where} 的 {key} 必须是非空字符串")
    return value


def require_domain_tag(obj: dict, where: str) -> str:
    if "domain_tag" not in obj:
        raise MergeError(f"{where} 缺少 domain_tag")
    value = obj["domain_tag"]
    if not isinstance(value, str) or value.strip() == "":
        raise MergeError(f"{where} 的 domain_tag 为空或 null，拒绝合入")
    return value


def require_enum(obj: dict, key: str, allowed: set[str], where: str) -> str:
    value = require_nonempty_str(obj, key, where)
    if value not in allowed:
        raise MergeError(f"{where} 的 {key}={value!r} 不在允许值 {sorted(allowed)} 内")
    return value


def parse_node(obj, index: int) -> dict:
    where = f"nodes[{index}]"
    if not isinstance(obj, dict):
        raise MergeError(f"{where} 必须是对象")
    node_id = require_nonempty_str(obj, "node_id", where)
    layer = require_enum(obj, "layer", LAYERS, where)
    node_type = require_nonempty_str(obj, "node_type", where)
    if "label" not in obj or obj["label"] is None:
        label = None
    elif isinstance(obj["label"], str):
        label = obj["label"]
    else:
        raise MergeError(f"{where} 的 label 必须是字符串或 null")
    domain_tag = require_domain_tag(obj, where)
    source_type = require_enum(obj, "source_type", SOURCE_TYPES, where)
    status = require_enum(obj, "status", STATUSES, where)
    if "source_refs_json" not in obj:
        raise MergeError(f"{where} 缺少 source_refs_json")
    if "properties_json" not in obj:
        raise MergeError(f"{where} 缺少 properties_json")
    refs = normalize_json_field(obj["source_refs_json"], f"{where}.source_refs_json", "array")
    props = normalize_json_field(obj["properties_json"], f"{where}.properties_json", "any-non-null")
    return {
        "node_id": node_id,
        "layer": layer,
        "node_type": node_type,
        "label": label,
        "domain_tag": domain_tag,
        "source_type": source_type,
        "source_refs": refs,
        "status": status,
        "properties": props,
    }


def parse_edge(obj, index: int) -> dict:
    where = f"edges[{index}]"
    if not isinstance(obj, dict):
        raise MergeError(f"{where} 必须是对象")
    edge_id = require_nonempty_str(obj, "edge_id", where)
    src = require_nonempty_str(obj, "src_node_id", where)
    dst = require_nonempty_str(obj, "dst_node_id", where)
    relation = require_nonempty_str(obj, "relation_type", where)
    domain_tag = require_domain_tag(obj, where)
    source_type = require_enum(obj, "source_type", SOURCE_TYPES, where)
    status = require_enum(obj, "status", STATUSES, where)
    if "source_refs_json" not in obj:
        raise MergeError(f"{where} 缺少 source_refs_json")
    if "properties_json" not in obj:
        raise MergeError(f"{where} 缺少 properties_json")
    refs = normalize_json_field(obj["source_refs_json"], f"{where}.source_refs_json", "array")
    props = normalize_json_field(obj["properties_json"], f"{where}.properties_json", "any-non-null")
    return {
        "edge_id": edge_id,
        "src_node_id": src,
        "dst_node_id": dst,
        "relation_type": relation,
        "domain_tag": domain_tag,
        "source_type": source_type,
        "source_refs": refs,
        "status": status,
        "properties": props,
    }


def check_receipt(receipt_path: Path, subgraph_bytes: bytes) -> dict:
    if not receipt_path.is_file():
        raise MergeError(f"缺少放行凭证 {receipt_path}，拒绝合入")
    receipt = load_json_bytes(receipt_path.read_bytes(), "approval_receipt.json")
    if not isinstance(receipt, dict):
        raise MergeError("approval_receipt.json 必须是 JSON 对象，拒绝合入")
    if receipt.get("decision") != "APPROVED":
        raise MergeError(
            f"approval_receipt.json 的 decision 不是 APPROVED（实际 {receipt.get('decision')!r}），拒绝合入"
        )
    reviewer = receipt.get("reviewer")
    if reviewer not in REVIEWERS:
        raise MergeError(
            f"approval_receipt.json 的 reviewer 仅限 human 或 gemini（实际 {reviewer!r}），拒绝合入"
        )
    claimed = receipt.get("ea_subgraph_sha256")
    if not isinstance(claimed, str) or not SHA_RE.fullmatch(claimed):
        raise MergeError("approval_receipt.json 的 ea_subgraph_sha256 缺失或不是 64 位十六进制，拒绝合入")
    actual = sha256_bytes(subgraph_bytes)
    if claimed.lower() != actual:
        raise MergeError(
            "approval_receipt.json 的 ea_subgraph_sha256 与当前 ea_subgraph.json 不一致，拒绝合入"
        )
    receipt["_actual_sha256"] = actual
    return receipt


def parse_subgraph(raw: bytes, pkg_id: str) -> tuple[list[dict], list[dict]]:
    data = load_json_bytes(raw, "ea_subgraph.json")
    if not isinstance(data, dict):
        raise MergeError("ea_subgraph.json 顶层必须是对象")
    if "pkg_id" in data and data["pkg_id"] != pkg_id:
        raise MergeError(
            f"ea_subgraph.json 的 pkg_id={data['pkg_id']!r} 与 --pkg-id {pkg_id} 不一致，拒绝合入"
        )
    if "nodes" not in data or "edges" not in data:
        raise MergeError("ea_subgraph.json 必须包含 nodes 和 edges")
    if not isinstance(data["nodes"], list) or not isinstance(data["edges"], list):
        raise MergeError("ea_subgraph.json 的 nodes 和 edges 必须是数组")
    nodes = [parse_node(item, i) for i, item in enumerate(data["nodes"])]
    edges = [parse_edge(item, i) for i, item in enumerate(data["edges"])]
    node_ids = [n["node_id"] for n in nodes]
    edge_ids = [e["edge_id"] for e in edges]
    if len(node_ids) != len(set(node_ids)):
        raise MergeError("ea_subgraph.json 内存在重复 node_id，拒绝合入")
    if len(edge_ids) != len(set(edge_ids)):
        raise MergeError("ea_subgraph.json 内存在重复 edge_id，拒绝合入")
    return nodes, edges


def row_to_dict(row: sqlite3.Row) -> dict:
    return {k: row[k] for k in row.keys()}


def parse_stored_json(text: str, field: str, row_id: str):
    try:
        return json.loads(text)
    except (TypeError, json.JSONDecodeError) as exc:
        raise MergeError(f"库中 {row_id} 的 {field} 不是合法 JSON: {exc}") from exc


def core_view(record: dict, fields: tuple[str, ...], stored: bool) -> dict:
    view = {}
    for field in fields:
        if field == "properties_json":
            if stored:
                view["properties_json"] = parse_stored_json(
                    record["properties_json"], "properties_json", record.get("node_id") or record.get("edge_id")
                )
            else:
                view["properties_json"] = record["properties"]
        else:
            view[field] = record[field]
    return view


def append_pkg(existing_refs, pkg_id: str, row_id: str) -> list:
    if not isinstance(existing_refs, list):
        raise MergeError(f"库中 {row_id} 的 source_refs_json 不是 JSON 数组，无法追加 pkg_id")
    merged = list(existing_refs)
    if pkg_id not in merged:
        merged.append(pkg_id)
    return merged


def fetch_one(conn: sqlite3.Connection, sql: str, key: str):
    return conn.execute(sql, (key,)).fetchone()


def apply_nodes(conn: sqlite3.Connection, nodes: list[dict], pkg_id: str, conflicts: list[dict]) -> dict:
    stats = {"inserted": 0, "merged": 0}
    for node in nodes:
        existing = fetch_one(conn, "SELECT * FROM ea_nodes WHERE node_id = ?", node["node_id"])
        if existing is None:
            conn.execute(
                """
                INSERT INTO ea_nodes (
                    node_id, layer, node_type, label, domain_tag,
                    source_type, source_refs_json, status, properties_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    node["node_id"],
                    node["layer"],
                    node["node_type"],
                    node["label"],
                    node["domain_tag"],
                    node["source_type"],
                    dump_json(node["source_refs"]),
                    node["status"],
                    dump_json(node["properties"]),
                ),
            )
            stats["inserted"] += 1
            continue
        existing_d = row_to_dict(existing)
        old_core = core_view(existing_d, NODE_CORE, stored=True)
        new_core = core_view(node, NODE_CORE, stored=False)
        if canonical(old_core) != canonical(new_core):
            conflicts.append(
                {
                    "kind": "node",
                    "id": node["node_id"],
                    "existing_core": old_core,
                    "incoming_core": new_core,
                }
            )
            continue
        refs = append_pkg(
            parse_stored_json(existing_d["source_refs_json"], "source_refs_json", node["node_id"]),
            pkg_id,
            node["node_id"],
        )
        conn.execute(
            "UPDATE ea_nodes SET source_refs_json = ? WHERE node_id = ?",
            (dump_json(refs), node["node_id"]),
        )
        stats["merged"] += 1
    return stats


def apply_edges(conn: sqlite3.Connection, edges: list[dict], pkg_id: str, conflicts: list[dict]) -> dict:
    stats = {"inserted": 0, "merged": 0}
    for edge in edges:
        existing = fetch_one(conn, "SELECT * FROM ea_edges WHERE edge_id = ?", edge["edge_id"])
        if existing is None:
            conn.execute(
                """
                INSERT INTO ea_edges (
                    edge_id, src_node_id, dst_node_id, relation_type, domain_tag,
                    source_type, source_refs_json, status, properties_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    edge["edge_id"],
                    edge["src_node_id"],
                    edge["dst_node_id"],
                    edge["relation_type"],
                    edge["domain_tag"],
                    edge["source_type"],
                    dump_json(edge["source_refs"]),
                    edge["status"],
                    dump_json(edge["properties"]),
                ),
            )
            stats["inserted"] += 1
            continue
        existing_d = row_to_dict(existing)
        old_core = core_view(existing_d, EDGE_CORE, stored=True)
        new_core = core_view(edge, EDGE_CORE, stored=False)
        if canonical(old_core) != canonical(new_core):
            conflicts.append(
                {
                    "kind": "edge",
                    "id": edge["edge_id"],
                    "existing_core": old_core,
                    "incoming_core": new_core,
                }
            )
            continue
        refs = append_pkg(
            parse_stored_json(existing_d["source_refs_json"], "source_refs_json", edge["edge_id"]),
            pkg_id,
            edge["edge_id"],
        )
        conn.execute(
            "UPDATE ea_edges SET source_refs_json = ? WHERE edge_id = ?",
            (dump_json(refs), edge["edge_id"]),
        )
        stats["merged"] += 1
    return stats


def check_dangling(conn: sqlite3.Connection, nodes: list[dict], edges: list[dict]) -> None:
    known = {n["node_id"] for n in nodes}
    for row in conn.execute("SELECT node_id FROM ea_nodes"):
        known.add(row[0])
    dangling = []
    for edge in edges:
        missing = [end for end in (edge["src_node_id"], edge["dst_node_id"]) if end not in known]
        if missing:
            dangling.append({"edge_id": edge["edge_id"], "missing_node_ids": missing})
    if dangling:
        raise MergeError("存在悬空边，端点在本次子图和库中都不存在: " + json.dumps(dangling, ensure_ascii=False))


def review_time_from(receipt: dict):
    for key in REVIEW_TIME_KEYS:
        if key in receipt and receipt[key] not in (None, ""):
            return key, receipt[key]
    return None, None


def write_conflict(path: Path, pkg_id: str, conflicts: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "pkg_id": pkg_id,
        "detected_at": now_iso(),
        "reason": "同名 node_id 或 edge_id 的核心内容不一致，整事务已回滚，待人工裁决",
        "conflicts": conflicts,
    }
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def restore_pending(approved_dir: Path, pending_dir: Path) -> None:
    if approved_dir.exists() and not pending_dir.exists():
        os.rename(approved_dir, pending_dir)
    record = pending_dir / "merge_record.json"
    if record.exists():
        record.unlink()


def merge(warehouse: Path, pkg_id: str) -> int:
    staging = warehouse / "03_ea_staging"
    pending_dir = staging / "pending" / pkg_id
    approved_dir = staging / "approved" / pkg_id
    conflict_path = staging / "conflicts" / f"{pkg_id}.conflict.json"
    db_path = warehouse / "01_catalog.sqlite"
    subgraph_path = pending_dir / "ea_subgraph.json"
    receipt_path = pending_dir / "approval_receipt.json"

    if not warehouse.is_dir():
        raise MergeError(f"warehouse 不存在: {warehouse}")
    if not db_path.is_file():
        raise MergeError(f"找不到数据库 {db_path}")
    if pending_dir.is_symlink() or not pending_dir.is_dir():
        raise MergeError(f"待合入目录不存在或是符号链接: {pending_dir}")
    if approved_dir.exists():
        raise MergeError(f"approved/{pkg_id} 已存在，拒绝覆盖，未写库")
    if not subgraph_path.is_file():
        raise MergeError(f"缺少 {subgraph_path}，拒绝合入")

    subgraph_bytes = subgraph_path.read_bytes()
    receipt = check_receipt(receipt_path, subgraph_bytes)
    nodes, edges = parse_subgraph(subgraph_bytes, pkg_id)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    moved = False
    try:
        conn.isolation_level = None
        conn.execute("BEGIN IMMEDIATE")
        try:
            tables = {
                row[0]
                for row in conn.execute(
                    "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('ea_nodes','ea_edges')"
                )
            }
            if tables != {"ea_nodes", "ea_edges"}:
                raise MergeError("数据库缺少 ea_nodes 或 ea_edges，拒绝合入")
            check_dangling(conn, nodes, edges)
            conflicts: list[dict] = []
            node_stats = apply_nodes(conn, nodes, pkg_id, conflicts)
            edge_stats = apply_edges(conn, edges, pkg_id, conflicts)
            if conflicts:
                raise ConflictError(conflicts)

            if approved_dir.exists():
                raise MergeError(f"approved/{pkg_id} 已存在，拒绝覆盖")
            approved_dir.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.rename(pending_dir, approved_dir)
            except OSError as exc:
                raise MergeError(f"移动 pending/{pkg_id} 到 approved/{pkg_id} 失败: {exc}") from exc
            moved = True

            merged_at = now_iso()
            record = {
                "pkg_id": pkg_id,
                "reviewer": receipt["reviewer"],
                "decision": receipt["decision"],
                "ea_subgraph_sha256": receipt["_actual_sha256"],
                "merged_at": merged_at,
            }
            time_key, time_value = review_time_from(receipt)
            if time_key is not None:
                record[time_key] = time_value
            record_path = approved_dir / "merge_record.json"
            try:
                record_path.write_text(
                    json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
                )
            except OSError as exc:
                raise MergeError(f"写入 merge_record.json 失败: {exc}") from exc

            conn.execute("COMMIT")
            moved = False
        except ConflictError as exc:
            conn.execute("ROLLBACK")
            if moved:
                restore_pending(approved_dir, pending_dir)
            write_conflict(conflict_path, pkg_id, exc.conflicts)
            ids = ", ".join(f"{c['kind']}:{c['id']}" for c in exc.conflicts)
            print(
                f"同名核心内容冲突，已整事务回滚，pending 未移动。冲突明细: {conflict_path} ({ids})",
                file=sys.stderr,
            )
            return 1
        except Exception:
            try:
                conn.execute("ROLLBACK")
            except sqlite3.Error:
                pass
            if moved:
                restore_pending(approved_dir, pending_dir)
            raise
    finally:
        conn.close()

    print(
        json.dumps(
            {
                "ok": True,
                "pkg_id": pkg_id,
                "reviewer": receipt["reviewer"],
                "nodes_inserted": node_stats["inserted"],
                "nodes_merged": node_stats["merged"],
                "edges_inserted": edge_stats["inserted"],
                "edges_merged": edge_stats["merged"],
                "approved": str(approved_dir),
            },
            ensure_ascii=False,
        )
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="在 approval_receipt.json 校验通过后，把 pending 中的 EA 子图合入 01_catalog.sqlite。"
    )
    parser.add_argument("--warehouse", required=True, help="资产仓根目录，必须显式传入")
    parser.add_argument("--pkg-id", required=True, help="包编号，仅允许 PKG- 加数字")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    pkg_id = args.pkg_id
    if not PKG_RE.fullmatch(pkg_id):
        return fail(f"--pkg-id 只允许 PKG- 加数字，拒绝: {pkg_id!r}", 2)
    warehouse = Path(args.warehouse)
    try:
        return merge(warehouse, pkg_id)
    except MergeError as exc:
        return fail(str(exc))
    except sqlite3.Error as exc:
        return fail(f"数据库错误，未确认合入: {exc}")


if __name__ == "__main__":
    sys.exit(main())
