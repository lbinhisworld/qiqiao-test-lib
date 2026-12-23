# BM-FORM-40 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-40`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-33`
- 源文件名: `20261215836087557.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 13

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a8a2092c0ec647d4844f4684469c5e6c` / 巡检方案表
2. `b3011aef60ca47e1b93f435be060c55b` / 保养方案表
3. `b63f590630554ba187742da8abfecdb5` / 保养方案明细
4. `b7bcd17ff2dc4f8dae78702709eec77f` / 巡检任务表
5. `ba19343ffc85440fa61d88fc0e27b658` / 保养单明细
6. `c3477365ef9348fca72b8a74951b9e9e` / 报修单
7. `c36cc8ec77a34cedb3c76ef74fa9c836` / 设备信息表
8. `cf18fbea1522444ba9b6bce274a0b176` / 巡检单
9. `d92cf0faf1b5433fbc2252d20595f4b4` / 保养单
10. `df4c4725a72b446787b942b6332d49cb` / 设备扫码数据表
11. `edbfd0cc29e546fc98035b1531a2ad81` / 保养任务表
12. `ee8a63f6858a4af7aa82f85b80d616fb` / 巡检单明细
13. `f8e3d537a3f942448e365e1f78963c4c` / 巡检方案明细

- 环: `[["a8a2092c0ec647d4844f4684469c5e6c", "f8e3d537a3f942448e365e1f78963c4c", "a8a2092c0ec647d4844f4684469c5e6c"], ["b3011aef60ca47e1b93f435be060c55b", "b63f590630554ba187742da8abfecdb5", "b3011aef60ca47e1b93f435be060c55b"], ["ba19343ffc85440fa61d88fc0e27b658", "d92cf0faf1b5433fbc2252d20595f4b4", "ba19343ffc85440fa61d88fc0e27b658"], ["cf18fbea1522444ba9b6bce274a0b176", "ee8a63f6858a4af7aa82f85b80d616fb", "cf18fbea1522444ba9b6bce274a0b176"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `d92cf0faf1b5433fbc2252d20595f4b4` | `c36cc8ec77a34cedb3c76ef74fa9c836` | `foreignSelection` | `key_1722586405603_569662` | 所属设备 |
| `d92cf0faf1b5433fbc2252d20595f4b4` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1723102876784_5819` | 所属保养方案 |
| `d92cf0faf1b5433fbc2252d20595f4b4` | `ba19343ffc85440fa61d88fc0e27b658` | `multiFormAssociation` | `key_1723102599836_485630` | 保养单明细 |
| `d92cf0faf1b5433fbc2252d20595f4b4` | `b63f590630554ba187742da8abfecdb5` | `multiFormAssociation` | `key_1723102599836_485630` | 保养单明细 |
| `c3477365ef9348fca72b8a74951b9e9e` | `c36cc8ec77a34cedb3c76ef74fa9c836` | `foreignSelection` | `key_1723105702658_189102` | 所属设备 |
| `c36cc8ec77a34cedb3c76ef74fa9c836` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1723012039839_121871` | 所属巡检方案 |
| `c36cc8ec77a34cedb3c76ef74fa9c836` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1723012070229_277597` | 所属保养方案 |
| `cf18fbea1522444ba9b6bce274a0b176` | `c36cc8ec77a34cedb3c76ef74fa9c836` | `foreignSelection` | `key_1722586292697_38200` | 所属设备 |
| `cf18fbea1522444ba9b6bce274a0b176` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1723102989598_314033` | 所属巡检方案 |
| `cf18fbea1522444ba9b6bce274a0b176` | `ee8a63f6858a4af7aa82f85b80d616fb` | `multiFormAssociation` | `key_1723102946885_241832` | 巡检单明细 |
| `cf18fbea1522444ba9b6bce274a0b176` | `f8e3d537a3f942448e365e1f78963c4c` | `multiFormAssociation` | `key_1723102946885_241832` | 巡检单明细 |
| `df4c4725a72b446787b942b6332d49cb` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1728543772304_482065` | 所属巡检方案 |
| `df4c4725a72b446787b942b6332d49cb` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1728543772305_463359` | 所属保养方案 |
| `df4c4725a72b446787b942b6332d49cb` | `cf18fbea1522444ba9b6bce274a0b176` | `relatedQuery` | `key_1728543952050_82592` | 巡检单 |
| `df4c4725a72b446787b942b6332d49cb` | `d92cf0faf1b5433fbc2252d20595f4b4` | `relatedQuery` | `key_1728543987012_41814` | 保养单 |
| `df4c4725a72b446787b942b6332d49cb` | `c3477365ef9348fca72b8a74951b9e9e` | `relatedQuery` | `key_1728544015923_404438` | 报修单 |
| `f8e3d537a3f942448e365e1f78963c4c` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1722495159061_375296` | 所属巡检方案 |
| `b3011aef60ca47e1b93f435be060c55b` | `b63f590630554ba187742da8abfecdb5` | `subform` | `key_1722496150343_71446` | 保养方案明细 |
| `ba19343ffc85440fa61d88fc0e27b658` | `d92cf0faf1b5433fbc2252d20595f4b4` | `foreignSelection` | `key_1723101912201_391832` | 所属保养单 |
| `ba19343ffc85440fa61d88fc0e27b658` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1723101724793_404254` | 所属保养方案 |
| `ba19343ffc85440fa61d88fc0e27b658` | `b63f590630554ba187742da8abfecdb5` | `foreignSelection` | `key_1723102490030_19325` | 所属保养方案明细 |
| `edbfd0cc29e546fc98035b1531a2ad81` | `c36cc8ec77a34cedb3c76ef74fa9c836` | `foreignSelection` | `key_1722585968925_129652` | 所属设备 |
| `edbfd0cc29e546fc98035b1531a2ad81` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1722585988710_18050` | 所属保养方案 |
| `ee8a63f6858a4af7aa82f85b80d616fb` | `cf18fbea1522444ba9b6bce274a0b176` | `foreignSelection` | `key_1723101780050_160044` | 所属巡检单 |
| `ee8a63f6858a4af7aa82f85b80d616fb` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1723101645860_235520` | 所属巡检方案 |
| `ee8a63f6858a4af7aa82f85b80d616fb` | `f8e3d537a3f942448e365e1f78963c4c` | `foreignSelection` | `key_1723102288045_131534` | 所属巡检方案明细 |
| `b7bcd17ff2dc4f8dae78702709eec77f` | `c36cc8ec77a34cedb3c76ef74fa9c836` | `foreignSelection` | `key_1722585762549_432897` | 所属设备 |
| `b7bcd17ff2dc4f8dae78702709eec77f` | `a8a2092c0ec647d4844f4684469c5e6c` | `foreignSelection` | `key_1722585822524_68872` | 所属巡检方案 |
| `b63f590630554ba187742da8abfecdb5` | `b3011aef60ca47e1b93f435be060c55b` | `foreignSelection` | `key_1722496036319_98080` | 所属保养方案 |
| `a8a2092c0ec647d4844f4684469c5e6c` | `f8e3d537a3f942448e365e1f78963c4c` | `subform` | `key_1722495236327_275510` | 巡检方案明细 |

## 表单与字段

### 表单 `a8a2092c0ec647d4844f4684469c5e6c` / 巡检方案表

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722495016467_821914` | 巡检方案编号 | 巡检方案编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722495016467_394228` | 启用状态 | 启用状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1722495016467_720857` | 巡检方案名称 | 巡检方案名称 | `textBox` | 单行文本 | true |
| 4 | `key_1722495016467_29997` | 巡检周期 | 巡检周期 | `singleSelect` | 单项选择 | true |
| 5 | `key_1722495236327_275510` | 巡检方案明细 | 巡检方案明细 | `subform` | 子表单 | true |

