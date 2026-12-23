# BM-FORM-21 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-21`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-29`
- 源文件名: `20261215469823347.zip`
- 业务域标签: `设备巡检类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `da7fcd4ef51c4408836bd5d90246cd10` / 培训计划单

## 跨表边

（无）

## 表单与字段

### 表单 `da7fcd4ef51c4408836bd5d90246cd10` / 培训计划单

- form_type: `PRIVATE`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1670814353432_36313` | 培训主题 | 培训主题 | `textBox` | 单行文本 | true |
| 2 | `key_1670814362991_391323` | 培训内容 | 培训内容 | `textarea` | 多行文本 | true |
| 3 | `key_1670814371749_66481` | 培训主讲人 | 培训主讲人 | `singleUserSelect` | 单选人员 | true |
| 4 | `key_1671607565913_488011` | 参加培训人员 | 参加培训人员 | `multiUserSelect` | 多选人员 | true |
| 5 | `key_1670814391026_231379` | 开始时间 | 开始时间 | `datetime` | 日期时间 | true |
| 6 | `key_1670814396786_291921` | 结束时间 | 结束时间 | `datetime` | 日期时间 | true |
| 7 | `key_1670814404897_712573` | 是否全员参加培训 | 是否全员参加培训 | `singleSelect` | 单项选择 | true |
| 8 | `key_1670814413927_304848` | 未参加人员 | 未参加人员 | `textarea` | 多行文本 | false |

#### 字段 `key_1670814404897_712573` / 是否全员参加培训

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

#### 字段 `key_1670814413927_304848` / 未参加人员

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
        "field": "是否全员参加培训",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1670814404897_712573"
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
