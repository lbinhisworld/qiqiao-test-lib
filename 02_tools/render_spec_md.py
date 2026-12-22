#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""将 case.json 按固定模板渲染为去业务化 spec.md（三方拿完全相同的输入）。"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


def md_escape(s: Any) -> str:
    text = "" if s is None else str(s)
    return text.replace("|", "\\|")


def render_condition(cond: Any) -> str:
    if cond is None:
        return ""
    return "```json\n" + json.dumps(cond, ensure_ascii=False, indent=2) + "\n```"


def render_case(case: Dict[str, Any]) -> str:
    lines: List[str] = []
    lines.append(f"# {case['case_id']} 物理说明书")
    lines.append("")
    lines.append("> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。")
    lines.append("")
    lines.append("## 元信息")
    lines.append("")
    lines.append(f"- Case ID: `{case['case_id']}`")
    lines.append(f"- 梯度: `{case['tier']}`")
    src = case.get("source") or {}
    lines.append(f"- 包编号: `{src.get('pkg_id')}`")
    lines.append(f"- 源文件名: `{src.get('zip_file')}`")
    lines.append(f"- 业务域标签: `{src.get('domain_tag')}`（粗分类标签，非业务解读）")
    lines.append(f"- 表数量: {len(case.get('build_order') or [])}")
    lines.append("")
    lines.append("## 建表顺序 (build_order)")
    lines.append("")
    lines.append("被依赖的主档表排在前面。若存在环，见 `build_order_meta`。")
    lines.append("")
    for i, fid in enumerate(case.get("build_order") or [], 1):
        name = None
        for fr in case.get("forms_spec") or []:
            if fr.get("form_id") == fid:
                name = fr.get("form_name")
                break
        lines.append(f"{i}. `{fid}` / {md_escape(name)}")
    meta = case.get("build_order_meta") or {}
    if meta.get("has_cycle"):
        lines.append("")
        lines.append(f"- 环: `{json.dumps(meta.get('cycles'), ensure_ascii=False)}`")
        lines.append(f"- 环处理规则: {meta.get('cycle_rule')}")
    lines.append("")
    lines.append("## 跨表边")
    lines.append("")
    edges = case.get("edges") or []
    if not edges:
        lines.append("（无）")
    else:
        lines.append("| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |")
        lines.append("|---|---|---|---|---|")
        for e in edges:
            lines.append(
                f"| `{e.get('from_form_id')}` | `{e.get('to_form_id')}` | `{e.get('edge_type')}` | "
                f"`{e.get('via_field_id')}` | {md_escape(e.get('via_field_title'))} |"
            )
    lines.append("")
    lines.append("## 表单与字段")
    lines.append("")
    for fr in case.get("forms_spec") or []:
        lines.append(f"### 表单 `{fr.get('form_id')}` / {md_escape(fr.get('form_name'))}")
        lines.append("")
        lines.append(f"- form_type: `{fr.get('form_type')}`")
        lines.append(f"- field_count: {fr.get('field_count')}")
        lines.append("")
        lines.append("| # | field_id | field_name | title | type | type_label | required |")
        lines.append("|---:|---|---|---|---|---|---|")
        for i, f in enumerate(fr.get("fields") or [], 1):
            lines.append(
                f"| {i} | `{f.get('field_id')}` | {md_escape(f.get('field_name'))} | {md_escape(f.get('title'))} | "
                f"`{f.get('type')}` | {md_escape(f.get('type_label'))} | {str(bool(f.get('required'))).lower()} |"
            )
        lines.append("")
        for f in fr.get("fields") or []:
            details = []
            if f.get("options") is not None:
                details.append("选项枚举:")
                details.append("")
                details.append("```json")
                details.append(json.dumps(f.get("options"), ensure_ascii=False, indent=2))
                details.append("```")
            if f.get("formula"):
                details.append(f"公式原文: `{f.get('formula')}`")
            if f.get("usage_condition") is not None:
                details.append("可用/可见条件原文:")
                details.append("")
                details.append(render_condition(f.get("usage_condition")))
            if f.get("filter_conditions") is not None:
                details.append("外键过滤条件原文:")
                details.append("")
                details.append(render_condition(f.get("filter_conditions")))
            if f.get("relation"):
                rel = f["relation"]
                details.append("关联:")
                details.append(f"- relation_type: `{rel.get('relation_type')}`")
                details.append(f"- target_form_ids: `{json.dumps(rel.get('target_form_ids'), ensure_ascii=False)}`")
                details.append(f"- association_type: `{rel.get('association_type')}`")
                details.append(f"- related_field: `{rel.get('related_field')}`")
                details.append("- display_fields:")
                details.append("")
                details.append("```json")
                details.append(json.dumps(rel.get("display_fields"), ensure_ascii=False, indent=2))
                details.append("```")
                details.append("- write_mappings:")
                details.append("")
                details.append("```json")
                details.append(json.dumps(rel.get("write_mappings"), ensure_ascii=False, indent=2))
                details.append("```")
            if f.get("subform_columns"):
                details.append("子表单列:")
                details.append("")
                details.append("```json")
                details.append(json.dumps(f.get("subform_columns"), ensure_ascii=False, indent=2))
                details.append("```")
            if details:
                lines.append(f"#### 字段 `{f.get('field_id')}` / {md_escape(f.get('title'))}")
                lines.append("")
                lines.extend(details)
                lines.append("")
    lines.append("## golden_assertion 摘要")
    lines.append("")
    ga = case.get("golden_assertion") or {}
    lines.append(f"- form_count: {ga.get('form_count')}")
    lines.append(f"- edge_count: {len(case.get('edges') or [])}")
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", type=Path, help="单个 case.json")
    ap.add_argument("--cases-dir", type=Path, default=Path(__file__).resolve().parents[1] / "01_cases")
    ap.add_argument("--all", action="store_true", help="渲染 01_cases 下全部 case.json")
    args = ap.parse_args()

    paths: List[Path] = []
    if args.case:
        paths = [args.case]
    elif args.all:
        paths = sorted(args.cases_dir.glob("**/case.json"))
    else:
        ap.error("需要 --case 或 --all")

    for p in paths:
        case = json.loads(p.read_text(encoding="utf-8"))
        out = p.parent / "spec.md"
        out.write_text(render_case(case), encoding="utf-8")
        print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