#### 字段 `key_1722495016467_394228` / 启用状态

选项枚举:

```json
[
  {
    "label": "未启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "已启用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1722495016467_29997` / 巡检周期

选项枚举:

```json
[
  {
    "label": "每日",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每周",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每月",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每年",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1722495236327_275510` / 巡检方案明细

关联:
- relation_type: `subform`
- target_form_ids: `["f8e3d537a3f942448e365e1f78963c4c"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1722495159061_375296",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722495120393_222830",
    "widgetType": "textBox",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722495121738_166832",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722495146696_105776",
    "widgetType": "textarea",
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

### 表单 `b3011aef60ca47e1b93f435be060c55b` / 保养方案表

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722495815831_60969` | 保养方案编号 | 保养方案编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722495647657_280710` | 启用状态 | 启用状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1722495848034_51140` | 保养方案名称 | 保养方案名称 | `textBox` | 单行文本 | true |
| 4 | `key_1722495867892_299350` | 保养周期 | 保养周期 | `singleSelect` | 单项选择 | true |
| 5 | `key_1722496150343_71446` | 保养方案明细 | 保养方案明细 | `subform` | 子表单 | true |

#### 字段 `key_1722495647657_280710` / 启用状态

选项枚举:

```json
[
  {
    "label": "未启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "已启用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1722495867892_299350` / 保养周期

