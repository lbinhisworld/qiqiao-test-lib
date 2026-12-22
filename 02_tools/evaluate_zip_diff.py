#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核心裁判：拿三方搭完导出的 .zip 与 golden_diff_ref.json 自动对账算分。

用法示例：
  python3 evaluate_zip_diff.py --golden 01_cases/L1_single_basic/BM-FORM-01/golden_diff_ref.json --export /path/to/exported.zip
  python3 evaluate_zip_diff.py --self-check --cases-dir 01_cases

说明：
- 当前没有三方导出包时，请用 --self-check：用 golden 自身结构对账，期望满分。
- 结构准确率等汇总指标的「官方加权公式」尚未由用户给出；本脚本输出可回填字段与分项命中明细。
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_export_zip(zip_path: Path) -> Dict[str, Any]:
    forms: Dict[str, dict] = {}
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        form_meta = {}
        for n in names:
            if n.endswith(".form"):
                try:
                    o = json.loads(zf.read(n))
                    form_meta[o.get("id")] = o
                except Exception:
                    pass
        for n in names:
            if not n.endswith(".field"):
                continue
            parts = list(Path(n).parts)
            try:
                form_id = parts[parts.index("form") + 1]
            except Exception:
                continue
            try:
                field_obj = json.loads(zf.read(n))
            except Exception:
                continue
            fields = []
            for f in field_obj.get("formFields") or []:
                if not isinstance(f, dict):
                    continue
                extras = f.get("extras") if isinstance(f.get("extras"), dict) else {}
                opts = extras.get("options") if isinstance(extras.get("options"), list) else None
                option_values = None
                if opts is not None:
                    option_values = [
                        {"label": (o or {}).get("label"), "value": (o or {}).get("value")}
                        for o in opts if isinstance(o, dict)
                    ]
                formula = None
                for k in ("defaultFormula", "formulaEditor"):
                    v = extras.get(k)
                    if isinstance(v, str) and v.strip():
                        formula = v.strip()
                        break
                rel_type = f.get("type") if f.get("type") in {
                    "foreignSelection", "subform", "childFormAssociation",
                    "relatedQuery", "multiFormAssociation",
                } else None
                target_ids = []
                if rel_type == "foreignSelection" and extras.get("formId"):
                    target_ids = [extras.get("formId")]
                fields.append({
                    "field_id": f.get("id"),
                    "field_name": f.get("fieldName"),
                    "title": f.get("title"),
                    "type": f.get("type"),
                    "required": bool(f.get("required") is True),
                    "option_values": option_values,
                    "has_formula": bool(formula),
                    "formula": formula,
                    "relation_type": rel_type,
                    "target_form_ids": target_ids or None,
                })
            fo = form_meta.get(form_id) or {}
            forms[form_id] = {
                "form_id": form_id,
                "form_name": fo.get("name"),
                "field_count": len(fields),
                "fields": fields,
            }
    return {"forms": forms, "form_count": len(forms)}


def index_fields(form: dict) -> Dict[str, dict]:
    out = {}
    for f in form.get("fields") or []:
        key = f.get("field_id") or f.get("field_name") or f.get("title")
        if key:
            out[str(key)] = f
    return out


