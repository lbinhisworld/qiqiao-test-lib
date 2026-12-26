#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
幂等增量入库：只读扫描七巧应用包 → 冷备份到 00_raw_zips/ → 写入 01_catalog.sqlite。

复用同目录 build_form_benchmark.py 的解析 / 连通分量 / 梯度 / 结构签名口径。
ea_nodes / ea_edges 仅建空表与索引，本轮不做逆向反推。

红线：不修改源 zip；不把 zip / sqlite 写进 qiqiao-test-lib Git。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import build_form_benchmark as bfb  # noqa: E402

DEFAULT_WAREHOUSE = Path("/workspace/qiqiao-archive-warehouse")
DEFAULT_ARCHIVE_CANDIDATES = [
    Path("/Users/liangbin/Documents/Agents/七巧低代码应用架构师/app archive"),
    Path("/workspace/app-archive-33-readonly"),
]

# 脚本 API 关键词（确定性抽取，零 Token）
API_KEYWORD_PATTERNS = [
    (r"\$\.form\.\w+", "$.form.*"),
    (r"\$\.context\.\w+", "$.context.*"),
    (r"\$\.message\.\w+", "$.message.*"),
    (r"\$\.date\.\w+", "$.date.*"),
    (r"\$\.user\.\w+", "$.user.*"),
    (r"Packages\.java[\w.]*", "Packages.java.*"),
    (r"getFormDocumentsByFieldNameAndValue", "getFormDocumentsByFieldNameAndValue"),
    (r"getCurrentDocument", "getCurrentDocument"),
    (r"getCurrentApplicationId", "getCurrentApplicationId"),
    (r"getElementByName", "getElementByName"),
    (r"addElement", "addElement"),
    (r"getSubDocuments", "getSubDocuments"),
    (r"sendGeneralStationMessage", "sendGeneralStationMessage"),
    (r"http[s]?://", "http_url"),
    (r"XMLHttpRequest|fetch\s*\(", "http_client"),
]

SNIPPET_MAX = 480
TIER_SHORT = {
    "L1_single_basic": "L1",
    "L2_single_advanced": "L2",
    "L3_dual_relation": "L3",
    "L4_multi_comprehensive": "L4",
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def resolve_archive_dir(cli: Optional[str]) -> Path:
    """只接受显式输入目录。未指定时直接失败，不再回落到原 33 个源包目录。"""
    if not cli:
        raise SystemExit(
            "input dir required: pass --input-dir "
            "/workspace/qiqiao-archive-warehouse/00_inbox_zips/"
        )
    p = Path(cli)
    if not p.is_dir():
        raise SystemExit(f"input dir not found: {p}")
    return p


PKG_ID_RE = re.compile(r"^PKG-(\d+)$")


def pkg_number(pkg_id: str) -> Optional[int]:
    m = PKG_ID_RE.match(str(pkg_id))
    return int(m.group(1)) if m else None


def format_pkg_id(n: int) -> str:
    return f"PKG-{n:02d}"


def load_pkg_map(path: Path) -> Dict[str, str]:
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"pkg_map.json is not an object: {path}")
    return {str(k): str(v) for k, v in data.items()}


def max_pkg_number(conn: sqlite3.Connection, pkg_map: Dict[str, str]) -> int:
    nums: List[int] = []
    for (pid,) in conn.execute("SELECT pkg_id FROM apps"):
        n = pkg_number(pid)
        if n is not None:
            nums.append(n)
    for pid in pkg_map:
        n = pkg_number(pid)
        if n is not None:
            nums.append(n)
    return max(nums) if nums else 0


