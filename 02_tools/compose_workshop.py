#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
按特征从 01_catalog.sqlite 组卷，导出到 02_composed_workshops/<name>/。

复用 build_form_benchmark / render_spec_md 生成 case.json / spec.md / golden_diff_ref.json。
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

import build_form_benchmark as bfb  # noqa: E402
from render_spec_md import render_case  # noqa: E402

DEFAULT_WAREHOUSE = Path("/workspace/qiqiao-archive-warehouse")

TIER_FULL = {
    "L1": "L1_single_basic",
    "L2": "L2_single_advanced",
    "L3": "L3_dual_relation",
    "L4": "L4_multi_comprehensive",
    "L1_single_basic": "L1_single_basic",
    "L2_single_advanced": "L2_single_advanced",
    "L3_dual_relation": "L3_dual_relation",
    "L4_multi_comprehensive": "L4_multi_comprehensive",
}

TIER_SHORT = {v: k for k, v in {
    "L1": "L1_single_basic",
    "L2": "L2_single_advanced",
    "L3": "L3_dual_relation",
    "L4": "L4_multi_comprehensive",
}.items()}


def utc_stamp() -> str:
    return datetime.now(timezone.utc).astimezone().strftime("%Y%m%d_%H%M%S")


def normalize_tier(t: str) -> str:
    t = t.strip()
    if t in ("L1", "L2", "L3", "L4"):
        return t
    if t in TIER_FULL:
        full = TIER_FULL[t]
        for short, fullname in (("L1", "L1_single_basic"), ("L2", "L2_single_advanced"),
                                 ("L3", "L3_dual_relation"), ("L4", "L4_multi_comprehensive")):
            if full == fullname:
                return short
    raise SystemExit(f"unknown tier: {t}")


def parse_features(raw: Optional[str]) -> List[str]:
    if not raw:
        return []
    return [x.strip() for x in raw.split(",") if x.strip()]


def row_matches_features(feature_tags_json: str, wanted: Sequence[str]) -> bool:
    if not wanted:
        return True
    try:
        tags = set(json.loads(feature_tags_json))
    except Exception:
        tags = set()
    # OR：命中任一特征即可
    return any(w in tags for w in wanted)


def load_forms_from_cold(raw_zip: Path, pkg_id: str, form_ids: List[str]) -> Dict[str, Any]:
    parsed = bfb.parse_zip_forms(raw_zip, pkg_id)
    if parsed.get("status") != "ok":
        raise RuntimeError(f"reparse failed {raw_zip}: {parsed.get('error')}")
    forms = parsed["forms"]
    missing = [f for f in form_ids if f not in forms]
    if missing:
        raise RuntimeError(f"forms missing in zip {raw_zip.name}: {missing}")
    return parsed


def materialize_case(
    case_id: str,
    tier_short: str,
    pkg_id: str,
    zip_file: str,
    domain_tag: str,
    app_name: Optional[str],
    forms: Dict[str, dict],
    form_ids: List[str],
) -> Dict[str, Any]:
    members = list(form_ids)
    mset = set(members)
    edges: List[dict] = []
    for fid in members:
        for e in forms[fid].get("edges") or []:
            if e["from_form_id"] in mset and e["to_form_id"] in mset:
                edges.append(e)
    metrics = bfb.score_component(forms, members, edges)
    topo = bfb.topological_build_order(members, edges)
    tier_full = TIER_FULL[tier_short]
    return bfb.build_case_payload(
        case_id=case_id,
        tier=tier_full,
        pkg_id=pkg_id,
        zip_file=zip_file,
        domain_tag=domain_tag,
        app_name=app_name,
        forms=forms,
        form_ids=members,
        edges=edges,
        topo=topo,
        metrics=metrics,
    )


