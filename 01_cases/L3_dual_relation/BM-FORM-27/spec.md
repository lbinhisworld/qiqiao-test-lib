# BM-FORM-27 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-27`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-28`
- 源文件名: `20261215466765081.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e18b83f86af14fde87095ff8ab061cf8` / kpi完成情况
2. `ea6391d0d2a449ed8c51c8e399315914` / 日报

- 环: `[["e18b83f86af14fde87095ff8ab061cf8", "ea6391d0d2a449ed8c51c8e399315914", "e18b83f86af14fde87095ff8ab061cf8"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `e18b83f86af14fde87095ff8ab061cf8` | `ea6391d0d2a449ed8c51c8e399315914` | `foreignSelection` | `key_1668150835575_146764` | 所属日报 |
| `ea6391d0d2a449ed8c51c8e399315914` | `e18b83f86af14fde87095ff8ab061cf8` | `subform` | `key_1668150937642_53358` | KPI完成情况： |

## 表单与字段

### 表单 `e18b83f86af14fde87095ff8ab061cf8` / kpi完成情况

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1668150835575_146764` | 所属日报 | 所属日报 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1668150880178_6011` | 主要指标 | 主要指标 | `textBox` | 单行文本 | false |
| 3 | `key_1668150882503_388617` | 目标值 | 目标值 | `textBox` | 单行文本 | false |
| 4 | `key_1668477876886_537628` | 完成状态 | 完成状态 | `textBox` | 单行文本 | false |
| 5 | `key_1668150886657_278357` | 完成进度 | 完成进度 | `number` | 数字 | false |

#### 字段 `key_1668150835575_146764` / 所属日报

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["ea6391d0d2a449ed8c51c8e399315914"]`
- association_type: `formInSameApplication`
- related_field: `key_1668150753979_21372`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `ea6391d0d2a449ed8c51c8e399315914` / 日报

- form_type: `PRIVATE`
- field_count: 10

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1668150753979_21372` | 日报编号 | 日报编号 | `generateCode` | 流水号 | false |
| 2 | `key_1668494652028_2354` | 填写人 | 填写人 | `singleUserSelect` | 单选人员 | false |
| 3 | `key_1668494657091_259290` | 填写部门 | 填写部门 | `singleDepartmentSelect` | 单选部门 | false |
| 4 | `key_1668494659769_64206` | 填写日期 | 填写日期 | `date` | 日期 | false |
| 5 | `key_1668755034577_320581` | 所属领导 | 所属部门领导 | `singleUserSelect` | 单选人员 | false |
| 6 | `key_1668150937642_53358` | kpi完成情况 | KPI完成情况： | `subform` | 子表单 | false |
| 7 | `key_1668150779900_87172` | 主要工作内容及结果 | 主要工作内容及结果 | `textarea` | 多行文本 | false |
| 8 | `key_1668150780465_6819` | 未完成事项原因及预计完成时间 | 未完成事项原因及预计完成时间 | `textarea` | 多行文本 | false |
| 9 | `key_1668150781665_138543` | 潜在风险点及应对方案 | 潜在风险点及应对方案 | `textarea` | 多行文本 | false |
| 10 | `key_1668150780992_635411` | 明日下周下月计划事项 | 明日/下周/下月计划事项： | `textarea` | 多行文本 | false |

#### 字段 `key_1668150937642_53358` / KPI完成情况：

关联:
- relation_type: `subform`
- target_form_ids: `["e18b83f86af14fde87095ff8ab061cf8"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1668150835575_146764",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1668150880178_6011",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1668150882503_388617",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1668150884369_225169",
    "widgetType": "singleSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1668150886657_278357",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 2
