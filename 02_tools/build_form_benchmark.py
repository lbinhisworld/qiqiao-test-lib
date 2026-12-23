#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从本地七巧应用包(.zip)只读提取，按连通图切分 Case，并按 L1~L4 确定性抽样生成 01_cases/。

红线：
- 只读源 zip，不修改、不复制进仓库
- Case 描述仅物理结构，不做业务含义解读
- 跳过名称带「测试」「临时」等表（与帕累托口径一致）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict, deque
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARCHIVE = Path("/workspace/app-archive-33-readonly")
DEFAULT_OUT = ROOT / "01_cases"

SKIP_FORM_NAME_RE = re.compile(
    r"(测试|test|临时|demo|空白|空表|探针|临时表|sandbox|sample)",
    re.IGNORECASE,
)

# 与帕累托脚本一致的粗业务域标签（仅作 source.domain_tag，不做业务解读）
DOMAIN_RULES = [
    ("CRM类", re.compile(r"CRM|客户关系|客户管理", re.IGNORECASE)),
    ("设备巡检类", re.compile(r"设备|巡检|点检|EMS|预防性维护|保养", re.IGNORECASE)),
    ("项目管理类", re.compile(r"项目", re.IGNORECASE)),
]

FIELD_TYPE_LABELS = {
    "textBox": "单行文本",
    "textarea": "多行文本",
    "number": "数字",
    "date": "日期",
    "datetime": "日期时间",
    "time": "时间",
    "singleSelect": "单项选择",
    "multiSelect": "多项选择",
    "generateCode": "流水号",
    "fileupload": "附件",
    "imageUpload": "图片上传",
    "foreignSelection": "外键选择",
    "subform": "子表单",
    "childFormAssociation": "子表单关联",
    "multiFormAssociation": "多表关联",
    "relatedQuery": "关联查询",
    "singleUserSelect": "单选人员",
    "multiUserSelect": "多选人员",
    "singleDepartmentSelect": "单选部门",
    "multiDepartmentSelect": "多选部门",
    "editor": "富文本",
    "location": "定位",
    "address": "地址",
    "handwrittenSignature": "手写签名",
    "summary": "汇总",
    "aggregate": "汇总",
    "switch": "开关",
    "rate": "评分",
    "rated": "评分",
    "ocr": "OCR",
    "audio": "音频",
    "video": "视频",
    "cascadeSelection": "级联选择",
    "customFormComponent": "自定义组件",
    "aiButton": "AI按钮",
}

RELATION_TYPES = {
    "foreignSelection",
    "subform",
    "childFormAssociation",
    "relatedQuery",
    "multiFormAssociation",
}

BASIC_TYPES = {
    "textBox", "textarea", "number", "date", "datetime", "time",
    "singleSelect", "multiSelect", "generateCode", "fileupload",
    "imageUpload", "singleUserSelect", "multiUserSelect",
    "singleDepartmentSelect", "multiDepartmentSelect",
}

ADVANCED_TYPES = {
    "foreignSelection", "subform", "childFormAssociation", "relatedQuery",
    "multiFormAssociation", "editor", "location", "address",
    "handwrittenSignature", "summary", "aggregate", "switch", "rate", "rated",
    "ocr", "audio", "video", "cascadeSelection", "customFormComponent", "aiButton",
}

