# BM-FORM-23 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-23`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-23`
- 源文件名: `202612152057871056.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `ea8757c2ddc942679a10a3daf36da72a` / 任务指标规则设置

## 跨表边

（无）

## 表单与字段

### 表单 `ea8757c2ddc942679a10a3daf36da72a` / 任务指标规则设置

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1769681759939_371029` | 规则名称 | 规则名称 | `textBox` | 单行文本 | false |
| 2 | `key_1769681736407_307875` | 适用业务员等级 | 适用业务员等级 | `multiSelect` | 多项选择 | false |
| 3 | `key_1769681736407_153669` | 默认指标数量 | 默认指标数量 | `number` | 数字 | false |
| 4 | `key_1770016343280_378812` | 提醒天数 | 分配前几天提醒未达标业务员？ | `number` | 数字 | false |
| 5 | `key_1769681736407_8147` | 分配模式 | 分配模式 | `singleSelect` | 单项选择 | false |
| 6 | `key_1769681736407_634401` | 未达标增量类型 | 未达标增量类型 | `singleSelect` | 单项选择 | false |
| 7 | `key_1769681736407_143962` | 未达标增加指标 | 未达标增加指标（个数） | `number` | 数字 | false |
| 8 | `key_1769681736407_760077` | 未达标增加指标百分比 | 未达标增加指标（百分比） | `number` | 数字 | false |
| 9 | `key_1769738209072_68539` | 是否启用 | 是否启用 | `singleSelect` | 单项选择 | true |
| 10 | `key_1769681808143_40584` | 创建人 | 创建人 | `singleUserSelect` | 单选人员 | false |
| 11 | `key_1769681809696_799375` | 创建人部门 | 创建人部门 | `singleDepartmentSelect` | 单选部门 | false |
| 12 | `key_1769681813423_32683` | 创建时间 | 创建时间 | `datetime` | 日期时间 | false |

#### 字段 `key_1769681736407_307875` / 适用业务员等级

选项枚举:

```json
[
  {
    "label": "A",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "B",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "C",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "D",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1769681736407_8147` / 分配模式

选项枚举:

```json
[
  {
    "label": "每月固定指标",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "每月未达标指标增加",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1769681736407_634401` / 未达标增量类型

选项枚举:

```json
[
  {
    "label": "按个数",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "按百分比",
    "value": "2",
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
        "field": "分配模式",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1769681736407_8147"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1769681736407_143962` / 未达标增加指标（个数）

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
        "field": "未达标增量类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1769681736407_634401"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1769681736407_760077` / 未达标增加指标（百分比）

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
        "field": "未达标增量类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1769681736407_634401"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1769738209072_68539` / 是否启用

选项枚举:

```json
[
  {
    "label": "未启用",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已启用",
    "value": "2",
    "isDefault": true,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
