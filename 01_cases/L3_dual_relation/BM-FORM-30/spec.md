# BM-FORM-30 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-30`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-18`
- 源文件名: `202612151487669296.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `c9f0e4f9000f47a18a3db51b720fa0b7` / 资质台账
2. `ab619c20ad414b8d986e4bc5939ff136` / 资质申请

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `ab619c20ad414b8d986e4bc5939ff136` | `c9f0e4f9000f47a18a3db51b720fa0b7` | `foreignSelection` | `key_1773112205689_59357` | 关联资质 |

## 表单与字段

### 表单 `c9f0e4f9000f47a18a3db51b720fa0b7` / 资质台账

- form_type: `PUBLIC`
- field_count: 11

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773111597563_391071` | 资质类型 | 资质类型 | `singleSelect` | 单项选择 | true |
| 2 | `key_1773112056158_17423` | 所有人 | 所有人 | `textBox` | 单行文本 | false |
| 3 | `key_1774602718736_108612` | 资质状态 | 资质状态 | `singleSelect` | 单项选择 | false |
| 4 | `key_1773111578777_154140` | 资质名称 | 资质名称 | `textBox` | 单行文本 | true |
| 5 | `key_1773111667939_540398` | 资质编号 | 资质编号 | `textBox` | 单行文本 | false |
| 6 | `key_1773111612228_392489` | 是否可借阅 | 是否可借阅 | `singleSelect` | 单项选择 | true |
| 7 | `key_1773111960644_285864` | 有效期_起 | 有效期_起 | `date` | 日期 | false |
| 8 | `key_1774602751061_113563` | 有效类型 | 有效类型 | `singleSelect` | 单项选择 | false |
| 9 | `key_1773111961913_471028` | 有效期_止 | 有效期_止 | `date` | 日期 | true |
| 10 | `key_1773112007629_27074` | 资质文件 | 资质文件 | `fileupload` | 附件 | true |
| 11 | `key_1773111589451_756690` | 说明 | 说明 | `textarea` | 多行文本 | false |

#### 字段 `key_1773111597563_391071` / 资质类型

选项枚举:

```json
[
  {
    "label": "公司资质",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "人员资质",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "知识产权资质",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "国保测证书",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "产品检测报告",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "用户项目证书",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其他",
    "value": "7",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1773112056158_17423` / 所有人

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "资质类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1773111597563_391071"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1774602718736_108612` / 资质状态

选项枚举:

```json
[
  {
    "label": "未过期",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "已过期",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1773111612228_392489` / 是否可借阅

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "否",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1774602751061_113563` / 有效类型

选项枚举:

```json
[
  {
    "label": "有有效期",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "长期有效",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1773111961913_471028` / 有效期_止

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "有效类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1774602751061_113563"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

### 表单 `ab619c20ad414b8d986e4bc5939ff136` / 资质申请

- form_type: `PUBLIC`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773112186151_16089` | 申请人 | 申请人 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1773112189092_278099` | 申请日期 | 申请日期 | `date` | 日期 | false |
| 3 | `key_1773112205689_59357` | 关联资质 | 关联资质 | `foreignSelection` | 外键选择 | true |
| 4 | `key_1773112203215_46974` | 申请事由 | 申请事由 | `textarea` | 多行文本 | true |
| 5 | `key_1773112232050_6629` | 资质文件 | 资质文件 | `fileupload` | 附件 | false |
| 6 | `key_1773112242794_517` | 可下载人员 | 可下载人员 | `multiUserSelect` | 多选人员 | true |
| 7 | `key_1777000296861_188902` | 下载权限关闭时间 | 下载权限关闭时间 | `datetime` | 日期时间 | true |
| 8 | `key_1773112254330_218493` | 是否已开下载权限 | 是否已开下载权限 | `singleSelect` | 单项选择 | true |

#### 字段 `key_1773112205689_59357` / 关联资质

外键过滤条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "是否可借阅",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1773111612228_392489"
      }
    ]
  ],
  "conditionType": "fkFilter"
}
```
关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c9f0e4f9000f47a18a3db51b720fa0b7"]`
- association_type: `formInSameApplication`
- related_field: `key_1773111578777_154140`
- display_fields:

```json
[
  {
    "id": "key_1773111667939_540398"
  },
  {
    "id": "key_1773111589451_756690"
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1773112254330_218493` / 是否已开下载权限

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "否",
    "value": "2",
    "isDefault": true,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 1
