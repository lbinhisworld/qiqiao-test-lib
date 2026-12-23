# BM-FORM-12 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-12`
- 梯度: `L1_single_basic`
- 包编号: `PKG-18`
- 源文件名: `202612151487669296.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `acd3aa0c46b844c68281bd22fc4a6a2a` / 年假统计

## 跨表边

（无）

## 表单与字段

### 表单 `acd3aa0c46b844c68281bd22fc4a6a2a` / 年假统计

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1779863203090_8310090` | col_1779863203090_8310090 | id-年假所属年度 | `textBox` | 单行文本 | false |
| 2 | `key_1779863208971_7166200` | col_1779863208971_7166200 | 年假数据-年度 | `date` | 日期 | true |
| 3 | `key_1779863212604_1240511` | col_1779863212604_1240511 | 审批中年假天数 | `number` | 数字 | false |
| 4 | `key_1779863294715_107191` | col_1779863294715_107191 | 已用年假天数 | `number` | 数字 | false |
| 5 | `key_1779863337951_9273271` | col_1779863337951_9273271 | 剩余年假天数 | `number` | 数字 | false |

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
