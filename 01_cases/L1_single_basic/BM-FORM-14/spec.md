# BM-FORM-14 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-14`
- 梯度: `L1_single_basic`
- 包编号: `PKG-21`
- 源文件名: `202612151752599906.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e44848a360ac27b7b83fc4ad251c52cb` / 每日工作总结

## 跨表边

（无）

## 表单与字段

### 表单 `e44848a360ac27b7b83fc4ad251c52cb` / 每日工作总结

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1662609112343_158319` | 工作总结单号 | 工作总结单号 | `generateCode` | 流水号 | false |
| 2 | `key_1662609143471_5024` | 每日工作总结 | 每日工作总结 | `textarea` | 多行文本 | true |
| 3 | `key_1662609214822_77864` | 需要协调事项 | 需要协调事项 | `textBox` | 单行文本 | true |
| 4 | `key_1662609264476_926862` | 请选择汇报对象 | 汇报对象 | `singleUserSelect` | 单选人员 | true |
| 5 | `key_1662609284385_32310` | 汇报人 | 汇报人 | `singleUserSelect` | 单选人员 | true |

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
