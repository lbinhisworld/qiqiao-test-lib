# BM-FORM-08 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-08`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-20`
- 源文件名: `202612151747100251.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 3

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a34608779c8a4dceade140bd1c354c60` / 考勤数据主表
2. `b60681eb767444b689b719c621bc5210` / 考勤数据
3. `b68972196bc8448dbd6ccdbe0f0ab1f3` / 考勤加班数据

- 环: `[["a34608779c8a4dceade140bd1c354c60", "b60681eb767444b689b719c621bc5210", "a34608779c8a4dceade140bd1c354c60"], ["a34608779c8a4dceade140bd1c354c60", "b68972196bc8448dbd6ccdbe0f0ab1f3", "a34608779c8a4dceade140bd1c354c60"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `b60681eb767444b689b719c621bc5210` | `a34608779c8a4dceade140bd1c354c60` | `foreignSelection` | `key_1646386017272_13351` | 考勤主表 |
| `b68972196bc8448dbd6ccdbe0f0ab1f3` | `a34608779c8a4dceade140bd1c354c60` | `foreignSelection` | `key_1646639112036_181318` | 考勤主表 |
| `a34608779c8a4dceade140bd1c354c60` | `b60681eb767444b689b719c621bc5210` | `subform` | `key_1646290552060_753310` | 考勤异常数据明细 |
| `a34608779c8a4dceade140bd1c354c60` | `b68972196bc8448dbd6ccdbe0f0ab1f3` | `subform` | `key_1646639543318_539001` | 昨日加班超过10:00 |

## 表单与字段

### 表单 `a34608779c8a4dceade140bd1c354c60` / 考勤数据主表

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646290513643_378153` | 编号 | 编号 | `generateCode` | 流水号 | false |
| 2 | `key_1646617829239_411005` | 日期 | 日期 | `date` | 日期 | false |
| 3 | `key_1646290552060_753310` | 考勤异常数据明细 | 考勤异常数据明细 | `subform` | 子表单 | false |
| 4 | `key_1646639543318_539001` | 昨日加班超过 | 昨日加班超过10:00 | `subform` | 子表单 | false |

#### 字段 `key_1646290552060_753310` / 考勤异常数据明细

关联:
- relation_type: `subform`
- target_form_ids: `["b60681eb767444b689b719c621bc5210"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1646386017272_82964",
    "widgetType": "generateCode",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646386017272_228516",
    "widgetType": "singleUserSelect",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646386017272_364461",
    "widgetType": "date",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646386017272_151610",
    "widgetType": "datetime",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646386017272_4046",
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

#### 字段 `key_1646639543318_539001` / 昨日加班超过10:00

关联:
- relation_type: `subform`
- target_form_ids: `["b68972196bc8448dbd6ccdbe0f0ab1f3"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1646639112036_289906",
    "widgetType": "generateCode",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646639112036_181318",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646639112036_486697",
    "widgetType": "singleUserSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646639112036_110968",
    "widgetType": "date",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1646639112036_3672",
    "widgetType": "datetime",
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

### 表单 `b60681eb767444b689b719c621bc5210` / 考勤数据

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646386017272_82964` | 编号 | 编号 | `generateCode` | 流水号 | false |
| 2 | `key_1646386017272_13351` | 考勤主表 | 考勤主表 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1646388623206_493116` | 用户id | 用户id | `textBox` | 单行文本 | false |
| 4 | `key_1646386017272_228516` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 5 | `key_1646386017272_364461` | 日期 | 日期 | `date` | 日期 | false |
| 6 | `key_1646386017272_151610` | 打卡时间 | 打卡时间 | `datetime` | 日期时间 | false |
| 7 | `key_1646386017272_4046` | 考勤状态 | 考勤状态 | `textBox` | 单行文本 | false |

#### 字段 `key_1646386017272_13351` / 考勤主表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a34608779c8a4dceade140bd1c354c60"]`
- association_type: `formInSameApplication`
- related_field: `key_1646290513643_378153`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `b68972196bc8448dbd6ccdbe0f0ab1f3` / 考勤加班数据

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646639112036_289906` | 编号 | 编号 | `generateCode` | 流水号 | false |
| 2 | `key_1646639112036_181318` | 考勤主表 | 考勤主表 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1646639112036_486697` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1646639112036_110968` | 日期 | 日期 | `date` | 日期 | false |
| 5 | `key_1646639112036_3672` | 打卡时间 | 打卡时间 | `datetime` | 日期时间 | false |

#### 字段 `key_1646639112036_181318` / 考勤主表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a34608779c8a4dceade140bd1c354c60"]`
- association_type: `formInSameApplication`
- related_field: `key_1646290513643_378153`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 3
- edge_count: 4
