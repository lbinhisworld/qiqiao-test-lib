# BM-FORM-16 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-16`
- 梯度: `L1_single_basic`
- 包编号: `PKG-31`
- 源文件名: `20261215670918138.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e4201e05ac6a442bb1c4d90fec5e3757` / 业绩播报群机器人

## 跨表边

（无）

## 表单与字段

### 表单 `e4201e05ac6a442bb1c4d90fec5e3757` / 业绩播报群机器人

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1664502527493_190848` | 群名称 | 群名称 | `textBox` | 单行文本 | false |
| 2 | `key_1664502508499_153477` | 群成员 | 目标人员 | `multiUserSelect` | 多选人员 | false |
| 3 | `key_1664502538775_257281` | 群机器人链接 | 群机器人链接 | `textBox` | 单行文本 | false |
| 4 | `key_1664506168421_281590` | 状态 | 状态 | `singleSelect` | 单项选择 | false |
| 5 | `key_1664505921921_341575` | 播报日期 | 推送日期 | `date` | 日期 | true |

#### 字段 `key_1664506168421_281590` / 状态

选项枚举:

```json
[
  {
    "label": "启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "禁用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