选项枚举:

```json
[
  {
    "label": "每日",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每周",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每月",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "每年",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1722496150343_71446` / 保养方案明细

关联:
- relation_type: `subform`
- target_form_ids: `["b63f590630554ba187742da8abfecdb5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1722496012759_12341",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722496022788_75530",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722495986487_37662",
    "widgetType": "textarea",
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

### 表单 `b63f590630554ba187742da8abfecdb5` / 保养方案明细

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722496036319_98080` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1722496012759_12341` | 保养项 | 保养项 | `textBox` | 单行文本 | true |
| 3 | `key_1722496022788_75530` | 保养标准与要求 | 保养标准与要求 | `textarea` | 多行文本 | false |
| 4 | `key_1722495986487_37662` | 判定基准 | 判定基准 | `textarea` | 多行文本 | false |

#### 字段 `key_1722496036319_98080` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495815831_60969`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `b7bcd17ff2dc4f8dae78702709eec77f` / 巡检任务表

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722585721255_181503` | 巡检任务编号 | 巡检任务编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722585723269_43906` | 巡检任务名称 | 巡检任务名称 | `textBox` | 单行文本 | false |
| 3 | `key_1722585762549_432897` | 所属设备 | 所属设备 | `foreignSelection` | 外键选择 | false |
| 4 | `key_1722585822524_68872` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | false |
| 5 | `key_1722585884148_1192` | 巡检日期 | 巡检日期 | `date` | 日期 | false |
| 6 | `key_1722585879867_77698` | 巡检人 | 巡检人 | `singleUserSelect` | 单选人员 | false |
| 7 | `key_1722585904413_579860` | 巡检状态 | 巡检状态 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1722585762549_432897` / 所属设备

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c36cc8ec77a34cedb3c76ef74fa9c836"]`
- association_type: `formInSameApplication`
- related_field: `key_1722493744442_166173`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1722585822524_68872` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_720857`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1722585904413_579860` / 巡检状态

选项枚举:

```json
[
  {
    "label": "未巡检",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已巡检",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `ba19343ffc85440fa61d88fc0e27b658` / 保养单明细

- form_type: `PRIVATE`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1723101912201_391832` | 所属保养单 | 所属保养单 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1723101724793_404254` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1723102490030_19325` | 所属保养方案明细 | 所属保养方案明细 | `foreignSelection` | 外键选择 | false |
| 4 | `key_1723101724793_144194` | 保养项 | 保养项 | `textBox` | 单行文本 | true |
| 5 | `key_1723101724793_221317` | 保养标准与要求 | 保养标准与要求 | `textarea` | 多行文本 | false |
| 6 | `key_1723101724793_123871` | 判定基准 | 判定基准 | `textarea` | 多行文本 | false |
| 7 | `key_1723101951543_174763` | 保养结果 | 保养结果 | `singleSelect` | 单项选择 | false |
| 8 | `key_1723101954275_486759` | 备注 | 备注 | `textarea` | 多行文本 | false |

#### 字段 `key_1723101912201_391832` / 所属保养单

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["d92cf0faf1b5433fbc2252d20595f4b4"]`
- association_type: `formInSameApplication`
- related_field: `key_1723102038221_96773`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723101724793_404254` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495815831_60969`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723102490030_19325` / 所属保养方案明细

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b63f590630554ba187742da8abfecdb5"]`
- association_type: `formInSameApplication`
- related_field: `key_1722496012759_12341`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723101951543_174763` / 保养结果

选项枚举:

```json
[
  {
    "label": "正常",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "异常",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `c3477365ef9348fca72b8a74951b9e9e` / 报修单

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1723105811346_192532` | 报修单编号 | 报修单编号 | `generateCode` | 流水号 | false |
| 2 | `key_1723105872710_49240` | 报修日期 | 报修日期 | `date` | 日期 | false |
| 3 | `key_1723105886089_464488` | 报修人 | 报修人 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1723105887358_652857` | 报修人部门 | 报修人部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1723105702658_454808` | 设备编号 | 设备编号 | `textBox` | 单行文本 | false |
| 6 | `key_1723105702658_189102` | 所属设备 | 所属设备 | `foreignSelection` | 外键选择 | false |
| 7 | `key_1723105953300_374790` | 故障情况拍照 | 故障情况拍照 | `imageUpload` | 图片上传 | false |
| 8 | `key_1723105943011_714374` | 故障描述 | 故障描述 | `textarea` | 多行文本 | false |
| 9 | `key_1723105977709_325907` | 维修描述 | 维修描述 | `textarea` | 多行文本 | false |
| 10 | `key_1723105987401_150685` | 变更设备状态 | 变更设备状态 | `singleSelect` | 单项选择 | false |
| 11 | `key_1723704512290_137527` | 维修结果 | 维修结果 | `textarea` | 多行文本 | false |
| 12 | `key_1723704519456_439599` | 变更设备状态2 | 变更设备状态 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1723105702658_189102` / 所属设备

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c36cc8ec77a34cedb3c76ef74fa9c836"]`
- association_type: `formInSameApplication`
- related_field: `key_1722493744442_166173`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1723105702658_454808",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1723105702658_152982",
    "associationTableField": "",
    "userField": null
  }
]
```

#### 字段 `key_1723105987401_150685` / 变更设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "带病运行",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停机待修",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停用",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报废",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1723704519456_439599` / 变更设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "带病运行",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停机待修",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停用",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报废",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `c36cc8ec77a34cedb3c76ef74fa9c836` / 设备信息表

- form_type: `PRIVATE`
- field_count: 18

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722493727574_638879` | 设备编号 | 设备编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722494033203_236761` | 设备状态 | 设备状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1723081653737_343234` | 巡检开关 | 巡检开关 | `singleSelect` | 单项选择 | false |
| 4 | `key_1723081668224_52986` | 保养开关 | 保养开关 | `singleSelect` | 单项选择 | false |
| 5 | `key_1722493744442_166173` | 设备名称 | 设备名称 | `textBox` | 单行文本 | true |
| 6 | `key_1725343927055_226903` | 设备类型 | 设备类型 | `singleSelect` | 单项选择 | false |
| 7 | `key_1722494026761_34219` | 规格型号 | 规格型号 | `textBox` | 单行文本 | false |
| 8 | `key_1722494028279_71576` | 车间 | 车间 | `textBox` | 单行文本 | false |
| 9 | `key_1722494030019_33185` | 负责人 | 负责人 | `singleUserSelect` | 单选人员 | true |
| 10 | `key_1723012013526_344193` | 手机号 | 手机号 | `textBox` | 单行文本 | false |
| 11 | `key_1723012039839_121871` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | true |
| 12 | `key_1723012058061_79476` | 巡检人 | 巡检人 | `singleUserSelect` | 单选人员 | true |
| 13 | `key_1723012532427_187993` | 最近一次巡检日期 | 最近一次巡检日期 | `date` | 日期 | false |
| 14 | `key_1723012534845_521455` | 下次应巡检日期 | 下次应巡检日期 | `date` | 日期 | false |
| 15 | `key_1723012070229_277597` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | true |
| 16 | `key_1723012080587_71368` | 保养人 | 保养人 | `singleUserSelect` | 单选人员 | true |
| 17 | `key_1723012541464_428567` | 最近一次保养日期 | 最近一次保养日期 | `date` | 日期 | false |
| 18 | `key_1723012543695_359193` | 下次应保养日期 | 下次应保养日期 | `date` | 日期 | false |

#### 字段 `key_1722494033203_236761` / 设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "带病运行",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停机待修",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停用",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报废",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "备用",
    "value": "6",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1723081653737_343234` / 巡检开关

选项枚举:

```json
[
  {
    "label": "开",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "关",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1723081668224_52986` / 保养开关

选项枚举:

```json
[
  {
    "label": "开",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "关",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1725343927055_226903` / 设备类型

选项枚举:

```json
[
  {
    "label": "模具设备",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "产品设备",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其他",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1723012039839_121871` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_720857`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723012070229_277597` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495848034_51140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `cf18fbea1522444ba9b6bce274a0b176` / 巡检单

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722586214693_1026` | 巡检单编号 | 巡检单编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722586217204_59743` | 巡检日期 | 巡检日期 | `date` | 日期 | false |
| 3 | `key_1722586222674_628179` | 巡检人 | 巡检人 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1722586224560_64059` | 巡检人部门 | 巡检人部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1722586313196_83370` | 设备编号 | 设备编号 | `textBox` | 单行文本 | false |
| 6 | `key_1722586292697_38200` | 所属设备 | 所属设备 | `foreignSelection` | 外键选择 | false |
| 7 | `key_1725344659454_339781` | 设备类型 | 设备类型 | `singleSelect` | 单项选择 | false |
| 8 | `key_1725344655485_13450` | 设备状态 | 设备状态 | `singleSelect` | 单项选择 | false |
| 9 | `key_1723102989598_314033` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | false |
| 10 | `key_1722586355705_208893` | 巡检位置 | 巡检位置 | `location` | 定位 | false |
| 11 | `key_1722586334024_44883` | 现场拍照 | 现场拍照 | `imageUpload` | 图片上传 | false |
| 12 | `key_1723102946885_241832` | 巡检单明细 | 巡检单明细 | `multiFormAssociation` | 多表关联 | false |

#### 字段 `key_1722586292697_38200` / 所属设备

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c36cc8ec77a34cedb3c76ef74fa9c836"]`
- association_type: `formInSameApplication`
- related_field: `key_1722493744442_166173`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1722586313196_83370",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1725344659454_339781",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1725344655485_13450",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1723102989598_314033",
    "associationTableField": "",
    "userField": null
  }
]
```

#### 字段 `key_1725344659454_339781` / 设备类型

选项枚举:

```json
[
  {
    "label": "模具设备",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "产品设备",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其他",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1725344655485_13450` / 设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "带病运行",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停机待修",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停用",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报废",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "备用",
    "value": "6",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1723102989598_314033` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_720857`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723102946885_241832` / 巡检单明细

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["ee8a63f6858a4af7aa82f85b80d616fb", "f8e3d537a3f942448e365e1f78963c4c"]`
- association_type: `formInSameApplication`
- related_field: `None`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `d92cf0faf1b5433fbc2252d20595f4b4` / 保养单

- form_type: `PRIVATE`
- field_count: 10

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1723102038221_96773` | 保养单编号 | 保养单编号 | `generateCode` | 流水号 | false |
| 2 | `key_1723102053388_712927` | 保养日期 | 保养日期 | `date` | 日期 | false |
| 3 | `key_1723102072712_167884` | 保养人 | 保养人 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1723102074721_394700` | 保养人部门 | 保养人部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1722586405603_158853` | 设备编号 | 设备编号 | `textBox` | 单行文本 | false |
| 6 | `key_1722586405603_569662` | 所属设备 | 所属设备 | `foreignSelection` | 外键选择 | false |
| 7 | `key_1723102876784_5819` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | false |
| 8 | `key_1723102099074_821` | 保养位置 | 保养位置 | `location` | 定位 | false |
| 9 | `key_1722586405603_58678` | 现场拍照 | 现场拍照 | `imageUpload` | 图片上传 | false |
| 10 | `key_1723102599836_485630` | 保养单明细 | 保养单明细 | `multiFormAssociation` | 多表关联 | false |

#### 字段 `key_1722586405603_569662` / 所属设备

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c36cc8ec77a34cedb3c76ef74fa9c836"]`
- association_type: `formInSameApplication`
- related_field: `key_1722493744442_166173`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1722586405603_158853",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1723102876784_5819",
    "associationTableField": "",
    "userField": null
  }
]
```

#### 字段 `key_1723102876784_5819` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495848034_51140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723102599836_485630` / 保养单明细

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["ba19343ffc85440fa61d88fc0e27b658", "b63f590630554ba187742da8abfecdb5"]`
- association_type: `formInSameApplication`
- related_field: `None`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `df4c4725a72b446787b942b6332d49cb` / 设备扫码数据表

- form_type: `PRIVATE`
- field_count: 21

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1728543798187_427479` | 设备编号 | 设备编号 | `textBox` | 单行文本 | false |
| 2 | `key_1728543772301_220291` | 设备状态 | 设备状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1728543772303_161162` | 巡检开关 | 巡检开关 | `singleSelect` | 单项选择 | false |
| 4 | `key_1728543772303_24695` | 保养开关 | 保养开关 | `singleSelect` | 单项选择 | false |
| 5 | `key_1728543772303_3912` | 设备名称 | 设备名称 | `textBox` | 单行文本 | false |
| 6 | `key_1728543772303_444320` | 设备类型 | 设备类型 | `singleSelect` | 单项选择 | false |
| 7 | `key_1728543772303_100607` | 规格型号 | 规格型号 | `textBox` | 单行文本 | false |
| 8 | `key_1728543772303_30770` | 车间 | 车间 | `textBox` | 单行文本 | false |
| 9 | `key_1728543772304_121819` | 负责人 | 负责人 | `singleUserSelect` | 单选人员 | false |
| 10 | `key_1728543772304_464254` | 手机号 | 手机号 | `textBox` | 单行文本 | false |
| 11 | `key_1728543772304_482065` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | false |
| 12 | `key_1728543772304_186695` | 巡检人 | 巡检人 | `singleUserSelect` | 单选人员 | false |
| 13 | `key_1728543772304_405682` | 最近一次巡检日期 | 最近一次巡检日期 | `date` | 日期 | false |
| 14 | `key_1728543772305_340472` | 下次应巡检日期 | 下次应巡检日期 | `date` | 日期 | false |
| 15 | `key_1728543772305_463359` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | false |
| 16 | `key_1728543772305_609257` | 保养人 | 保养人 | `singleUserSelect` | 单选人员 | false |
| 17 | `key_1728543772305_174707` | 最近一次保养日期 | 最近一次保养日期 | `date` | 日期 | false |
| 18 | `key_1728543772305_502206` | 下次应保养日期 | 下次应保养日期 | `date` | 日期 | false |
| 19 | `key_1728543952050_82592` | 巡检单 | 巡检单 | `relatedQuery` | 关联查询 | false |
| 20 | `key_1728543987012_41814` | 保养单 | 保养单 | `relatedQuery` | 关联查询 | false |
| 21 | `key_1728544015923_404438` | 报修单 | 报修单 | `relatedQuery` | 关联查询 | false |

#### 字段 `key_1728543772301_220291` / 设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "带病运行",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停机待修",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "停用",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报废",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "备用",
    "value": "6",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1728543772303_161162` / 巡检开关