def query_components(
    conn: sqlite3.Connection,
    tier: Optional[str],
    features: Sequence[str],
    domain: Optional[str],
    limit: int,
    dedup_topology: bool,
) -> List[dict]:
    sql = """
        SELECT c.component_id, c.pkg_id, c.tier, c.form_count, c.field_count, c.edge_count,
               c.edge_types_json, c.topology_fingerprint, c.feature_tags_json, c.form_ids_json,
               c.zip_sha256, a.app_name, a.domain_tag, a.sha256
        FROM components_index c
        JOIN apps a ON a.pkg_id = c.pkg_id
        WHERE 1=1
    """
    args: List[Any] = []
    if tier:
        sql += " AND c.tier = ?"
        args.append(tier)
    if domain:
        sql += " AND a.domain_tag = ?"
        args.append(domain)
    sql += " ORDER BY c.form_count ASC, c.field_count ASC, c.edge_count ASC, c.pkg_id ASC, c.component_id ASC"

    rows = []
    seen_topo: Set[str] = set()
    for r in conn.execute(sql, args):
        item = {
            "component_id": r[0],
            "pkg_id": r[1],
            "tier": r[2],
            "form_count": r[3],
            "field_count": r[4],
            "edge_count": r[5],
            "edge_types_json": r[6],
            "topology_fingerprint": r[7],
            "feature_tags_json": r[8],
            "form_ids_json": r[9],
            "zip_sha256": r[10],
            "app_name": r[11],
            "domain_tag": r[12],
            "app_sha256": r[13],
        }
        if not row_matches_features(item["feature_tags_json"], features):
            continue
        if dedup_topology:
            fp = item["topology_fingerprint"]
            if fp in seen_topo:
                continue
            seen_topo.add(fp)
        rows.append(item)
        if len(rows) >= limit:
            break
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="按特征组卷到 02_composed_workshops/")
    ap.add_argument("--warehouse", type=Path, default=DEFAULT_WAREHOUSE)
    ap.add_argument("--tier", type=str, default=None, help="L1|L2|L3|L4 或题库全名")
    ap.add_argument(
        "--feature",
        type=str,
        default=None,
        help="逗号分隔特征，OR 匹配 feature_tags（如 foreignSelection,subform 或 fk_or_subform）",
    )
    ap.add_argument("--domain", type=str, default=None, help="domain_tag 精确匹配")
    ap.add_argument("--limit", type=int, default=2)
    ap.add_argument("--dedup-topology", action="store_true", help="按 topology_fingerprint 去重")
    ap.add_argument("--name", type=str, default=None, help="工坊目录名；默认自动生成")
    args = ap.parse_args()

    warehouse: Path = args.warehouse
    db_path = warehouse / "01_catalog.sqlite"
    raw_dir = warehouse / "00_raw_zips"
    out_root = warehouse / "02_composed_workshops"
    if not db_path.is_file():
        print(f"missing db: {db_path}", file=sys.stderr)
        return 2

    tier = normalize_tier(args.tier) if args.tier else None
    features = parse_features(args.feature)
    name = args.name or f"ws_{(tier or 'ALL').lower()}_{utc_stamp()}"
    out_dir = out_root / name
    out_dir.mkdir(parents=True, exist_ok=True)

    pkg_map_path = warehouse / "pkg_map.json"
    pkg_map: Dict[str, str] = {}
    if pkg_map_path.is_file():
        pkg_map = json.loads(pkg_map_path.read_text(encoding="utf-8"))

    conn = sqlite3.connect(str(db_path))
    try:
        picked = query_components(conn, tier, features, args.domain, args.limit, args.dedup_topology)
        cases_meta = []
        for i, item in enumerate(picked, 1):
            case_id = f"{name}__{item['component_id']}"
            form_ids = json.loads(item["form_ids_json"])
            cold = raw_dir / f"{item['zip_sha256']}.zip"
            if not cold.is_file():
                raise SystemExit(f"cold zip missing: {cold}")
            parsed = load_forms_from_cold(cold, item["pkg_id"], form_ids)
            zip_file = pkg_map.get(item["pkg_id"]) or f"{item['zip_sha256'][:12]}.zip"
            case = materialize_case(
                case_id=case_id,
                tier_short=item["tier"],
                pkg_id=item["pkg_id"],
                zip_file=zip_file,
                domain_tag=item["domain_tag"] or "其他",
                app_name=item["app_name"],
                forms=parsed["forms"],
                form_ids=form_ids,
            )
            # 补回真实源文件名：若 pkg_map 可从环境；这里用 parse 时无法得原名，
            # 改为查同 sha 的原始名——冷备份只有 sha。在 source 增加 zip_sha256。
            case["source"]["zip_sha256"] = item["zip_sha256"]
            case["source"]["component_id"] = item["component_id"]
            case["source"]["topology_fingerprint"] = item["topology_fingerprint"]

            case_dir = out_dir / case_id
            case_dir.mkdir(parents=True, exist_ok=True)
            case_path = case_dir / "case.json"
            gref = bfb.golden_diff_ref_from_case(case)
            gref_path = case_dir / "golden_diff_ref.json"
            spec_path = case_dir / "spec.md"
            case_path.write_text(json.dumps(case, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            gref_path.write_text(json.dumps(gref, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            spec_path.write_text(render_case(case) + "\n", encoding="utf-8")

            cases_meta.append(
                {
                    "case_id": case_id,
                    "component_id": item["component_id"],
                    "pkg_id": item["pkg_id"],
                    "tier": item["tier"],
                    "domain_tag": item["domain_tag"],
                    "app_name": item["app_name"],
                    "form_ids": form_ids,
                    "form_names": case["source"]["form_names"],
                    "form_count": item["form_count"],
                    "field_count": item["field_count"],
                    "edge_count": item["edge_count"],
                    "edge_types": json.loads(item["edge_types_json"]),
                    "feature_tags": json.loads(item["feature_tags_json"]),
                    "topology_fingerprint": item["topology_fingerprint"],
                    "zip_sha256": item["zip_sha256"],
                    "paths": {
                        "case_json": str(case_path.relative_to(out_dir)),
                        "spec_md": str(spec_path.relative_to(out_dir)),
                        "golden_diff_ref": str(gref_path.relative_to(out_dir)),
                    },
                }
            )
    finally:
        conn.close()

    manifest = {
        "schema_version": "workshop_manifest.v1",
        "workshop_name": name,
        "created_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "query": {
            "tier": tier,
            "feature": features,
            "feature_match": "OR",
            "domain": args.domain,
            "limit": args.limit,
            "dedup_topology": bool(args.dedup_topology),
        },
        "case_count": len(cases_meta),
        "cases": cases_meta,
    }
    man_path = out_dir / "workshop_manifest.json"
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"workshop_dir": str(out_dir), "manifest": str(man_path), "summary": manifest}, ensure_ascii=False, indent=2))
    return 0 if cases_meta else 1


if __name__ == "__main__":
    raise SystemExit(main())