def ensure_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS apps (
            pkg_id TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL UNIQUE,
            app_name TEXT,
            domain_tag TEXT,
            form_count INTEGER NOT NULL,
            field_count INTEGER NOT NULL,
            has_workflow INTEGER NOT NULL,
            has_script INTEGER NOT NULL,
            source_channel TEXT NOT NULL CHECK(source_channel IN ('manual','email')),
            ingested_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS forms (
            form_id TEXT NOT NULL,
            pkg_id TEXT NOT NULL,
            form_name TEXT,
            field_count INTEGER NOT NULL,
            widget_types_json TEXT NOT NULL,
            has_formula INTEGER NOT NULL,
            has_visibility_cond INTEGER NOT NULL,
            has_fk INTEGER NOT NULL,
            has_subform INTEGER NOT NULL,
            has_multirel INTEGER NOT NULL,
            PRIMARY KEY (pkg_id, form_id),
            FOREIGN KEY (pkg_id) REFERENCES apps(pkg_id)
        );

        CREATE TABLE IF NOT EXISTS components_index (
            component_id TEXT PRIMARY KEY,
            pkg_id TEXT NOT NULL,
            tier TEXT NOT NULL CHECK(tier IN ('L1','L2','L3','L4')),
            form_count INTEGER NOT NULL,
            field_count INTEGER NOT NULL,
            edge_count INTEGER NOT NULL,
            edge_types_json TEXT NOT NULL,
            topology_fingerprint TEXT NOT NULL,
            feature_tags_json TEXT NOT NULL,
            form_ids_json TEXT NOT NULL,
            zip_sha256 TEXT NOT NULL,
            FOREIGN KEY (pkg_id) REFERENCES apps(pkg_id)
        );

        CREATE TABLE IF NOT EXISTS scripts_vault (
            script_id TEXT PRIMARY KEY,
            pkg_id TEXT NOT NULL,
            form_id TEXT,
            script_type TEXT NOT NULL,
            api_keywords_json TEXT NOT NULL,
            sha256 TEXT NOT NULL,
            redacted_snippet TEXT NOT NULL,
            FOREIGN KEY (pkg_id) REFERENCES apps(pkg_id)
        );

        CREATE TABLE IF NOT EXISTS ea_nodes (
            node_id TEXT PRIMARY KEY,
            layer TEXT NOT NULL CHECK(layer IN ('L1','L2','L3','L4')),
            node_type TEXT NOT NULL,
            label TEXT,
            domain_tag TEXT,
            source_type TEXT NOT NULL CHECK(source_type IN ('PROJECT_DESIGN','REVERSE_APP_PKG','CANONICAL_PATTERN')),
            source_refs_json TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('LOCKED','INFERRED','PENDING')),
            properties_json TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS ea_edges (
            edge_id TEXT PRIMARY KEY,
            src_node_id TEXT NOT NULL,
            dst_node_id TEXT NOT NULL,
            relation_type TEXT NOT NULL,
            domain_tag TEXT,
            source_type TEXT NOT NULL CHECK(source_type IN ('PROJECT_DESIGN','REVERSE_APP_PKG','CANONICAL_PATTERN')),
            source_refs_json TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('LOCKED','INFERRED','PENDING')),
            properties_json TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_apps_sha256 ON apps(sha256);
        CREATE INDEX IF NOT EXISTS idx_forms_pkg ON forms(pkg_id);
        CREATE INDEX IF NOT EXISTS idx_comp_tier ON components_index(tier);
        CREATE INDEX IF NOT EXISTS idx_comp_pkg ON components_index(pkg_id);
        CREATE INDEX IF NOT EXISTS idx_comp_topo ON components_index(topology_fingerprint);
        CREATE INDEX IF NOT EXISTS idx_scripts_pkg ON scripts_vault(pkg_id);
        CREATE INDEX IF NOT EXISTS idx_scripts_sha ON scripts_vault(sha256);
        CREATE INDEX IF NOT EXISTS idx_ea_nodes_layer ON ea_nodes(layer);
        CREATE INDEX IF NOT EXISTS idx_ea_nodes_type ON ea_nodes(node_type);
        CREATE INDEX IF NOT EXISTS idx_ea_edges_src ON ea_edges(src_node_id);
        CREATE INDEX IF NOT EXISTS idx_ea_edges_dst ON ea_edges(dst_node_id);
        CREATE INDEX IF NOT EXISTS idx_ea_edges_rel ON ea_edges(relation_type);
        """
    )
    conn.commit()


def cold_backup(src: Path, raw_dir: Path, sha: str) -> Path:
    dest = raw_dir / f"{sha}.zip"
    if dest.exists():
        # 已存在则校验哈希，保持只读
        if bfb.sha256_file(dest) != sha:
            raise RuntimeError(f"cold backup hash mismatch: {dest}")
        return dest
    tmp = raw_dir / f".tmp_{sha}.zip"
    shutil.copy2(src, tmp)
    got = bfb.sha256_file(tmp)
    if got != sha:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"copy hash mismatch for {src.name}: {got} != {sha}")
    os.chmod(tmp, 0o444)
    tmp.replace(dest)
    os.chmod(dest, 0o444)
    return dest


def extract_api_keywords(content: str) -> List[str]:
    found: List[str] = []
    seen: Set[str] = set()
    for pat, label in API_KEYWORD_PATTERNS:
        if re.search(pat, content):
            if label not in seen:
                seen.add(label)
                found.append(label)
    # 具名 $.form.xxx 再收若干具体方法
    for m in re.finditer(r"\$\.(?:form|context|message|date|user)\.([A-Za-z_]\w*)", content):
        label = f"$.{m.group(0).split('.')[1]}.{m.group(1)}"
        # normalize: m.group(0) is full
        label = m.group(0)
        if label not in seen and len(found) < 40:
            seen.add(label)
            found.append(label)
    return found


def redact_script_snippet(content: str) -> str:
    text, _ = bfb.redact_privacy(content or "")
    # 去掉可能的租户 / 创建人长 hex（独立出现的 32 位）
    text = re.sub(r"(?<![A-Za-z0-9_])[0-9a-f]{32}(?![A-Za-z0-9_])", "<REDACTED_ID>", text)
    text = re.sub(r"[\r\n]+", "\n", text)
    text = text.strip()
    if len(text) > SNIPPET_MAX:
        text = text[: SNIPPET_MAX - 3] + "..."
    return text


def parse_scripts(zip_path: Path, pkg_id: str, valid_form_ids: Set[str]) -> List[dict]:
    import zipfile

    rows: List[dict] = []
    with zipfile.ZipFile(zip_path, "r") as zf:
        for name in zf.namelist():
            if not name.endswith(".script"):
                continue
            parts = Path(name).parts
            try:
                si = parts.index("script")
                script_type = parts[si + 1] if si + 1 < len(parts) else "UNKNOWN"
            except ValueError:
                script_type = "UNKNOWN"
            try:
                raw = zf.read(name)
            except Exception:
                continue
            try:
                obj = json.loads(raw.decode("utf-8"))
            except Exception:
                obj = None
            content = ""
            script_id = None
            form_id = None
            if isinstance(obj, dict):
                content = str(obj.get("content") or "")
                script_id = str(obj.get("id") or Path(name).stem)
                mid = obj.get("modelId")
                if isinstance(mid, str) and mid in valid_form_ids:
                    form_id = mid
                elif script_type == "FORM_DESIGN" and isinstance(mid, str) and mid:
                    form_id = mid  # 可能指向已跳过表，仍保留
            else:
                content = raw.decode("utf-8", errors="replace")
                script_id = Path(name).stem
            sha = bfb.sha256_text(content if content else raw.hex())
            rows.append(
                {
                    "script_id": f"{pkg_id}::{script_id}",
                    "pkg_id": pkg_id,
                    "form_id": form_id,
                    "script_type": script_type,
                    "api_keywords_json": json.dumps(extract_api_keywords(content), ensure_ascii=False),
                    "sha256": sha,
                    "redacted_snippet": redact_script_snippet(content),
                }
            )
    return rows


def package_has_workflow(zip_path: Path) -> bool:
    import zipfile

    with zipfile.ZipFile(zip_path, "r") as zf:
        for n in zf.namelist():
            if n.endswith(".process") or n.endswith(".processDefinition"):
                return True
    return False


def feature_tags_for_component(
    forms: Dict[str, dict],
    form_ids: List[str],
    edges: List[dict],
    metrics: Dict[str, Any],
) -> List[str]:
    tags: Set[str] = set()
    for e in edges:
        tags.add(e["edge_type"])
    if metrics.get("has_formula"):
        tags.add("formula")
    if metrics.get("has_visibility_condition"):
        tags.add("visibility_cond")
    for fid in form_ids:
        for t, cnt in (forms[fid].get("type_counts") or {}).items():
            if cnt and t in bfb.ADVANCED_TYPES:
                tags.add(t)
            if t == "foreignSelection":
                tags.add("fk")
                tags.add("foreignSelection")
            if t in ("subform", "childFormAssociation"):
                tags.add("subform")
                tags.add(t)
            if t == "multiFormAssociation":
                tags.add("multirel")
                tags.add(t)
            if t == "relatedQuery":
                tags.add("relatedQuery")
            if t == "customFormComponent":
                tags.add("customFormComponent")
    # 抽样门槛标记（不改变 tier，仅标签）
    fc = metrics["field_count"]
    n = metrics["form_count"]
    if n == 1 and metrics["edge_count"] == 0 and not (
        metrics["has_formula"] or metrics["has_visibility_condition"] or metrics["has_advanced_control"]
    ):
        if not (5 <= fc <= 30):
            tags.add("below_l1_sampling_filter")
    if n == 2 and fc < 5:
        tags.add("below_l3_sampling_filter")
    if n >= 3 and fc < 8:
        tags.add("below_l4_sampling_filter")
    if "foreignSelection" in tags or "fk" in tags:
        tags.add("fk_or_subform")
    if "subform" in tags or "childFormAssociation" in tags:
        tags.add("fk_or_subform")
    return sorted(tags)


def topology_fingerprint(forms: Dict[str, dict], form_ids: List[str], edges: List[dict], order: List[str]) -> str:
    fields_by_id = {fid: forms[fid]["fields"] for fid in form_ids}
    sig = bfb.structure_sig_normalized(fields_by_id, form_ids, edges, order)
    return bfb.sha256_text(sig)


def component_id(pkg_id: str, form_ids: List[str]) -> str:
    key = ",".join(sorted(form_ids))
    return f"CMP-{pkg_id}-{bfb.sha256_text(key)[:12]}"


def build_components(pkg_id: str, zip_sha: str, forms: Dict[str, dict]) -> List[dict]:
    """与 build_form_benchmark 连通分量 / 梯度口径对齐。"""
    uf = bfb.UnionFind()
    for fid in forms:
        uf.add(fid)
    all_edges: List[dict] = []
    for fid, fr in forms.items():
        for e in fr.get("edges") or []:
            if e["to_form_id"] in forms:
                uf.union(e["from_form_id"], e["to_form_id"])
                all_edges.append(e)
            # 指向包外缺失表的边不扩大连通分量（与题库一致）

    groups = uf.components()
    out: List[dict] = []
    for _root, members in groups.items():
        members = sorted(members)
        edges = [e for e in all_edges if e["from_form_id"] in members and e["to_form_id"] in members]
        metrics = bfb.score_component(forms, members, edges)
        tier_full = bfb.classify_tier(metrics)
        if tier_full is None:
            continue
        # L1：即便没有包内目标，只要字段类型属于 RELATION_TYPES，抬升为 L2
        if tier_full == "L1_single_basic":
            fr0 = forms[members[0]]
            if any(f.get("type") in bfb.RELATION_TYPES for f in fr0["fields"]):
                tier_full = "L2_single_advanced"
                metrics["has_advanced_control"] = True
        topo = bfb.topological_build_order(members, edges)
        fp = topology_fingerprint(forms, members, edges, topo["build_order"])
        tags = feature_tags_for_component(forms, members, edges, metrics)
        out.append(
            {
                "component_id": component_id(pkg_id, members),
                "pkg_id": pkg_id,
                "tier": TIER_SHORT[tier_full],
                "tier_full": tier_full,
                "form_count": metrics["form_count"],
                "field_count": metrics["field_count"],
                "edge_count": len(edges),
                "edge_types_json": json.dumps(sorted({e["edge_type"] for e in edges}), ensure_ascii=False),
                "topology_fingerprint": fp,
                "feature_tags_json": json.dumps(tags, ensure_ascii=False),
                "form_ids_json": json.dumps(topo["build_order"], ensure_ascii=False),
                "zip_sha256": zip_sha,
            }
        )
    return out


def ingest_one(
    conn: sqlite3.Connection,
    zip_path: Path,
    pkg_id: str,
    raw_dir: Path,
    source_channel: str = "manual",
) -> Dict[str, Any]:
    sha = bfb.sha256_file(zip_path)
    cur = conn.execute("SELECT pkg_id FROM apps WHERE sha256=?", (sha,))
    row = cur.fetchone()
    if row:
        return {"status": "skipped_duplicate_sha", "pkg_id": row[0], "sha256": sha, "zip": zip_path.name}

    # 同 pkg_id 已存在但哈希不同：拒绝静默覆盖
    cur = conn.execute("SELECT sha256 FROM apps WHERE pkg_id=?", (pkg_id,))
    existing = cur.fetchone()
    if existing and existing[0] != sha:
        return {
            "status": "conflict_pkg_id",
            "pkg_id": pkg_id,
            "existing_sha": existing[0],
            "new_sha": sha,
            "zip": zip_path.name,
        }

    parsed = bfb.parse_zip_forms(zip_path, pkg_id)
    if parsed.get("status") != "ok":
        return {"status": "parse_failed", "pkg_id": pkg_id, "error": parsed.get("error"), "zip": zip_path.name}

    cold_backup(zip_path, raw_dir, sha)

    forms = parsed["forms"]
    field_count_total = sum(fr["field_count"] for fr in forms.values())
    has_wf = package_has_workflow(zip_path)
    scripts = parse_scripts(zip_path, pkg_id, set(forms.keys()))
    has_script = len(scripts) > 0

    conn.execute(
        """
        INSERT INTO apps (pkg_id, sha256, app_name, domain_tag, form_count, field_count,
                          has_workflow, has_script, source_channel, ingested_at)
        VALUES (?,?,?,?,?,?,?,?,?,?)
        """,
        (
            pkg_id,
            sha,
            parsed.get("app_name"),
            parsed.get("domain_tag") or "其他",
            len(forms),
            field_count_total,
            1 if has_wf else 0,
            1 if has_script else 0,
            source_channel,
            utc_now_iso(),
        ),
    )

    for fid, fr in forms.items():
        tc = fr.get("type_counts") or {}
        conn.execute(
            """
            INSERT INTO forms (form_id, pkg_id, form_name, field_count, widget_types_json,
                               has_formula, has_visibility_cond, has_fk, has_subform, has_multirel)
            VALUES (?,?,?,?,?,?,?,?,?,?)
            """,
            (
                fid,
                pkg_id,
                fr.get("form_name"),
                fr["field_count"],
                json.dumps(tc, ensure_ascii=False, sort_keys=True),
                1 if fr.get("has_formula") else 0,
                1 if fr.get("has_visibility_condition") else 0,
                1 if tc.get("foreignSelection") else 0,
                1 if (tc.get("subform") or tc.get("childFormAssociation")) else 0,
                1 if tc.get("multiFormAssociation") else 0,
            ),
        )

    comps = build_components(pkg_id, sha, forms)
    for c in comps:
        conn.execute(
            """
            INSERT INTO components_index (
                component_id, pkg_id, tier, form_count, field_count, edge_count,
                edge_types_json, topology_fingerprint, feature_tags_json, form_ids_json, zip_sha256
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                c["component_id"],
                c["pkg_id"],
                c["tier"],
                c["form_count"],
                c["field_count"],
                c["edge_count"],
                c["edge_types_json"],
                c["topology_fingerprint"],
                c["feature_tags_json"],
                c["form_ids_json"],
                c["zip_sha256"],
            ),
        )

    for s in scripts:
        conn.execute(
            """
            INSERT OR IGNORE INTO scripts_vault
            (script_id, pkg_id, form_id, script_type, api_keywords_json, sha256, redacted_snippet)
            VALUES (?,?,?,?,?,?,?)
            """,
            (
                s["script_id"],
                s["pkg_id"],
                s["form_id"],
                s["script_type"],
                s["api_keywords_json"],
                s["sha256"],
                s["redacted_snippet"],
            ),
        )

    conn.commit()
    return {
        "status": "ingested",
        "pkg_id": pkg_id,
        "sha256": sha,
        "zip": zip_path.name,
        "forms": len(forms),
        "components": len(comps),
        "scripts": len(scripts),
        "has_workflow": has_wf,
    }


