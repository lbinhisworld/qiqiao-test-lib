# BM-FORM-09 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-09`
- 梯度: `L1_single_basic`
- 包编号: `PKG-11`
- 源文件名: `20261215-756683911.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `69ba5bff3af66428329f99ce` / 调休假数据

## 跨表边

（无）

## 表单与字段

### 表单 `69ba5bff3af66428329f99ce` / 调休假数据

- form_type: `PUBLIC`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1773820935586_29592` | 员工 | 员工 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1773820938871_706793` | 年度 | 年度 | `date` | 日期 | false |
| 3 | `key_1773820940563_41664` | 调休假时长 | 调休假时长/小时 | `number` | 数字 | false |
| 4 | `key_1773820943145_149171` | 已用调休假时长 | 已用调休假时长/小时 | `number` | 数字 | false |
| 5 | `key_1773821021578_380737` | 剩余调休假时长 | 剩余调休假时长/小时 | `number` | 数字 | false |

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
