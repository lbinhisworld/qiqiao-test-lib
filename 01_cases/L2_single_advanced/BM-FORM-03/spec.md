# BM-FORM-03 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-03`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-27`
- 源文件名: `20261215421375301.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `d59e91f21ef44e6a8f3929e678dba20d` / 期出

## 跨表边

（无）

## 表单与字段

### 表单 `d59e91f21ef44e6a8f3929e678dba20d` / 期出

- form_type: `PUBLIC`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1700214955363_293311` | 年份 | 年份 | `date` | 日期 | false |
| 2 | `key_1700213101847_780506` | 期初金额 | 期初金额 | `number` | 数字 | false |
| 3 | `key_1700214018799_120665` | 收入金额 | 收入金额 | `number` | 数字 | false |
| 4 | `key_1700214017141_398057` | 支出金额 | 支出金额 | `number` | 数字 | false |
| 5 | `key_1700213166473_405469` | 结余金额 | 结余金额 | `number` | 数字 | false |

#### 字段 `key_1700213166473_405469` / 结余金额

公式原文: `tabled59e91f21ef44e6a8f3929e678dba20d.key_1700213101847_780506+tabled59e91f21ef44e6a8f3929e678dba20d.key_1700213151823_6771-tabled59e91f21ef44e6a8f3929e678dba20d.key_1700213160456_88893`

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