选项枚举:

```json
[
  {
    "label": "开",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "关",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1728543772303_24695` / 保养开关

选项枚举:

```json
[
  {
    "label": "开",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "关",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1728543772303_444320` / 设备类型

选项枚举:

```json
[
  {
    "label": "模具设备",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "产品设备",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其他",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1728543772304_482065` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_720857`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1728543772305_463359` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495848034_51140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1728543952050_82592` / 巡检单

关联:
- relation_type: `relatedQuery`
- target_form_ids: `["cf18fbea1522444ba9b6bce274a0b176"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1722586214693_1026",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586217204_59743",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586222674_628179",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586224560_64059",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586313196_83370",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586292697_38200",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1725344659454_339781",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1725344655485_13450",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102989598_314033",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586355705_208893",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586334024_44883",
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

#### 字段 `key_1728543987012_41814` / 保养单

关联:
- relation_type: `relatedQuery`
- target_form_ids: `["d92cf0faf1b5433fbc2252d20595f4b4"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1723102038221_96773",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102053388_712927",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102072712_167884",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102074721_394700",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586405603_158853",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586405603_569662",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102876784_5819",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723102099074_821",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1722586405603_58678",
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

#### 字段 `key_1728544015923_404438` / 报修单

关联:
- relation_type: `relatedQuery`
- target_form_ids: `["c3477365ef9348fca72b8a74951b9e9e"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1723105811346_192532",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105872710_49240",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105886089_464488",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105887358_652857",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105702658_454808",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105702658_189102",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105953300_374790",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105943011_714374",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105977709_325907",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723105987401_150685",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723704512290_137527",
    "widgetType": null,
    "permissionType": null,
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1723704519456_439599",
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

### 表单 `edbfd0cc29e546fc98035b1531a2ad81` / 保养任务表

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722586069712_413057` | 保养任务编号 | 保养任务编号 | `generateCode` | 流水号 | false |
| 2 | `key_1722586060934_145687` | 保养任务名称 | 保养任务名称 | `textBox` | 单行文本 | false |
| 3 | `key_1722585968925_129652` | 所属设备 | 所属设备 | `foreignSelection` | 外键选择 | false |
| 4 | `key_1722585988710_18050` | 所属保养方案 | 所属保养方案 | `foreignSelection` | 外键选择 | false |
| 5 | `key_1722586014410_6122` | 保养日期 | 保养日期 | `date` | 日期 | false |
| 6 | `key_1722586026269_612343` | 保养人 | 保养人 | `singleUserSelect` | 单选人员 | false |
| 7 | `key_1722586040127_268091` | 保养状态 | 保养状态 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1722585968925_129652` / 所属设备

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c36cc8ec77a34cedb3c76ef74fa9c836"]`
- association_type: `formInSameApplication`
- related_field: `key_1722493744442_166173`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1722585988710_18050` / 所属保养方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b3011aef60ca47e1b93f435be060c55b"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495848034_51140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1722586040127_268091` / 保养状态

选项枚举:

```json
[
  {
    "label": "未保养",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已保养",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `ee8a63f6858a4af7aa82f85b80d616fb` / 巡检单明细

- form_type: `PRIVATE`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1723101780050_160044` | 所属巡检单 | 所属巡检单 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1723101645860_235520` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1723102288045_131534` | 所属巡检方案明细 | 所属巡检方案明细 | `foreignSelection` | 外键选择 | false |
| 4 | `key_1723101645860_637232` | 检查项 | 检查项 | `textBox` | 单行文本 | true |
| 5 | `key_1723101645860_189751` | 检查标准与要求 | 检查标准与要求 | `textarea` | 多行文本 | false |
| 6 | `key_1723101645860_384509` | 判定基准 | 判定基准 | `textarea` | 多行文本 | false |
| 7 | `key_1723101851667_236967` | 检查结果 | 检查结果 | `singleSelect` | 单项选择 | false |
| 8 | `key_1723101853726_508876` | 备注 | 备注 | `textarea` | 多行文本 | false |

#### 字段 `key_1723101780050_160044` / 所属巡检单

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["cf18fbea1522444ba9b6bce274a0b176"]`
- association_type: `formInSameApplication`
- related_field: `key_1722586214693_1026`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723101645860_235520` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_821914`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723102288045_131534` / 所属巡检方案明细

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["f8e3d537a3f942448e365e1f78963c4c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495120393_222830`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1723101851667_236967` / 检查结果

选项枚举:

```json
[
  {
    "label": "正常",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "异常",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `f8e3d537a3f942448e365e1f78963c4c` / 巡检方案明细

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1722495159061_375296` | 所属巡检方案 | 所属巡检方案 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1722495120393_222830` | 检查项 | 检查项 | `textBox` | 单行文本 | true |
| 3 | `key_1722495121738_166832` | 检查标准与要求 | 检查标准与要求 | `textarea` | 多行文本 | false |
| 4 | `key_1722495146696_105776` | 判定基准 | 判定基准 | `textarea` | 多行文本 | false |

#### 字段 `key_1722495159061_375296` / 所属巡检方案

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a8a2092c0ec647d4844f4684469c5e6c"]`
- association_type: `formInSameApplication`
- related_field: `key_1722495016467_821914`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 13
- edge_count: 30
