# BM-FORM-28 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-28`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-09`
- 源文件名: `20261215-410322041.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `d64837d2f6ae41fabf229b56ee173dcf` / 经销商跟进记录
2. `ee5e9b9c33844de29e7378a4b97d5f73` / 经销商

- 环: `[["d64837d2f6ae41fabf229b56ee173dcf", "ee5e9b9c33844de29e7378a4b97d5f73", "d64837d2f6ae41fabf229b56ee173dcf"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `d64837d2f6ae41fabf229b56ee173dcf` | `ee5e9b9c33844de29e7378a4b97d5f73` | `foreignSelection` | `key_1624327654972_197535` | 经销商订单号 |
| `ee5e9b9c33844de29e7378a4b97d5f73` | `d64837d2f6ae41fabf229b56ee173dcf` | `subform` | `key_1624327762359_20370` | 跟进详情 |

## 表单与字段

### 表单 `d64837d2f6ae41fabf229b56ee173dcf` / 经销商跟进记录

- form_type: `PRIVATE`
- field_count: 6

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1624346864669_559678` | 跟进人 | 跟进人 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1624327559118_49312` | 跟进阶段 | 跟进阶段 | `singleSelect` | 单项选择 | false |
| 3 | `key_1628646565656_786` | 跟进日期 | 跟进日期 | `date` | 日期 | false |
| 4 | `key_1624327617992_297683` | 跟进详情 | 跟进详情 | `textarea` | 多行文本 | false |
| 5 | `key_1624327644793_337770` | 附件 | 附件 | `fileupload` | 附件 | false |
| 6 | `key_1624327654972_197535` | 外键选择1 | 经销商订单号 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1624327559118_49312` / 跟进阶段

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

#### 字段 `key_1624327654972_197535` / 经销商订单号

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["ee5e9b9c33844de29e7378a4b97d5f73"]`
- association_type: `formInSameApplication`
- related_field: `key_1624326864532_244842`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `ee5e9b9c33844de29e7378a4b97d5f73` / 经销商

- form_type: `PRIVATE`
- field_count: 11

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1624326864532_244842` | 经销商订单号 | 经销商订单号 | `generateCode` | 流水号 | false |
| 2 | `key_1625906347980_291280` | 客户一级来源 | 客户一级来源 | `singleSelect` | 单项选择 | false |
| 3 | `key_1625906397996_296024` | 客户二级来源 | 客户二级来源 | `singleSelect` | 单项选择 | false |
| 4 | `key_1628488054538_364787` | 客户三级来源 | 客户三级来源 | `singleSelect` | 单项选择 | false |
| 5 | `key_1623046836077_497059` | 姓名 | 姓名 | `textBox` | 单行文本 | false |
| 6 | `key_1623046854727_344814` | 手机号 | 手机号 | `textBox` | 单行文本 | false |
| 7 | `key_1623046874392_38795` | 客户地址 | 客户地址 | `address` | 地址 | false |
| 8 | `key_1623047234038_37174` | 经销商跟进人 | 经销商跟进人 | `singleUserSelect` | 单选人员 | false |
| 9 | `key_1624263431605_143361` | 设计师跟进 | 设计师跟进 | `singleUserSelect` | 单选人员 | false |
| 10 | `key_1624263391868_688949` | 区域经理跟进人 | 区域经理跟进人 | `singleUserSelect` | 单选人员 | false |
| 11 | `key_1624327762359_20370` | 跟进详情 | 跟进详情 | `subform` | 子表单 | false |

#### 字段 `key_1625906347980_291280` / 客户一级来源

选项枚举:

```json
[
  {
    "label": "电商",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "传统渠道",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三方合作渠道",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其他渠道",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1625906397996_296024` / 客户二级来源

选项枚举:

```json
[
  {
    "label": "百度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "今日头条",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "官网",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "京东",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "淘宝",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "抖音",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "公众号",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "户外广告",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "展会交流会",
    "value": "9",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "同行资讯",
    "value": "10",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "报纸传单",
    "value": "11",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "装修公司",
    "value": "12",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "设计师带单",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "异业联盟",
    "value": "14",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "慧亚",
    "value": "15",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "熟人推荐/老带新",
    "value": "16",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "关系户",
    "value": "17",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "内部员工",
    "value": "18",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1628488054538_364787` / 客户三级来源

选项枚举:

```json
[
  {
    "label": "百度搜索推广",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百度信息流",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百度其他",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1624327762359_20370` / 跟进详情

关联:
- relation_type: `subform`
- target_form_ids: `["d64837d2f6ae41fabf229b56ee173dcf"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1624346864669_559678",
    "widgetType": "singleUserSelect",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1624327559118_49312",
    "widgetType": "singleSelect",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1624327577569_14060",
    "widgetType": "date",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1624327617992_297683",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1624327644793_337770",
    "widgetType": "fileupload",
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

## golden_assertion 摘要

- form_count: 2
- edge_count: 2