# 隐私片段识别：只命中「独立出现」的手机号 / 邮箱 / 身份证号。
# 数字串两侧不得紧邻字母、数字或下划线，避免把字段 ID / 表 ID（如 key_1700213101847_780506、
# tabled59e91f...）里的时间戳数字误判为手机号或身份证号。
_PII_LEFT = r"(?<![A-Za-z0-9_])"
_PII_RIGHT = r"(?![A-Za-z0-9_])"
PRIVACY_RE = re.compile(
    _PII_LEFT + r"(?:\+?86[-\s]?)?1[3-9]\d{9}" + _PII_RIGHT          # 手机号（可带 +86 前缀）
    + r"|" + r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}(?![A-Za-z0-9-])"  # 邮箱
    + r"|" + _PII_LEFT + r"(?:\d{17}[\dXx]|\d{15})" + _PII_RIGHT,   # 身份证号（18 位 / 15 位）
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def sha256_json(obj: Any) -> str:
    return sha256_text(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def jload(raw: bytes) -> Any:
    return json.loads(raw.decode("utf-8"))


def classify_domain(app_name: str) -> str:
    name = app_name or ""
    for label, pat in DOMAIN_RULES:
        if pat.search(name):
            return label
    return "其他"


def condition_has_real_rules(cond: Any) -> bool:
    if not isinstance(cond, dict):
        return False
    base = cond.get("baseConditions") or []
    if isinstance(base, list) and any(isinstance(x, list) and len(x) > 0 and any(x) for x in base):
        # nonempty nested
        for row in base:
            if isinstance(row, list) and any(
                isinstance(c, dict) and (c.get("value") not in (None, "") or c.get("field") or c.get("id"))
                for c in row
            ):
                return True
            if isinstance(row, dict) and (row.get("value") not in (None, "") or row.get("field")):
                return True
    # simpler: any non-empty baseConditions item
    if isinstance(base, list):
        for row in base:
            if isinstance(row, list) and len(row) > 0:
                # empty dicts don't count
                for c in row:
                    if isinstance(c, dict) and any(
                        v not in (None, "", [], {}) for k, v in c.items() if k not in ("conditionMode",)
                    ):
                        return True
            elif isinstance(row, dict) and row:
                return True
    adv = cond.get("advancedConditions") or []
    if isinstance(adv, list):
        for c in adv:
            if isinstance(c, dict) and (c.get("value") not in (None, "") or c.get("displayValue") not in (None, "")):
                return True
    return False


def redact_privacy(value: Any) -> Tuple[Any, bool]:
    """Replace only independently occurring PII fragments inside strings; return (value, changed)."""
    changed = False
    if isinstance(value, str):
        # 只替换命中的隐私片段本身，保留公式 / 条件 / 枚举的其余原文
        new_value, n = PRIVACY_RE.subn("<REDACTED_PII>", value)
        return new_value, n > 0
    if isinstance(value, list):
        out = []
        for x in value:
            y, c = redact_privacy(x)
            changed = changed or c
            out.append(y)
        return out, changed
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            y, c = redact_privacy(v)
            changed = changed or c
            out[k] = y
        return out, changed
    return value, False


def is_shell_or_test_form(form_obj: dict, field_count: int) -> Tuple[bool, str]:
    name = str(form_obj.get("name") or "")
    if field_count == 0:
        return True, "字段数为0"
    if SKIP_FORM_NAME_RE.search(name):
        return True, f"表单名命中跳过规则: {name}"
    return False, ""


def extract_relation_targets(ftype: str, extras: dict, current_form_id: str) -> List[str]:
    targets: List[str] = []
    if ftype == "foreignSelection":
        fid = extras.get("formId")
        if isinstance(fid, str) and fid:
            targets.append(fid)
        return targets

    perm_keys = []
    if ftype in ("subform", "childFormAssociation", "multiFormAssociation"):
        perm_keys.append("subFormPermission")
    if ftype == "relatedQuery":
        perm_keys.append("associatedFormPermission")
    # fallback common keys
    for k in ("formId", "associationFormId", "associatedFormId", "relatedFormId", "subFormId"):
        v = extras.get(k)
        if isinstance(v, str) and v:
            targets.append(v)

    for pk in perm_keys:
        perm = extras.get(pk) or {}
        if not isinstance(perm, dict):
            continue
        for op_key in ("dataViewOperations", "listViewOperations"):
            ops = perm.get(op_key) or []
            if not isinstance(ops, list):
                continue
            for op in ops:
                if not isinstance(op, dict):
                    continue
                fid = op.get("formId")
                if isinstance(fid, str) and fid:
                    targets.append(fid)

    # unique, exclude self for connectivity (self-loop doesn't connect other forms)
    out = []
    seen = set()
    for t in targets:
        if t == current_form_id:
            continue
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def extract_display_fields(ftype: str, extras: dict) -> List[Dict[str, Any]]:
    raw = None
    if ftype == "foreignSelection":
        pra = extras.get("passingAssociatedFields") or {}
        if isinstance(pra, dict):
            raw = pra.get("showRelatedFields") or extras.get("selectField") or []
        else:
            raw = extras.get("selectField") or []
    elif ftype in ("subform", "childFormAssociation", "multiFormAssociation"):
        raw = extras.get("subFormDisplayFields") or []
    elif ftype == "relatedQuery":
        raw = extras.get("associatedDisplayFields") or extras.get("displayFields") or extras.get("subFormDisplayFields") or []
    if not isinstance(raw, list):
        return []
    out = []
    for x in raw:
        if isinstance(x, dict):
            out.append({
                "id": x.get("id"),
                "widgetType": x.get("widgetType") or x.get("type"),
                "permissionType": x.get("permissionType"),
                "title": x.get("title") or x.get("name") or x.get("label"),
                "fieldName": x.get("fieldName"),
            })
        elif isinstance(x, str):
            out.append({"id": x})
    return out


def extract_write_mapping(extras: dict) -> List[Dict[str, Any]]:
    pra = extras.get("passingAssociatedFields") or {}
    if not isinstance(pra, dict):
        return []
    wr = pra.get("writeRelatedFields") or []
    if not isinstance(wr, list):
        return []
    out = []
    for x in wr:
        if not isinstance(x, dict):
            continue
        item = {
            "thisFormField": x.get("thisFormField"),
            "associationTableField": x.get("associationTableField"),
            "userField": x.get("userField"),
        }
        if any(item.values()):
            out.append(item)
    return out


def extract_options(extras: dict) -> List[Dict[str, Any]]:
    opts = extras.get("options")
    if not isinstance(opts, list):
        return []
    out = []
    for o in opts:
        if not isinstance(o, dict):
            continue
        label, c1 = redact_privacy(o.get("label"))
        value, c2 = redact_privacy(o.get("value"))
        out.append({
            "label": label,
            "value": value,
            "isDefault": o.get("isDefault"),
            "redacted": bool(c1 or c2),
        })
    return out


def extract_formula(extras: dict) -> Optional[str]:
    parts = []
    for k in ("defaultFormula", "formulaEditor", "defaultFontFormula"):
        v = extras.get(k)
        if isinstance(v, str) and v.strip():
            parts.append(v.strip())
    if extras.get("defaultType") == "formula" and not parts:
        dv = extras.get("defaultValue")
        if isinstance(dv, str) and dv.strip():
            parts.append(dv.strip())
    if not parts:
        return None
    text = " | ".join(parts)
    text, _ = redact_privacy(text)
    return text


def extract_condition_raw(cond: Any) -> Any:
    if not isinstance(cond, dict):
        return None
    if not condition_has_real_rules(cond):
        return None
    cleaned, _ = redact_privacy(cond)
    return cleaned


def parse_zip_forms(zip_path: Path, pkg_id: str) -> Dict[str, Any]:
    result: Dict[str, Any] = {
        "pkg_id": pkg_id,
        "zip_file": zip_path.name,
        "zip_sha256": sha256_file(zip_path),
        "app_id": None,
        "app_name": None,
        "domain_tag": "其他",
        "forms": {},  # form_id -> form dict
        "skipped": [],
        "status": "ok",
        "error": None,
    }
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = zf.namelist()
            app_files = [n for n in names if Path(n).suffix.lower() == ".application"]
            if not app_files:
                result["status"] = "failed"
                result["error"] = "no .application"
                return result
            app = jload(zf.read(app_files[0]))
            result["app_id"] = str(app.get("id") or zip_path.stem)
            app_name = str(app.get("name") or "")
            result["domain_tag"] = classify_domain(app_name)
            # 应用元数据名称：取包内 main.application 的 name 字段；缺失或空白则为 None（导出为 null）
            _meta_name = app.get("name")
            result["app_name"] = _meta_name.strip() if isinstance(_meta_name, str) and _meta_name.strip() else None

            forms_meta: Dict[str, dict] = {}
            for n in names:
                if Path(n).suffix.lower() != ".form":
                    continue
                try:
                    obj = jload(zf.read(n))
                except Exception:
                    continue
                fid = obj.get("id")
                if fid:
                    forms_meta[str(fid)] = obj

            for n in names:
                if Path(n).suffix.lower() != ".field":
                    continue
                parts = list(Path(n).parts)
                try:
                    fi = parts.index("form")
                    form_id = parts[fi + 1]
                except Exception:
                    continue
                form_obj = forms_meta.get(form_id) or {"id": form_id, "name": form_id}
                try:
                    field_obj = jload(zf.read(n))
                except Exception:
                    continue
                field_list = field_obj.get("formFields") or []
                if not isinstance(field_list, list):
                    field_list = []
                skip, reason = is_shell_or_test_form(form_obj, len(field_list))
                if skip:
                    result["skipped"].append({
                        "form_id": form_obj.get("id"),
                        "form_name": form_obj.get("name"),
                        "field_count": len(field_list),
                        "reason": reason,
                    })
                    continue

                fields_out = []
                edges = []  # (src, dst, edge_type, field_id)
                has_formula = False
                has_visibility = False
                type_counter: Counter = Counter()

                for f in field_list:
                    if not isinstance(f, dict):
                        continue
                    ftype = str(f.get("type") or "UNKNOWN")
                    type_counter[ftype] += 1
                    extras = f.get("extras") if isinstance(f.get("extras"), dict) else {}
                    formula = extract_formula(extras)
                    if formula:
                        has_formula = True
                    usage_raw = extract_condition_raw(extras.get("usageCondition"))
                    if usage_raw is not None or extras.get("showLinkage") is True:
                        # showLinkage alone may be scaffold; only count real usageCondition
                        if usage_raw is not None:
                            has_visibility = True

                    field_spec: Dict[str, Any] = {
                        "field_id": f.get("id"),
                        "field_name": f.get("fieldName"),
                        "title": f.get("title"),
                        "type": ftype,
                        "type_label": FIELD_TYPE_LABELS.get(ftype, ftype),
                        "required": bool(f.get("required") is True),
                    }
                    if ftype in ("singleSelect", "multiSelect"):
                        field_spec["options"] = extract_options(extras)
                        field_spec["select_mode"] = extras.get("selectMode")
                    if formula:
                        field_spec["formula"] = formula
                    if usage_raw is not None:
                        field_spec["usage_condition"] = usage_raw
                    filter_raw = extract_condition_raw(extras.get("filterConditions"))
                    if ftype == "foreignSelection" and filter_raw is not None:
                        field_spec["filter_conditions"] = filter_raw

                    if ftype in RELATION_TYPES:
                        targets = extract_relation_targets(ftype, extras, form_id)
                        field_spec["relation"] = {
                            "relation_type": ftype,
                            "target_form_ids": targets,
                            "association_type": extras.get("associationType"),
                            "related_field": extras.get("relatedField"),
                            "display_fields": extract_display_fields(ftype, extras),
                            "write_mappings": extract_write_mapping(extras),
                        }
                        for t in targets:
                            edges.append({
                                "from_form_id": form_id,
                                "to_form_id": t,
                                "via_field_id": f.get("id"),
                                "via_field_title": f.get("title"),
                                "edge_type": ftype,
                            })

                    # children of subform (inline columns)
                    children = f.get("children")
                    if isinstance(children, list) and children and ftype in ("subform", "childFormAssociation", "multiFormAssociation"):
                        child_cols = []
                        for c in children:
                            if not isinstance(c, dict):
                                continue
                            child_cols.append({
                                "field_id": c.get("id"),
                                "field_name": c.get("fieldName"),
                                "title": c.get("title"),
                                "type": c.get("type"),
                                "required": bool(c.get("required") is True),
                            })
                        field_spec["subform_columns"] = child_cols

                    fields_out.append(field_spec)

                result["forms"][form_id] = {
                    "form_id": form_id,
                    "form_name": form_obj.get("name"),
                    "form_type": form_obj.get("formType"),
                    "field_count": len(fields_out),
                    "fields": fields_out,
                    "edges": edges,
                    "has_formula": has_formula,
                    "has_visibility_condition": has_visibility,
                    "type_counts": dict(type_counter),
                    "has_advanced_control": any(t in ADVANCED_TYPES for t in type_counter),
                    "pkg_id": pkg_id,
                    "domain_tag": result["domain_tag"],
                    "app_name": result["app_name"],
                    "zip_file": zip_path.name,
                }
    except Exception as e:
        result["status"] = "failed"
        result["error"] = f"{type(e).__name__}: {e}"
    return result


class UnionFind:
    def __init__(self) -> None:
        self.p: Dict[str, str] = {}

    def add(self, x: str) -> None:
        if x not in self.p:
            self.p[x] = x

    def find(self, x: str) -> str:
        self.add(x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a: str, b: str) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[rb] = ra

    def components(self) -> Dict[str, List[str]]:
        groups: Dict[str, List[str]] = defaultdict(list)
        for x in self.p:
            groups[self.find(x)].append(x)
        return dict(groups)


def topological_build_order(form_ids: List[str], edges: List[dict]) -> Dict[str, Any]:
    """被依赖的主档排在前面：若 A 外键指向 B，则 B 先于 A。"""
    nodes = list(form_ids)
    node_set = set(nodes)
    preds: Dict[str, Set[str]] = {n: set() for n in nodes}  # n depends on these
    succs: Dict[str, Set[str]] = {n: set() for n in nodes}
    for e in edges:
        a, b = e["from_form_id"], e["to_form_id"]
        if a in node_set and b in node_set and a != b:
            # a depends on b
            preds[a].add(b)
            succs[b].add(a)

    indeg = {n: len(preds[n]) for n in nodes}
    q = deque(sorted([n for n in nodes if indeg[n] == 0]))
    order: List[str] = []
    while q:
        n = q.popleft()
        order.append(n)
        for m in sorted(succs[n]):
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)

    cycles: List[List[str]] = []
    if len(order) != len(nodes):
        remaining = [n for n in nodes if n not in order]
        # extract cycle hints via DFS
        visited = set()
        stack = []
        stack_set = set()

        def dfs(u: str) -> None:
            if u in stack_set:
                i = stack.index(u)
                cycles.append(stack[i:] + [u])
                return
            if u in visited:
                return
            visited.add(u)
            stack.append(u)
            stack_set.add(u)
            for v in sorted(preds[u]):
                if v in remaining:
                    dfs(v)
            stack.pop()
            stack_set.discard(u)

        for r in remaining:
            dfs(r)
        # executable rule: append remaining sorted by form_id after acyclic prefix
        order = order + sorted(remaining)

    return {
        "build_order": order,
        "has_cycle": len(cycles) > 0,
        "cycles": cycles[:10],
        "cycle_rule": (
            "检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；"
            "执行方需允许环内表先建空壳再回填关联。"
            if cycles else None
        ),
    }


