# BM-FORM-22 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-22`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-06`
- 源文件名: `20261215-2013361514.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `cb1ad1c1f9844a2eb4a48a505dfd1db9` / 用印申请

## 跨表边

（无）

## 表单与字段

### 表单 `cb1ad1c1f9844a2eb4a48a505dfd1db9` / 用印申请

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1679884423621_25974` | 人员单选1 | 提单人 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1672217177494_238237` | 用印申请编号 | 用印申请编号 | `generateCode` | 流水号 | false |
| 3 | `key_1672217217846_451490` | 申请日期 | 申请日期 | `date` | 日期 | false |
| 4 | `key_1676943834214_96059` | 文件类型 | 文件类型 | `singleSelect` | 单项选择 | true |
| 5 | `key_1676943690480_255035` | 单行文本1 | 分配合同编号 | `textBox` | 单行文本 | false |
| 6 | `key_1672217256771_486693` | 文件名称 | 文件名称 | `textBox` | 单行文本 | true |
| 7 | `key_1672217267436_77027` | 用印内容概述 | 用印内容概述 | `textarea` | 多行文本 | true |
| 8 | `key_1672217293046_215722` | 需用印文件 | 需用印文件 | `fileupload` | 附件 | true |
| 9 | `key_1672217313468_466521` | 印章类型 | 印章类型 | `multiSelect` | 多项选择 | true |
| 10 | `key_1675404875977_148619` | 其他 | 其他 | `textBox` | 单行文本 | true |
| 11 | `key_1672217346285_59770` | 用印方式 | 用印方式 | `singleSelect` | 单项选择 | true |
| 12 | `key_1672217365837_237642` | 用印文件归档 | 用印文件归档 | `fileupload` | 附件 | true |

#### 字段 `key_1676943834214_96059` / 文件类型

选项枚举:

```json
[
  {
    "label": "代帐合同",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "三人汇服务合同2页纸",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "企业服务合同6页纸",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其它文件",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1676943690480_255035` / 分配合同编号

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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "ne",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217256771_486693` / 文件名称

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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217267436_77027` / 用印内容概述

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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217293046_215722` / 需用印文件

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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217313468_466521` / 印章类型

选项枚举:

```json
[
  {
    "label": "三人汇公章",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三人汇合同章",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "楚融汇公章",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "鼎中洪财公章",
    "value": "14",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "楚江印章公章",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "楚创公章",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "王小平私章",
    "value": "15",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其它",
    "value": "30",
    "isDefault": false,
    "redacted": false
  }
]
```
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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1675404875977_148619` / 其他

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
        "field": "印章类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "in",
        "type": "multiSelect",
        "value": "30",
        "valueFilterType": "",
        "fieldId": "key_1672217313468_466521"
      },
      {
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      },
      {
        "field": "印章类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "in",
        "type": "multiSelect",
        "value": "30",
        "valueFilterType": "",
        "fieldId": "key_1672217313468_466521"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217346285_59770` / 用印方式

选项枚举:

```json
[
  {
    "label": "外出借用",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "当面盖",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "电子合同",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "其它",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```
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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1672217365837_237642` / 用印文件归档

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
        "field": "文件类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1676943834214_96059"
      }
    ],
    [
      {
        "field": "单行文本1",
        "roleLineId": "",
        "valueType": "NULL",
        "alias": "",
        "logic": "ne",
        "type": "textBox",
        "valueFilterType": "",
        "fieldId": "key_1676943690480_255035"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
