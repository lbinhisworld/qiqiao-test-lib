# BM-FORM-32 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-32`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-22`
- 源文件名: `20261215201266216.zip`
- 业务域标签: `其他`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `ff3c8ac9ad044826860d29afed12d60e` / 合同信息管理
2. `f7ae87b2756845ac85fa9d4d28212211` / 绩效信息管理

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `f7ae87b2756845ac85fa9d4d28212211` | `ff3c8ac9ad044826860d29afed12d60e` | `foreignSelection` | `key_1642583773255_1390` | 姓名 |

## 表单与字段

### 表单 `ff3c8ac9ad044826860d29afed12d60e` / 合同信息管理

- form_type: `PRIVATE`
- field_count: 20

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1634103626643_464418` | 姓名 | 姓名 | `textBox` | 单行文本 | false |
| 2 | `key_1634103628192_33698` | 性别 | 性别 | `textBox` | 单行文本 | false |
| 3 | `key_1634105312991_74330` | 出生日期 | 出生日期 | `date` | 日期 | false |
| 4 | `key_1634103704437_235983` | 单行文本1 | 籍贯 | `textBox` | 单行文本 | false |
| 5 | `key_1635301593854_537409` | 身份证号 | 身份证号 | `textBox` | 单行文本 | false |
| 6 | `key_1635301611764_11284` | 银行卡号 | 银行卡号 | `textBox` | 单行文本 | false |
| 7 | `key_1634103726354_74166` | 所属银行 | 所属银行 | `textBox` | 单行文本 | false |
| 8 | `key_1634103739668_53290` | 开户地 | 开户地 | `textBox` | 单行文本 | false |
| 9 | `key_1634103749234_428403` | 基本工资 | 基本工资（月薪） | `number` | 数字 | false |
| 10 | `key_1634103767435_537923` | 任职日期 | 任职日期 | `date` | 日期 | false |
| 11 | `key_1634103777483_80472` | 离职日期 | 离职日期 | `date` | 日期 | false |
| 12 | `key_1634103783766_120849` | 手机号码 | 手机号码 | `number` | 数字 | false |
| 13 | `key_1642564171105_49772` | 职位 | 职位 | `textBox` | 单行文本 | false |
| 14 | `key_1642564307583_339782` | 岗位津贴 | 岗位津贴 | `number` | 数字 | false |
| 15 | `key_1642564322463_13858` | 值班费 | 值班费 | `number` | 数字 | false |
| 16 | `key_1642564293264_91129` | 住宿补贴 | 住宿补贴 | `number` | 数字 | false |
| 17 | `key_1642564331930_51653` | 餐补 | 餐补 | `number` | 数字 | false |
| 18 | `key_1642564342261_2052` | 交通补助 | 交通补助 | `number` | 数字 | false |
| 19 | `key_1642564355159_688674` | 话补 | 话补 | `number` | 数字 | false |
| 20 | `key_1642564361105_198369` | 社保补贴 | 社保补贴 | `number` | 数字 | false |

### 表单 `f7ae87b2756845ac85fa9d4d28212211` / 绩效信息管理

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1634526083169_226480` | 绩效日期 | 绩效月份 | `date` | 日期 | false |
| 2 | `key_1642583773255_1390` | 姓名1 | 姓名 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1634103991203_46142` | 奖惩类型 | 奖惩类型 | `singleSelect` | 单项选择 | false |
| 4 | `key_1634103978201_475660` | 姓名 | 姓名 | `textBox` | 单行文本 | false |
| 5 | `key_1634104029802_597375` | 事件标题 | 事件标题 | `textBox` | 单行文本 | false |
| 6 | `key_1634104042809_342335` | 惩奖分数 | 惩奖分数 | `number` | 数字 | false |
| 7 | `key_1634104070966_188733` | 附件上传 | 附件上传 | `fileupload` | 附件 | false |
| 8 | `key_1634104093681_323727` | 备注事宜 | 备注事宜 | `textarea` | 多行文本 | false |
| 9 | `key_1634104107689_153039` | 审批人 | 审批人 | `textBox` | 单行文本 | false |

#### 字段 `key_1642583773255_1390` / 姓名

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["ff3c8ac9ad044826860d29afed12d60e"]`
- association_type: `formInSameApplication`
- related_field: `key_1634103626643_464418`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1634103978201_475660",
    "associationTableField": "",
    "userField": null
  }
]
```

#### 字段 `key_1634103991203_46142` / 奖惩类型

选项枚举:

```json
[
  {
    "label": "奖励",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "惩罚",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 1