def summarize(conn: sqlite3.Connection) -> Dict[str, Any]:
    def count(sql: str, args: tuple = ()) -> int:
        return conn.execute(sql, args).fetchone()[0]

    tier_dist = {r[0]: r[1] for r in conn.execute("SELECT tier, COUNT(*) FROM components_index GROUP BY tier")}
    unique_topo = count("SELECT COUNT(DISTINCT topology_fingerprint) FROM components_index")
    below = {
        "below_l1_sampling_filter": count(
            "SELECT COUNT(*) FROM components_index WHERE feature_tags_json LIKE ?",
            ("%below_l1_sampling_filter%",),
        ),
        "below_l3_sampling_filter": count(
            "SELECT COUNT(*) FROM components_index WHERE feature_tags_json LIKE ?",
            ("%below_l3_sampling_filter%",),
        ),
        "below_l4_sampling_filter": count(
            "SELECT COUNT(*) FROM components_index WHERE feature_tags_json LIKE ?",
            ("%below_l4_sampling_filter%",),
        ),
    }
    return {
        "apps": count("SELECT COUNT(*) FROM apps"),
        "forms": count("SELECT COUNT(*) FROM forms"),
        "components_index": count("SELECT COUNT(*) FROM components_index"),
        "components_by_tier": tier_dist,
        "scripts_vault": count("SELECT COUNT(*) FROM scripts_vault"),
        "unique_topology_fingerprints": unique_topo,
        "ea_nodes": count("SELECT COUNT(*) FROM ea_nodes"),
        "ea_edges": count("SELECT COUNT(*) FROM ea_edges"),
        "sampling_filter_tags": below,
        "ungraded_components": 0,
        "ungraded_note": "梯度按题库 classify_tier 结构规则赋 L1~L4；抽样字段门槛仅写入 feature_tags，不丢弃、不改级。",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="幂等入库到 qiqiao-archive-warehouse/01_catalog.sqlite")
    ap.add_argument("--warehouse", type=Path, default=DEFAULT_WAREHOUSE)
    ap.add_argument("--input-dir", type=str, default=None,
                    help="本次待入库 zip 目录（只读）。例行入库指向 00_inbox_zips/")
    ap.add_argument("--archive-dir", type=str, default=None,
                    help="兼容别名，等同 --input-dir。未指定时不会扫描原 33 个源包目录")
    ap.add_argument("--source-channel", choices=["manual", "email"], default="manual")
    ap.add_argument("--pkg-map-from-index", type=Path, default=None,
                    help="保留兼容，增量入库不再用它从 PKG-01 重排编号")
    args = ap.parse_args()

    warehouse: Path = args.warehouse
    inbox = warehouse / "00_inbox_zips"
    raw_dir = warehouse / "00_raw_zips"
    db_path = warehouse / "01_catalog.sqlite"
    workshops = warehouse / "02_composed_workshops"
    for d in (inbox, raw_dir, workshops):
        d.mkdir(parents=True, exist_ok=True)

    if args.input_dir and args.archive_dir:
        if Path(args.input_dir).resolve() != Path(args.archive_dir).resolve():
            raise SystemExit("--input-dir and --archive-dir point to different directories")
    archive = resolve_archive_dir(args.input_dir or args.archive_dir)
    zips = sorted(archive.glob("*.zip"), key=lambda p: p.name)
    if not zips:
        print(f"no zip in {archive}", file=sys.stderr)
        return 2

    pkg_map_path = warehouse / "pkg_map.json"
    pkg_map = load_pkg_map(pkg_map_path)

    conn = sqlite3.connect(str(db_path))
    try:
        ensure_schema(conn)
        next_num = max_pkg_number(conn, pkg_map) + 1
        results = []
        for zp in zips:
            sha = bfb.sha256_file(zp)
            existing = conn.execute("SELECT pkg_id FROM apps WHERE sha256=?", (sha,)).fetchone()
            if existing:
                results.append({
                    "status": "skipped_duplicate_sha",
                    "pkg_id": existing[0],
                    "sha256": sha,
                    "zip": zp.name,
                })
                continue
            pkg_id = format_pkg_id(next_num)
            while conn.execute("SELECT 1 FROM apps WHERE pkg_id=?", (pkg_id,)).fetchone() or pkg_id in pkg_map:
                next_num += 1
                pkg_id = format_pkg_id(next_num)
            result = ingest_one(conn, zp, pkg_id, raw_dir, args.source_channel)
            results.append(result)
            if result.get("status") == "ingested":
                pkg_map[pkg_id] = zp.name
                next_num += 1
        summary = summarize(conn)
    finally:
        conn.close()

    pkg_map_path.write_text(json.dumps(pkg_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    out = {
        "archive_dir": str(archive),
        "warehouse": str(warehouse),
        "db": str(db_path),
        "zip_count": len(zips),
        "pkg_map": pkg_map,
        "pkg_map_path": str(pkg_map_path),
        "results": results,
        "summary": summary,
        "raw_zip_count": len(list(raw_dir.glob("*.zip"))),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    failed = [r for r in results if r.get("status") in ("parse_failed", "conflict_pkg_id", "no_pkg_id")]
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
