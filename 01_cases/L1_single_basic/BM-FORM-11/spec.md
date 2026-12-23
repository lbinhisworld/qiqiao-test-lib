# BM-FORM-11 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-11`
- 梯度: `L1_single_basic`
- 包编号: `PKG-17`
- 源文件名: `202612151378861318.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `dcb4e5ebe43f4d2ebcaca826abb86f15` / 流程超时累计单

## 跨表边

（无）

## 表单与字段

### 表单 `dcb4e5ebe43f4d2ebcaca826abb86f15` / 流程超时累计单

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1648205178021_2322` | 人员单选1 | 人员单选1 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1648205180901_6354` | 部门单选1 | 部门单选1 | `singleDepartmentSelect` | 单选部门 | false |
| 3 | `key_1648205216906_76378` | 流程名称 | 流程名称 | `textBox` | 单行文本 | false |
| 4 | `key_1648205229046_658861` | 超时次数 | 超时次数 | `number` | 数字 | false |
| 5 | `key_1648258391885_126733` | 日期时间 | 日期时间 | `datetime` | 日期时间 | false |

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
