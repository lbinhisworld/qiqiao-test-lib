# BM-FORM-25 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-25`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-02`
- 源文件名: `20261215-1404780796.zip`
- 业务域标签: `其他`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a8aa69bf567e4b61a3100f367fba234d` / 季度课程
2. `aea17bc14cba4d1cbb07894d5aff2c09` / 课程明细

- 环: `[["a8aa69bf567e4b61a3100f367fba234d", "aea17bc14cba4d1cbb07894d5aff2c09", "a8aa69bf567e4b61a3100f367fba234d"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `aea17bc14cba4d1cbb07894d5aff2c09` | `a8aa69bf567e4b61a3100f367fba234d` | `foreignSelection` | `key_1720777876451_57996` | 关联课程 |
| `a8aa69bf567e4b61a3100f367fba234d` | `aea17bc14cba4d1cbb07894d5aff2c09` | `subform` | `key_1720777974957_525437` | 课程完成明细 |

## 表单与字段

### 表单 `a8aa69bf567e4b61a3100f367fba234d` / 季度课程

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1720776786901_72674` | 所属年份 | 所属年份 | `date` | 日期 | false |
| 2 | `key_1720767415835_510503` | 季度 | 季度 | `singleSelect` | 单项选择 | false |
| 3 | `key_1720779783487_489922` | 日期区间 | 月份 | `textBox` | 单行文本 | false |
| 4 | `key_1720767402570_143011` | 所属公司 | 所属公司 | `singleSelect` | 单项选择 | false |
| 5 | `key_1720776824533_88006` | 所属部门 | 所属部门 | `singleDepartmentSelect` | 单选部门 | false |
| 6 | `key_1720779802570_26080` | 应学课程 | 应学节数 | `textBox` | 单行文本 | false |
| 7 | `key_1720777974957_525437` | 课程完成明细 | 课程完成明细 | `subform` | 子表单 | false |
| 8 | `key_1720779869367_208112` | 部门人数 | 部门人数 | `number` | 数字 | false |
| 9 | `key_1720776891193_440556` | 部门完成率 | 部门季度完成率 | `number` | 数字 | false |

#### 字段 `key_1720767415835_510503` / 季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1720767402570_143011` / 所属公司

选项枚举:

```json
[
  {
    "label": "职能部门",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1720777974957_525437` / 课程完成明细

关联:
- relation_type: `subform`
- target_form_ids: `["aea17bc14cba4d1cbb07894d5aff2c09"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1720777876451_57996",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1720777898415_5716",
    "widgetType": "singleUserSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1720777905232_214955",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1720777912003_117398",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1720777934395_834060",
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

#### 字段 `key_1720776891193_440556` / 部门季度完成率

公式原文: `SUM(tablea8aa69bf567e4b61a3100f367fba234d.key_1720777974957_525437.key_1720781036859_145318)/tablea8aa69bf567e4b61a3100f367fba234d.key_1720779869367_208112`

### 表单 `aea17bc14cba4d1cbb07894d5aff2c09` / 课程明细

- form_type: `PRIVATE`
- field_count: 6

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1720777876451_57996` | 关联课程 | 关联课程 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1720777898415_5716` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 3 | `key_1720779900904_103969` | 已完成课程 | 课程名称 | `textBox` | 单行文本 | false |
| 4 | `key_1720777912003_117398` | 课程名称 | 未完成课程名称 | `textBox` | 单行文本 | false |
| 5 | `key_1720777934395_834060` | 完成率 | 课程学习进度 | `number` | 数字 | false |
| 6 | `key_1720781036859_145318` | 完成率_ | 季度完成率 | `number` | 数字 | false |

#### 字段 `key_1720777876451_57996` / 关联课程

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8aa69bf567e4b61a3100f367fba234d"]`
- association_type: `formInSameApplication`
- related_field: `key_1720776824533_88006`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1720781036859_145318` / 季度完成率

公式原文: `tableaea17bc14cba4d1cbb07894d5aff2c09.key_1720777934395_834060`

## golden_assertion 摘要

- form_count: 2
- edge_count: 2
