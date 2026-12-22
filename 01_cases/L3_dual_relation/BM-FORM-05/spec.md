# BM-FORM-05 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-05`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-20`
- 源文件名: `202612151747100251.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `cc5455d19e634a908ddd8fb5f01cec83` / 十点后未打卡主表
2. `d6cf08f0dfff4b309100dfb4c37d6a43` / 十点后未打卡人数据

- 环: `[["cc5455d19e634a908ddd8fb5f01cec83", "d6cf08f0dfff4b309100dfb4c37d6a43", "cc5455d19e634a908ddd8fb5f01cec83"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `cc5455d19e634a908ddd8fb5f01cec83` | `d6cf08f0dfff4b309100dfb4c37d6a43` | `subform` | `key_1646895972083_79510` | 22点后未打卡明细 |
| `d6cf08f0dfff4b309100dfb4c37d6a43` | `cc5455d19e634a908ddd8fb5f01cec83` | `foreignSelection` | `key_1646894285239_49284` | 未打卡主表 |

## 表单与字段

### 表单 `cc5455d19e634a908ddd8fb5f01cec83` / 十点后未打卡主表

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646894742363_630383` | 编号 | 编号 | `generateCode` | 流水号 | false |
| 2 | `key_1646894749073_78083` | 日期 | 日期 | `date` | 日期 | false |
| 3 | `key_1646895972083_79510` | 加班未打卡明细 | 22点后未打卡明细 | `subform` | 子表单 | false |

#### 字段 `key_1646895972083_79510` / 22点后未打卡明细

关联:
- relation_type: `subform`
- target_form_ids: `["d6cf08f0dfff4b309100dfb4c37d6a43"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1646894285239_38002",
    "widgetType": "singleUserSelect",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646894285239_183504",
    "widgetType": "date",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646900788700_446034",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646894285239_1080",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

### 表单 `d6cf08f0dfff4b309100dfb4c37d6a43` / 十点后未打卡人数据

- form_type: `PRIVATE`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646894285239_142436` | 编号 | 编号 | `generateCode` | 流水号 | false |
| 2 | `key_1646894285239_49284` | 考勤主表 | 未打卡主表 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1646894285239_65614` | 用户id | 用户id | `textBox` | 单行文本 | false |
| 4 | `key_1646894285239_38002` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 5 | `key_1646894285239_183504` | 日期 | 日期 | `date` | 日期 | false |
| 6 | `key_1646894285239_394622` | 打卡时间 | 打卡时间 | `datetime` | 日期时间 | false |
| 7 | `key_1646894285239_1080` | 考勤状态 | 考勤状态 | `textBox` | 单行文本 | false |
| 8 | `key_1646900788700_446034` | 打卡类型 | 打卡类型 | `textBox` | 单行文本 | false |

#### 字段 `key_1646894285239_49284` / 未打卡主表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["cc5455d19e634a908ddd8fb5f01cec83"]`
- association_type: `formInSameApplication`
- related_field: `key_1646894742363_630383`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 2