def score_component(forms: Dict[str, dict], form_ids: List[str], edges: List[dict]) -> Dict[str, Any]:
    field_count = sum(forms[f]["field_count"] for f in form_ids)
    has_formula = any(forms[f]["has_formula"] for f in form_ids)
    has_vis = any(forms[f]["has_visibility_condition"] for f in form_ids)
    has_adv = any(forms[f]["has_advanced_control"] for f in form_ids)
    rel_edge_types = sorted({e["edge_type"] for e in edges})
    n = len(form_ids)
    return {
        "form_count": n,
        "field_count": field_count,
        "edge_count": len(edges),
        "has_formula": has_formula,
        "has_visibility_condition": has_vis,
        "has_advanced_control": has_adv,
        "relation_edge_types": rel_edge_types,
        "is_advanced_single": n == 1 and (has_formula or has_vis or has_adv or any(
            t in ADVANCED_TYPES for f in form_ids for t in forms[f]["type_counts"]
        )),
    }


def classify_tier(metrics: Dict[str, Any]) -> Optional[str]:
    """
    本次构建采用的阈值（非用户另行给定数字）：
    - L1_single_basic: 1 表，无跨表边，无公式，无可用/可见条件，无 ADVANCED_TYPES 控件
    - L2_single_advanced: 1 表，无跨表边，但有公式或可见条件或高级控件
    - L3_dual_relation: 恰好 2 表且存在跨表边
    - L4_multi_comprehensive: >=3 表且存在跨表边
    """
    n = metrics["form_count"]
    if n == 1:
        if metrics["edge_count"] > 0:
            # single form with edge to missing/external form — treat as advanced single if target absent
            return "L2_single_advanced"
        if metrics["has_formula"] or metrics["has_visibility_condition"] or metrics["has_advanced_control"]:
            return "L2_single_advanced"
        return "L1_single_basic"
    if n == 2:
        return "L3_dual_relation"
    if n >= 3:
        return "L4_multi_comprehensive"
    return None