def compare(golden: dict, actual_forms: Dict[str, dict]) -> Dict[str, Any]:
    g_forms = {fr["form_id"]: fr for fr in golden.get("forms") or []}
    form_hits = 0
    form_total = len(g_forms)
    field_hits = 0
    field_total = 0
    type_hits = 0
    required_hits = 0
    option_hits = 0
    option_total = 0
    relation_hits = 0
    relation_total = 0
    details = []

    for fid, gfr in g_forms.items():
        afr = actual_forms.get(fid)
        if not afr:
            details.append({"form_id": fid, "status": "missing_form"})
            field_total += len(gfr.get("fields") or [])
            continue
        form_hits += 1
        gfields = index_fields(gfr)
        afields = index_fields(afr)
        for fk, gf in gfields.items():
            field_total += 1
            af = afields.get(fk)
            if not af:
                # fallback match by title+type
                af = next(
                    (x for x in (afr.get("fields") or [])
                     if x.get("title") == gf.get("title") and x.get("type") == gf.get("type")),
                    None,
                )
            if not af:
                details.append({"form_id": fid, "field": fk, "status": "missing_field"})
                continue
            field_hits += 1
            if af.get("type") == gf.get("type"):
                type_hits += 1
            if bool(af.get("required")) == bool(gf.get("required")):
                required_hits += 1
            if gf.get("option_values") is not None:
                option_total += 1
                if af.get("option_values") == gf.get("option_values"):
                    option_hits += 1
            if gf.get("relation_type"):
                relation_total += 1
                if af.get("relation_type") == gf.get("relation_type") and (
                    set(af.get("target_form_ids") or []) == set(gf.get("target_form_ids") or [])
                    or gf.get("target_form_ids") is None
                ):
                    relation_hits += 1

    def ratio(a: int, b: int) -> float:
        return 1.0 if b == 0 else round(a / b, 6)

    # 分项结构准确率（未加权官方总分；官方公式待用户给定）
    structure_accuracy = ratio(
        form_hits + field_hits + type_hits + required_hits + option_hits + relation_hits,
        form_total + field_total + field_total + field_total + max(option_total, 0) + max(relation_total, 0)
        if False else
        # simpler primary metric: field-level type+presence
        0
    )
    # recompute cleaner primary metric
    primary_num = field_hits + type_hits + required_hits
    primary_den = field_total * 3 if field_total else 1
    structure_accuracy = ratio(primary_num, primary_den)

    return {
        "form_recall": ratio(form_hits, form_total),
        "field_recall": ratio(field_hits, field_total),
        "type_accuracy": ratio(type_hits, field_total),
        "required_accuracy": ratio(required_hits, field_total),
        "option_accuracy": ratio(option_hits, option_total) if option_total else None,
        "relation_accuracy": ratio(relation_hits, relation_total) if relation_total else None,
        "structure_accuracy": structure_accuracy,
        "counts": {
            "form_hits": form_hits,
            "form_total": form_total,
            "field_hits": field_hits,
            "field_total": field_total,
            "type_hits": type_hits,
            "required_hits": required_hits,
            "option_hits": option_hits,
            "option_total": option_total,
            "relation_hits": relation_hits,
            "relation_total": relation_total,
        },
        "details_preview": details[:50],
        "scoring_note": (
            "structure_accuracy = (field_hits + type_hits + required_hits) / (3 * field_total)；"
            "耗时及官方加权总分公式尚未由用户给出，本脚本不伪造。HITL 计次口径见 run_result.v1.schema.json；本脚本不计算 HITL。PCI 口径见 run_result.v1.schema.json，与军团司令规范 v0.1.11 §4.2 一致；本脚本不计算 PCI。"
        ),
    }


def golden_as_actual(golden: dict) -> Dict[str, dict]:
    return {fr["form_id"]: fr for fr in golden.get("forms") or []}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--golden", type=Path)
    ap.add_argument("--export", type=Path, help="三方导出的 .zip（可缺省，仅在有包时对账）")
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--cases-dir", type=Path, default=Path(__file__).resolve().parents[1] / "01_cases")
    ap.add_argument("--out", type=Path, help="可选：写出 JSON 结果")
    args = ap.parse_args()

    results = []
    if args.self_check:
        goldens = sorted(args.cases_dir.glob("**/golden_diff_ref.json"))
        if not goldens:
            print("no golden_diff_ref.json found", file=sys.stderr)
            return 2
        all_full = True
        for gpath in goldens:
            golden = load_json(gpath)
            actual = golden_as_actual(golden)
            cmp = compare(golden, actual)
            full = cmp["structure_accuracy"] == 1.0 and cmp["form_recall"] == 1.0 and cmp["field_recall"] == 1.0
            all_full = all_full and full
            results.append({
                "case_id": golden.get("case_id"),
                "mode": "self_check_golden",
                "full_score": full,
                **cmp,
            })
            print(f"{golden.get('case_id')}: structure_accuracy={cmp['structure_accuracy']} full={full}")
        payload = {"mode": "self_check", "all_full_score": all_full, "results": results}
        if args.out:
            args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"all_full_score": all_full, "n": len(results)}, ensure_ascii=False))
        return 0 if all_full else 1

    if not args.golden:
        ap.error("需要 --golden，或使用 --self-check")
    if not args.export:
        print(
            "缺少 --export。用法:\n"
            "  python3 evaluate_zip_diff.py --golden <golden_diff_ref.json> --export <exported.zip>\n"
            "  python3 evaluate_zip_diff.py --self-check --cases-dir 01_cases\n",
            file=sys.stderr,
        )
        return 2

    golden = load_json(args.golden)
    parsed = parse_export_zip(args.export)
    cmp = compare(golden, parsed["forms"])
    payload = {
        "mode": "export_diff",
        "case_id": golden.get("case_id"),
        "export_zip": str(args.export),
        **cmp,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if args.out:
        args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
