# BM-FORM-29 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-29`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-11`
- 源文件名: `20261215-756683911.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `69b105f185f9f20eb2464d0d` / 发票上传
2. `69b1065946961044891b47e0` / 发票信息

- 环: `[["69b105f185f9f20eb2464d0d", "69b1065946961044891b47e0", "69b105f185f9f20eb2464d0d"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `69b1065946961044891b47e0` | `69b105f185f9f20eb2464d0d` | `foreignSelection` | `key_1773209181327_701792` | 关联发票上传 |
| `69b105f185f9f20eb2464d0d` | `69b1065946961044891b47e0` | `subform` | `key_1773209348222_292008` | 发票明细 |

## 表单与字段

### 表单 `69b105f185f9f20eb2464d0d` / 发票上传

- form_type: `PUBLIC`
- field_count: 6

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773209080721_81689` | 上传人 | 上传人 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1773209082379_496092` | 所属部门 | 所属部门 | `singleDepartmentSelect` | 单选部门 | false |
| 3 | `key_1773209084193_310175` | 上传日期 | 上传日期 | `date` | 日期 | false |
| 4 | `key_1773209125610_3247` | 上传发票文件 | 上传发票文件 | `fileupload` | 附件 | false |
| 5 | `key_1773209139410_63128` | 发票识别 | 发票识别 | `aiButton` | AI按钮 | false |
| 6 | `key_1773209348222_292008` | 发票明细 | 发票明细 | `subform` | 子表单 | false |

#### 字段 `key_1773209348222_292008` / 发票明细

关联:
- relation_type: `subform`
- target_form_ids: `["69b1065946961044891b47e0"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1773209181327_701792",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209293026_121432",
    "widgetType": "singleSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209203429_376575",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209204977_577304",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209225733_133226",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209232553_76228",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209238426_268754",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209244786_356053",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209267426_311933",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209280105_27312",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1773209316709_437795",
    "widgetType": "textBox",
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

### 表单 `69b1065946961044891b47e0` / 发票信息

- form_type: `PUBLIC`
- field_count: 11

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773209181327_701792` | 关联发票上传 | 关联发票上传 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1773209293026_121432` | 发票类型 | 发票类型 | `singleSelect` | 单项选择 | false |
| 3 | `key_1773209203429_376575` | 发票名 | 发票名 | `textBox` | 单行文本 | false |
| 4 | `key_1773209204977_577304` | 发票号码 | 发票号码 | `textBox` | 单行文本 | false |
| 5 | `key_1773209225733_133226` | 税号 | 税号 | `textBox` | 单行文本 | false |
| 6 | `key_1773209232553_76228` | 含税金额 | 含税金额 | `number` | 数字 | false |
| 7 | `key_1773209238426_268754` | 税率 | 税率 | `number` | 数字 | false |
| 8 | `key_1773209244786_356053` | 税额 | 税额 | `number` | 数字 | false |
| 9 | `key_1773209267426_311933` | 不含税金额 | 不含税金额 | `number` | 数字 | false |
| 10 | `key_1773209280105_27312` | 销售方 | 销售方 | `textBox` | 单行文本 | false |
| 11 | `key_1773209316709_437795` | 备注 | 备注 | `textBox` | 单行文本 | false |

#### 字段 `key_1773209181327_701792` / 关联发票上传

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["69b105f185f9f20eb2464d0d"]`
- association_type: `formInSameApplication`
- related_field: `key_1773209080721_81689`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1773209293026_121432` / 发票类型

选项枚举:

```json
[
  {
    "label": "选项一",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "选项二",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "选项三",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 2
