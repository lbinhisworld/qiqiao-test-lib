# BM-FORM-37 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-37`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-11`
- 源文件名: `20261215-756683911.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 4

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `69ba69063af66428329f99e3` / 考勤月报
2. `a5344990d48344ea9ffc75cac0f22163` / 考勤日报
3. `ac2d56b7189f46da83563ee2d9bf642a` / 考勤状态信息
4. `be0d8be21b8d4956a62dde40940095bc` / 考勤日报假勤信息

- 环: `[["a5344990d48344ea9ffc75cac0f22163", "ac2d56b7189f46da83563ee2d9bf642a", "a5344990d48344ea9ffc75cac0f22163"], ["a5344990d48344ea9ffc75cac0f22163", "be0d8be21b8d4956a62dde40940095bc", "a5344990d48344ea9ffc75cac0f22163"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `69ba69063af66428329f99e3` | `a5344990d48344ea9ffc75cac0f22163` | `relatedQuery` | `key_1773988064910_195717` | 考勤日报 |
| `a5344990d48344ea9ffc75cac0f22163` | `ac2d56b7189f46da83563ee2d9bf642a` | `subform` | `key_1772092167631_15679` | 考勤状态信息 |
| `a5344990d48344ea9ffc75cac0f22163` | `be0d8be21b8d4956a62dde40940095bc` | `subform` | `key_1772092240347_189808` | 考勤假勤信息 |
| `be0d8be21b8d4956a62dde40940095bc` | `a5344990d48344ea9ffc75cac0f22163` | `foreignSelection` | `key_1772091524770_86508` | 所属考勤日报 |
| `ac2d56b7189f46da83563ee2d9bf642a` | `a5344990d48344ea9ffc75cac0f22163` | `foreignSelection` | `key_1772091271887_41192` | 所属考勤日报 |

## 表单与字段

### 表单 `69ba69063af66428329f99e3` / 考勤月报

- form_type: `PUBLIC`
- field_count: 13

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773987934018_155292` | 考勤月份 | 考勤月份 | `date` | 日期 | false |
| 2 | `key_1773987946102_141838` | 人员 | 人员 | `singleUserSelect` | 单选人员 | false |
| 3 | `key_1773987954258_37243` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 4 | `key_1773987960057_110521` | 姓名 | 姓名 | `textBox` | 单行文本 | false |
| 5 | `key_1773987964633_122696` | 应出勤天数 | 应出勤天数 | `number` | 数字 | false |
| 6 | `key_1773987972125_42360` | 实际出勤天数 | 实际出勤天数 | `number` | 数字 | false |
| 7 | `key_1773987986764_361756` | 标准工作时长 | 标准工作时长 | `number` | 数字 | false |
| 8 | `key_1773987980528_3232` | 请假时长 | 请假时长 | `number` | 数字 | false |
| 9 | `key_1773988006237_10441` | 迟到时长 | 迟到时长 | `number` | 数字 | false |
| 10 | `key_1773988014691_22805` | 早退时长 | 早退时长 | `number` | 数字 | false |
| 11 | `key_1773988022129_38626` | 旷工时长 | 旷工时长 | `number` | 数字 | false |
| 12 | `key_1773988050775_584759` | 加班时长 | 加班时长 | `number` | 数字 | false |
| 13 | `key_1773988064910_195717` | 考勤日报 | 考勤日报 | `relatedQuery` | 关联查询 | false |

#### 字段 `key_1773988064910_195717` / 考勤日报

关联:
- relation_type: `relatedQuery`
- target_form_ids: `["a5344990d48344ea9ffc75cac0f22163"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1772087999742_138556",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088064623_36855",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088362774_58691",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088504991_562292",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088584359_344957",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088596088_462048",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088607537_74480",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088626569_647668",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772090511144_364316",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088803763_293234",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772088784541_496912",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

### 表单 `a5344990d48344ea9ffc75cac0f22163` / 考勤日报

- form_type: `PUBLIC`
- field_count: 13

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1772087999742_138556` | 日报编号 | 日报编号 | `generateCode` | 流水号 | false |
| 2 | `key_1772088064623_36855` | 考勤日期 | 考勤日期 | `date` | 日期 | false |
| 3 | `key_1772088362774_58691` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1772088504991_562292` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1772088584359_344957` | 第一次打卡 | 第一次打卡（上班） | `time` | 时间 | false |
| 6 | `key_1772088596088_462048` | 第二次打卡 | 第二次打卡 | `time` | 时间 | false |
| 7 | `key_1772088607537_74480` | 第三次打卡 | 第三次打卡 | `time` | 时间 | false |
| 8 | `key_1772088626569_647668` | 第四次打卡 | 第四次打卡（下班) | `time` | 时间 | false |
| 9 | `key_1772090511144_364316` | 打卡次数 | 打卡次数 | `number` | 数字 | false |
| 10 | `key_1772088803763_293234` | 实际工作时长 | 实际工作时长 | `number` | 数字 | false |
| 11 | `key_1772088784541_496912` | 标准工作时长 | 标准工作时长 | `number` | 数字 | false |
| 12 | `key_1772092167631_15679` | 考勤状态信息 | 考勤状态信息 | `subform` | 子表单 | false |
| 13 | `key_1772092240347_189808` | 考勤假勤信息 | 考勤假勤信息 | `subform` | 子表单 | false |

#### 字段 `key_1772092167631_15679` / 考勤状态信息

关联:
- relation_type: `subform`
- target_form_ids: `["ac2d56b7189f46da83563ee2d9bf642a"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1772091271887_41192",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091363850_246563",
    "widgetType": "singleSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091968844_166609",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091989811_133620",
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

#### 字段 `key_1772092240347_189808` / 考勤假勤信息

关联:
- relation_type: `subform`
- target_form_ids: `["be0d8be21b8d4956a62dde40940095bc"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1772091524770_86508",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091544663_40995",
    "widgetType": "singleSelect",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091738716_256594",
    "widgetType": "number",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1772091757548_224642",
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

### 表单 `ac2d56b7189f46da83563ee2d9bf642a` / 考勤状态信息

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1772091271887_41192` | 所属考勤日报 | 所属考勤日报 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1772091363850_246563` | 状态 | 状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1772091968844_166609` | 异常次数 | 异常次数 | `number` | 数字 | false |
| 4 | `key_1772091989811_133620` | 异常时长 | 异常时长 | `number` | 数字 | false |

#### 字段 `key_1772091271887_41192` / 所属考勤日报

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a5344990d48344ea9ffc75cac0f22163"]`
- association_type: `formInSameApplication`
- related_field: `key_1772087999742_138556`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1772091363850_246563` / 状态

选项枚举:

```json
[
  {
    "label": "迟到",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "早退",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "缺卡",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "旷工",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "加班",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "正常",
    "value": "6",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `be0d8be21b8d4956a62dde40940095bc` / 考勤日报假勤信息

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1772091524770_86508` | 所属考勤日报 | 所属考勤日报 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1772091544663_40995` | 类型 | 类型 | `singleSelect` | 单项选择 | false |
| 3 | `key_1772091738716_256594` | 当日假勤次数 | 当日假勤次数 | `number` | 数字 | false |
| 4 | `key_1772091757548_224642` | 当日假勤时长 | 当日假勤时长 | `number` | 数字 | false |

#### 字段 `key_1772091524770_86508` / 所属考勤日报

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a5344990d48344ea9ffc75cac0f22163"]`
- association_type: `formInSameApplication`
- related_field: `key_1772087999742_138556`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1772091544663_40995` / 类型

选项枚举:

```json
[
  {
    "label": "请假",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "补卡",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "出差",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "外出",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "外勤",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 4
- edge_count: 5