def deterministic_key(pkg_id: str, form_ids: List[str], metrics: Dict[str, Any]) -> Tuple:
    # sort key for stable sampling
    return (
        metrics["form_count"],
        metrics["field_count"],
        metrics["edge_count"],
        pkg_id,
        ",".join(sorted(form_ids)),
    )


def build_case_payload(
    case_id: str,
    tier: str,
    pkg_id: str,
    zip_file: str,
    domain_tag: str,
    app_name: Optional[str],
    forms: Dict[str, dict],
    form_ids: List[str],
    edges: List[dict],
    topo: Dict[str, Any],
    metrics: Dict[str, Any],
) -> Dict[str, Any]:
    forms_spec = []
    for fid in topo["build_order"]:
        fr = forms[fid]
        forms_spec.append({
            "form_id": fr["form_id"],
            "form_name": fr["form_name"],
            "form_type": fr.get("form_type"),
            "field_count": fr["field_count"],
            "fields": fr["fields"],
        })

    golden_assertion = {
        "form_count": len(form_ids),
        "forms": [
            {
                "form_id": fr["form_id"],
                "form_name": fr["form_name"],
                "field_count": fr["field_count"],
                "fields": [
                    {
                        "field_id": f["field_id"],
                        "field_name": f.get("field_name"),
                        "title": f.get("title"),
                        "type": f.get("type"),
                        "required": f.get("required"),
                        "options": f.get("options"),
                        "formula": f.get("formula"),
                        "relation": (
                            {
                                "relation_type": f["relation"]["relation_type"],
                                "target_form_ids": f["relation"]["target_form_ids"],
                                "display_fields": f["relation"]["display_fields"],
                                "write_mappings": f["relation"]["write_mappings"],
                            }
                            if f.get("relation") else None
                        ),
                    }
                    for f in fr["fields"]
                ],
            }
            for fr in (forms[fid] for fid in topo["build_order"])
        ],
        "edges": edges,
        "build_order": topo["build_order"],
    }

    return {
        "schema_version": "case.v1",
        "case_id": case_id,
        "tier": tier,
        "source": {
            "pkg_id": pkg_id,
            "zip_file": zip_file,
            "domain_tag": domain_tag,
            "app_name": app_name,
            "form_ids": [forms[f]["form_id"] for f in topo["build_order"]],
            "form_names": [forms[f]["form_name"] for f in topo["build_order"]],
        },
        "metrics": metrics,
        "build_order": topo["build_order"],
        "build_order_meta": {
            "has_cycle": topo["has_cycle"],
            "cycles": topo["cycles"],
            "cycle_rule": topo["cycle_rule"],
        },
        "edges": edges,
        "forms_spec": forms_spec,
        "golden_assertion": golden_assertion,
    }


