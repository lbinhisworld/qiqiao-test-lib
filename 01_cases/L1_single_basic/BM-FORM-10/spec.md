# BM-FORM-10 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-10`
- 梯度: `L1_single_basic`
- 包编号: `PKG-13`
- 源文件名: `202612151036457016.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `d79d38f76b41426eacb189ae02072296` / 辅助字段对应表

## 跨表边

（无）

## 表单与字段

### 表单 `d79d38f76b41426eacb189ae02072296` / 辅助字段对应表

- form_type: `PUBLIC`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1698809073941_692282` | 选项id | 选项id | `textBox` | 单行文本 | false |
| 2 | `key_1698809075658_790410` | 选项名称 | 选项名称 | `textBox` | 单行文本 | false |
| 3 | `key_1698810116788_65086` | 辅助编码 | 辅助编码 | `textBox` | 单行文本 | false |
| 4 | `key_1703129517161_80549` | 分类 | 分类 | `textBox` | 单行文本 | false |
| 5 | `key_1698810225035_202055` | 备注 | 备注 | `textBox` | 单行文本 | false |

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