def golden_diff_ref_from_case(case: Dict[str, Any]) -> Dict[str, Any]:
    """精简标准答案，供导出 zip 静态 Diff。"""
    forms = []
    for fr in case["golden_assertion"]["forms"]:
        forms.append({
            "form_id": fr["form_id"],
            "form_name": fr["form_name"],
            "field_count": fr["field_count"],
            "fields": [
                {
                    "field_id": f["field_id"],
                    "field_name": f.get("field_name"),
                    "title": f.get("title"),
                    "type": f.get("type"),
                    "required": f.get("required"),
                    "option_values": (
                        [{"label": o.get("label"), "value": o.get("value")} for o in (f.get("options") or [])]
                        if f.get("options") is not None else None
                    ),
                    "has_formula": bool(f.get("formula")),
                    "formula": f.get("formula"),
                    "relation_type": (f.get("relation") or {}).get("relation_type") if f.get("relation") else None,
                    "target_form_ids": (f.get("relation") or {}).get("target_form_ids") if f.get("relation") else None,
                }
                for f in fr["fields"]
            ],
        })
    return {
        "schema_version": "golden_diff_ref.v1",
        "case_id": case["case_id"],
        "build_order": case["build_order"],
        "form_count": case["golden_assertion"]["form_count"],
        "forms": forms,
        "edge_count": len(case.get("edges") or []),
        "edges": [
            {
                "from_form_id": e["from_form_id"],
                "to_form_id": e["to_form_id"],
                "edge_type": e["edge_type"],
                "via_field_id": e.get("via_field_id"),
            }
            for e in (case.get("edges") or [])
        ],
    }


# ---- L3/L4 追加选题的结构去重（忽略源 ID 差异，且不依赖 build_order 中并列分支的先后）----
_SRC_ID_RE = re.compile(
    r"table[0-9a-f]{24,32}|key_\d+_\d+|col_\d+_\d+|(?<![0-9A-Za-z_])[0-9a-f]{24,32}(?![0-9A-Za-z_])"
)


def _norm_ids(x: Any) -> Any:
    if isinstance(x, str):
        return _SRC_ID_RE.sub("<ID>", x)
    if isinstance(x, list):
        return [_norm_ids(v) for v in x]
    if isinstance(x, dict):
        return {k: _norm_ids(v) for k, v in x.items()}
    return x


def _ordered_structure_sig(fields_by_id: Dict[str, list], order: List[str], edges: List[dict]) -> str:
    """按给定表顺序生成结构签名：字段名、类型、必填、选项、公式、可见/可用条件、外键过滤、
    关联类型与目标、显示/写入映射、子表关系；公式与条件中的源 ID 归一化；
    关联目标表与关联字段改写为「表在顺序中的位置 + 字段名 + 类型」。"""
    pos = {fid: i for i, fid in enumerate(order)}
    fmap = {}
    for fid in order:
        for f in fields_by_id[fid]:
            fmap[f["field_id"]] = [pos[fid], f.get("field_name"), f.get("type")]

    def ref_field(k: Any) -> Any:
        if k in (None, ""):
            return k
        return fmap.get(k, "<EXT>")

    def ref_form(t: Any) -> Any:
        return pos.get(t, "<EXT>")

    out_forms = []
    for fid in order:
        rows = []
        for f in fields_by_id[fid]:
            rel = f.get("relation")
            relsig = None
            if rel:
                relsig = {
                    "relation_type": rel.get("relation_type"),
                    "targets": [ref_form(t) for t in (rel.get("target_form_ids") or [])],
                    "association_type": rel.get("association_type"),
                    "related_field": ref_field(rel.get("related_field")),
                    "display_fields": [
                        {
                            "field": ref_field(df.get("id")),
                            "widgetType": df.get("widgetType"),
                            "permissionType": df.get("permissionType"),
                        }
                        for df in (rel.get("display_fields") or [])
                    ],
                    "write_mappings": [
                        {
                            k: (ref_field(v) if isinstance(v, str) and (v.startswith("key_") or v.startswith("col_")) else _norm_ids(v))
                            for k, v in wm.items()
                        }
                        for wm in (rel.get("write_mappings") or [])
                    ],
                }
            rows.append({
                "field_name": f.get("field_name"),
                "type": f.get("type"),
                "required": f.get("required"),
                "options": _norm_ids(f.get("options")),
                "formula": _norm_ids(f.get("formula")),
                "usage_condition": _norm_ids(f.get("usage_condition")),
                "filter_conditions": _norm_ids(f.get("filter_conditions")),
                "relation": relsig,
            })
        out_forms.append(rows)
    es = sorted(
        [
            [
                pos.get(e["from_form_id"], "<EXT>"),
                pos.get(e["to_form_id"], "<EXT>"),
                e["edge_type"],
                (fmap.get(e.get("via_field_id")) or [None, None])[1],
            ]
            for e in edges
        ],
        key=lambda x: json.dumps(x, ensure_ascii=False),
    )
    return json.dumps({"forms": out_forms, "edges": es}, ensure_ascii=False, sort_keys=True)


def structure_sig_normalized(fields_by_id: Dict[str, list], ids: List[str], edges: List[dict], order: List[str]) -> str:
    """与表顺序无关的结构签名：先按图结构给各表着色分组，再枚举同组内表的排列，取字典序最小签名。
    排列数过大时退回按 build_order 的签名。"""
    import itertools
    import math

    def h(x: str) -> str:
        return hashlib.sha1(x.encode("utf-8")).hexdigest()[:16]

    col = {
        fid: h(json.dumps([[f.get("field_name"), f.get("type"), f.get("required")] for f in fields_by_id[fid]], ensure_ascii=False))
        for fid in ids
    }
    idset = set(ids)
    for _ in range(len(ids) + 1):
        new = {}
        for fid in ids:
            nb = sorted(
                [("out", e["edge_type"], col[e["to_form_id"]]) for e in edges if e["from_form_id"] == fid and e["to_form_id"] in idset]
                + [("in", e["edge_type"], col[e["from_form_id"]]) for e in edges if e["to_form_id"] == fid and e["from_form_id"] in idset],
                key=repr,
            )
            new[fid] = h(json.dumps([col[fid], nb], ensure_ascii=False))
        col = new
    classes: Dict[str, List[str]] = {}
    for fid in ids:
        classes.setdefault(col[fid], []).append(fid)
    keys = sorted(classes)
    total = 1
    for k in keys:
        total *= math.factorial(len(classes[k]))
    if total > 200000:
        return "FALLBACK:" + _ordered_structure_sig(fields_by_id, order, edges)
    best = None
    for combo in itertools.product(*[list(itertools.permutations(classes[k])) for k in keys]):
        o = [f for grp in combo for f in grp]
        s = _ordered_structure_sig(fields_by_id, o, edges)
        if best is None or s < best:
            best = s
    return best or ""


TIER_DIRS = {
    "L1_single_basic": "L1_single_basic",
    "L2_single_advanced": "L2_single_advanced",
    "L3_dual_relation": "L3_dual_relation",
    "L4_multi_comprehensive": "L4_multi_comprehensive",
}

CASE_IDS = {
    # L1 扩充至 10 个：保留 BM-FORM-01/02，追加 BM-FORM-09..BM-FORM-16（不重排 03..08）
    "L1_single_basic": ["BM-FORM-01", "BM-FORM-02"] + [f"BM-FORM-{i:02d}" for i in range(9, 17)],
    # L2 扩充至 10 个：保留 BM-FORM-03/04，追加 BM-FORM-17..BM-FORM-24（不占用或重排已有编号）
    "L2_single_advanced": ["BM-FORM-03", "BM-FORM-04"] + [f"BM-FORM-{i:02d}" for i in range(17, 25)],
    # L3 扩充至 10 个：保留 BM-FORM-05/06，追加 BM-FORM-25..BM-FORM-32
    "L3_dual_relation": ["BM-FORM-05", "BM-FORM-06"] + [f"BM-FORM-{i:02d}" for i in range(25, 33)],
    # L4 扩充至 10 个：保留 BM-FORM-07/08，追加 BM-FORM-33..BM-FORM-40
    "L4_multi_comprehensive": ["BM-FORM-07", "BM-FORM-08"] + [f"BM-FORM-{i:02d}" for i in range(33, 41)],
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--archive", type=Path, default=DEFAULT_ARCHIVE)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--repo-root", type=Path, default=ROOT)
    ap.add_argument("--stats-out", type=Path, default=None)
    args = ap.parse_args()

    archive: Path = args.archive.resolve()
    out_dir: Path = args.out.resolve()
    args.repo_root = args.repo_root.resolve()
    zips = sorted(archive.glob("*.zip"))
    if len(zips) != 33:
        print(f"WARN: expected 33 zips, found {len(zips)}", file=sys.stderr)

    pkg_map = {}
    all_forms_global: Dict[str, dict] = {}  # key: pkg_id::form_id
    skipped_total = 0
    apps_ok = 0
    parse_results = []

    for i, zp in enumerate(zips, 1):
        pkg_id = f"PKG-{i:02d}"
        pkg_map[pkg_id] = zp.name
        parsed = parse_zip_forms(zp, pkg_id)
        parse_results.append({
            "pkg_id": pkg_id,
            "zip_file": zp.name,
            "status": parsed["status"],
            "domain_tag": parsed.get("domain_tag"),
            "form_count": len(parsed.get("forms") or {}),
            "skipped_count": len(parsed.get("skipped") or []),
            "error": parsed.get("error"),
        })
        if parsed["status"] != "ok":
            print(f"FAIL {pkg_id} {zp.name}: {parsed['error']}", file=sys.stderr)
            continue
        apps_ok += 1
        skipped_total += len(parsed["skipped"])
        for fid, fr in parsed["forms"].items():
            all_forms_global[f"{pkg_id}::{fid}"] = fr

    # Connected components per package (relations only within same package)
    candidates: Dict[str, List[dict]] = {t: [] for t in TIER_DIRS}

    for pkg_id in sorted({k.split("::")[0] for k in all_forms_global}):
        forms = {fid.split("::", 1)[1]: all_forms_global[fid] for fid in all_forms_global if fid.startswith(pkg_id + "::")}
        uf = UnionFind()
        for fid in forms:
            uf.add(fid)
        all_edges = []
        for fid, fr in forms.items():
            for e in fr["edges"]:
                # only connect if target exists in this package's valid forms
                if e["to_form_id"] in forms:
                    uf.union(e["from_form_id"], e["to_form_id"])
                    all_edges.append(e)
                # edges to missing forms are kept on the field but don't enlarge component

        comps = uf.components()
        for root, members in comps.items():
            members = sorted(members)
            edges = [e for e in all_edges if e["from_form_id"] in members and e["to_form_id"] in members]
            topo = topological_build_order(members, edges)
            metrics = score_component(forms, members, edges)
            tier = classify_tier(metrics)
            if not tier:
                continue
            # For L1: reject if any relation-type field exists even without in-package target
            if tier == "L1_single_basic":
                fr = forms[members[0]]
                if any(f.get("type") in RELATION_TYPES for f in fr["fields"]):
                    tier = "L2_single_advanced"
                    metrics["has_advanced_control"] = True
            cand = {
                "pkg_id": pkg_id,
                "zip_file": forms[members[0]]["zip_file"],
                "domain_tag": forms[members[0]]["domain_tag"],
                "app_name": forms[members[0]].get("app_name"),
                "form_ids": members,
                "forms": {m: forms[m] for m in members},
                "edges": edges,
                "topo": topo,
                "metrics": metrics,
                "tier": tier,
                "key": deterministic_key(pkg_id, members, metrics),
            }
            candidates[tier].append(cand)

    for t in candidates:
        candidates[t].sort(key=lambda c: c["key"])

    # Sample: prefer diversity across packages; take first N unique pkgs per tier
    # N = 各梯度编号数（L1~L4 均为 10）。每个梯度先按原规则取前 2 个，
    # 再按同一排序继续补足到 N：优先尚未用于该梯度的不同 pkg_id，不足时再按序从同一包补足；
    # 已被任何已选 Case 使用的同一张表（同 pkg_id + form_id）不再选取。
    selected: List[dict] = []
    selection_log = {}
    base_picks: Dict[str, list] = {}
    def sample_pool(tier: str, pool: list) -> list:
        """确定性抽样过滤（本次构建采用，非用户另行给定数字）。"""
        items = list(pool)
        if tier == "L1_single_basic":
            # 避免 1~2 字段过薄题；保留足够候选（解析时 L1 且 field_count>=5 约 70+）
            items = [c for c in items if 5 <= c["metrics"]["field_count"] <= 30]
        elif tier == "L2_single_advanced":
            # 优先：有公式或真实可见条件；其次 field_count>=5 的高级单表
            primary = [
                c for c in items
                if c["metrics"]["field_count"] >= 5
                and (c["metrics"]["has_formula"] or c["metrics"]["has_visibility_condition"])
            ]
            secondary = [
                c for c in items
                if c["metrics"]["field_count"] >= 5
                and c not in primary
            ]
            items = primary + secondary
        elif tier == "L3_dual_relation":
            items = [c for c in items if c["metrics"]["field_count"] >= 5]
        elif tier == "L4_multi_comprehensive":
            # 多表综合：至少 3 表且总字段数不太小
            items = [c for c in items if c["metrics"]["field_count"] >= 8]
        return items

    for tier, ids in CASE_IDS.items():
        raw_pool = candidates[tier]
        pool = sample_pool(tier, raw_pool)
        picked = []
        used_pkgs = set()
        for c in pool:
            if c["pkg_id"] in used_pkgs:
                continue
            picked.append(c)
            used_pkgs.add(c["pkg_id"])
            if len(picked) >= 2:
                break
        # if not enough diverse pkgs, fill from remaining filtered pool
        if len(picked) < 2:
            for c in pool:
                if c in picked:
                    continue
                picked.append(c)
                if len(picked) >= 2:
                    break
        # last resort: unfiltered
        if len(picked) < 2:
            for c in raw_pool:
                if c in picked:
                    continue
                picked.append(c)
                if len(picked) >= 2:
                    break
        base_picks[tier] = picked
        selection_log[tier] = {
            "candidate_count_raw": len(raw_pool),
            "candidate_count_filtered": len(pool),
            "picked": len(picked),
            "rule": (
                "排序键 (form_count, field_count, edge_count, pkg_id, form_ids) 升序；优先不同 pkg_id；各取 2 个。"
                "过滤：L1 字段数 5..30；L2 优先有公式/可见条件且字段数>=5，否则字段数>=5；"
                "L3 字段数>=5；L4 字段数>=8。"
            ),
        }
        for case_id, c in zip(ids, picked):
            c = dict(c)
            c["case_id"] = case_id
            selected.append(c)

    # 追加：目标数超过 2 的梯度（当前仅 L1 = 10），在原 8 题之后继续选取
    def cand_forms(c: dict) -> set:
        return {(c["pkg_id"], f) for f in c["form_ids"]}

    used_forms = set()
    for tier in base_picks:
        for c in base_picks[tier]:
            used_forms |= cand_forms(c)
    extra_selected: List[dict] = []
    # L2 追加时跳过与已选 L2 物理结构相同的候选：
    # 字段名、类型、必填、选项、公式原文、可见/可用条件原文按字段顺序一致（按字面比较，不归一化表 ID）。
    STRUCT_DEDUP_TIERS = {"L2_single_advanced"}
    # L3/L4 追加时：忽略源 ID 差异的结构去重（见 structure_sig_normalized）
    NORM_DEDUP_TIERS = {"L3_dual_relation", "L4_multi_comprehensive"}

    def norm_sig(c: dict) -> str:
        return structure_sig_normalized(
            {fid: c["forms"][fid]["fields"] for fid in c["form_ids"]},
            list(c["form_ids"]), c["edges"], c["topo"]["build_order"],
        )
    skipped_duplicates: Dict[str, list] = {}

    def structure_sig(c: dict) -> str:
        rows = []
        for fid in c["topo"]["build_order"]:
            for f in c["forms"][fid]["fields"]:
                rows.append([
                    f.get("field_name"), f.get("type"), f.get("required"),
                    f.get("options"), f.get("formula"), f.get("usage_condition"),
                ])
        return json.dumps(rows, ensure_ascii=False, sort_keys=True)
    for tier, ids in CASE_IDS.items():
        target = len(ids)
        picked = list(base_picks[tier])
        if target > len(picked):
            raw_pool = candidates[tier]
            pool = sample_pool(tier, raw_pool)
            used_pkgs = {c["pkg_id"] for c in picked}
            dedup = tier in STRUCT_DEDUP_TIERS
            ndedup = tier in NORM_DEDUP_TIERS
            seen_sigs = {structure_sig(c) for c in picked} if dedup else set()
            seen_norm = {norm_sig(c) for c in picked} if ndedup else set()

            def available(c: dict) -> bool:
                if any(c is p for p in picked) or (cand_forms(c) & used_forms):
                    return False
                dup_hit = (dedup and structure_sig(c) in seen_sigs) or (ndedup and norm_sig(c) in seen_norm)
                if dup_hit:
                    entry = {
                        "pkg_id": c["pkg_id"],
                        "form_ids": list(c["form_ids"]),
                        "form_names": [c["forms"][f]["form_name"] for f in c["topo"]["build_order"]],
                    }
                    if ndedup:
                        s = norm_sig(c)
                        m = next((p for p in picked if norm_sig(p) == s), None)
                        if m is not None:
                            entry["same_as"] = {
                                "pkg_id": m["pkg_id"],
                                "form_names": [m["forms"][f]["form_name"] for f in m["topo"]["build_order"]],
                            }
                    lst = skipped_duplicates.setdefault(tier, [])
                    if entry not in lst:
                        lst.append(entry)
                    return False
                return True

            def take(c: dict) -> None:
                picked.append(c)
                used_forms.update(cand_forms(c))
                if dedup:
                    seen_sigs.add(structure_sig(c))
                if ndedup:
                    seen_norm.add(norm_sig(c))

            for c in pool:
                if len(picked) >= target:
                    break
                if c["pkg_id"] in used_pkgs or not available(c):
                    continue
                take(c)
                used_pkgs.add(c["pkg_id"])
            if len(picked) < target:
                for c in pool:
                    if len(picked) >= target:
                        break
                    if not available(c):
                        continue
                    take(c)
            for case_id, c in zip(ids[len(base_picks[tier]):], picked[len(base_picks[tier]):]):
                c = dict(c)
                c["case_id"] = case_id
                extra_selected.append(c)
            selection_log[tier]["picked"] = len(picked)
            if dedup or ndedup:
                selection_log[tier]["skipped_structure_duplicates"] = skipped_duplicates.get(tier, [])
            selection_log[tier]["rule"] = (
                f"排序键 (form_count, field_count, edge_count, pkg_id, form_ids) 升序；优先不同 pkg_id；"
                f"先按原规则取前 2 个，再继续优先尚未用于本梯度的不同 pkg_id 补足到 {target} 个，"
                + "不同包不足时再按序从同一包补足；跳过已被任何已选 Case 使用的同一张表"
                + ("；L2 另跳过与已选 L2 物理结构相同的候选（字段名、类型、必填、选项、公式原文、"
                   "可见/可用条件原文按字段顺序一致），不硬塞重复题。" if dedup else (
                       "；另跳过与本梯度已选 Case 物理结构相同的候选（忽略公式/条件中嵌入的表 ID、字段 key 等源 ID，"
                       "并忽略 build_order 中并列分支的先后），不硬塞重复题。" if ndedup else "。"))
                +                 "过滤：L1 字段数 5..30；L2 优先有公式/可见条件且字段数>=5，否则字段数>=5；"
                "L3 字段数>=5；L4 字段数>=8。"
            )
    selected.extend(extra_selected)

    expected_total = sum(len(v) for v in CASE_IDS.values())
    if len(selected) != expected_total:
        print(f"ERROR: expected {expected_total} selected cases, got {len(selected)}", file=sys.stderr)
        print(json.dumps({t: len(candidates[t]) for t in candidates}, ensure_ascii=False), file=sys.stderr)
        # still write what we have

    # Clean and write cases
    # Import render here lazily by duplicating minimal render call via subprocess later
    index_cases = []
    for c in selected:
        case = build_case_payload(
            case_id=c["case_id"],
            tier=c["tier"],
            pkg_id=c["pkg_id"],
            zip_file=c["zip_file"],
            domain_tag=c["domain_tag"],
            app_name=c.get("app_name"),
            forms=c["forms"],
            form_ids=c["form_ids"],
            edges=c["edges"],
            topo=c["topo"],
            metrics=c["metrics"],
        )
        gref = golden_diff_ref_from_case(case)
        tier_dir = out_dir / TIER_DIRS[c["tier"]] / c["case_id"]
        tier_dir.mkdir(parents=True, exist_ok=True)
        case_path = tier_dir / "case.json"
        gref_path = tier_dir / "golden_diff_ref.json"
        case_path.write_text(json.dumps(case, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        gref_path.write_text(json.dumps(gref, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        index_cases.append({
            "case_id": c["case_id"],
            "tier": c["tier"],
            "path": str(tier_dir.relative_to(args.repo_root)).replace("\\", "/"),
            "pkg_id": c["pkg_id"],
            "zip_file": c["zip_file"],
            "domain_tag": c["domain_tag"],
            "app_name": c.get("app_name"),
            "form_count": c["metrics"]["form_count"],
            "field_count": c["metrics"]["field_count"],
            "edge_count": c["metrics"]["edge_count"],
            "build_order": c["topo"]["build_order"],
            "form_names": [c["forms"][f]["form_name"] for f in c["topo"]["build_order"]],
            "has_cycle": c["topo"]["has_cycle"],
            "case_sha256": sha256_file(case_path),
            "golden_assertion_sha256": sha256_json(case["golden_assertion"]),
            "golden_diff_ref_sha256": sha256_file(gref_path),
        })

    index = {
        "schema_version": "benchmark_index.v1",
        "generated_at": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "archive_dir": str(archive),
        "zip_count": len(zips),
        "apps_parsed_ok": apps_ok,
        "forms_valid_total": len(all_forms_global),
        "forms_skipped_total": skipped_total,
        "tier_candidate_counts": {t: len(candidates[t]) for t in TIER_DIRS},
        "selection_log": selection_log,
        "tier_rules": {
            "note": "以下阈值为本次构建采用的可复现规则，不是用户另行给定的数字。",
            "L1_single_basic": "1 表；无跨表边；字段类型均不在 ADVANCED_TYPES；无公式；无真实 usage_condition",
            "L2_single_advanced": "1 表；无（或仅指向包外缺失表的）跨表边；有公式或可见条件或高级/关联类控件",
            "L3_dual_relation": "连通分量恰好 2 表",
            "L4_multi_comprehensive": "连通分量 >= 3 表",
            "sampling": "各梯度候选按 (form_count, field_count, edge_count, pkg_id, sorted form_ids) 升序；优先不同 pkg_id 取 2 个；L1 在此基础上继续优先尚未用于 L1 的不同 pkg_id 扩充到 10 个（BM-FORM-09..BM-FORM-16），不同包不足时再按序从同一包补足，并跳过已被任何已选 Case 使用的同一张表；L2 同样扩充到 10 个（BM-FORM-17..BM-FORM-24），并额外跳过与已选 L2 物理结构相同的候选（字段名、类型、必填、选项、公式原文、可见/可用条件原文按字段顺序一致）；L3、L4 同样各扩充到 10 个（L3 为 BM-FORM-25..BM-FORM-32，L4 为 BM-FORM-33..BM-FORM-40），并跳过与本梯度已选 Case 物理结构相同的候选（忽略公式/条件中嵌入的表 ID、字段 key 等源 ID，并忽略 build_order 中并列分支的先后）。过滤：L1 字段数 5..30；L2 优先公式/可见条件且字段数>=5；L3 字段数>=5；L4 字段数>=8。",
            "skip_form_regex": SKIP_FORM_NAME_RE.pattern,
            "relation_edge_types": sorted(RELATION_TYPES),
        },
        "pkg_map": pkg_map,
        "cases": index_cases,
        "parse_results": parse_results,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "benchmark_index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    stats = {
        "apps_ok": apps_ok,
        "forms_valid": len(all_forms_global),
        "forms_skipped": skipped_total,
        "components_total": sum(len(v) for v in candidates.values()),
        "tier_candidate_counts": {t: len(candidates[t]) for t in TIER_DIRS},
        "selected": [
            {
                "case_id": x["case_id"],
                "tier": x["tier"],
                "form_count": x["form_count"],
                "build_order_names": x["form_names"],
            }
            for x in index_cases
        ],
    }
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    if args.stats_out:
        args.stats_out.write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if len(selected) == expected_total else 2


if __name__ == "__main__":
    raise SystemExit(main())
