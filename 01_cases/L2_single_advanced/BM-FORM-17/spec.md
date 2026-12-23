# BM-FORM-17 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-17`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-19`
- 源文件名: `202612151522028985.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `ffd66cc9e7f740fb8b2e1a42ab7ae4ee` / 拆分比例业绩

## 跨表边

（无）

## 表单与字段

### 表单 `ffd66cc9e7f740fb8b2e1a42ab7ae4ee` / 拆分比例业绩

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1633923154229_40645` | 经纪人 | 经纪人 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1634028319623_192980` | 所属团队 | 所属团队 | `singleDepartmentSelect` | 单选部门 | false |
| 3 | `key_1633923213902_150809` | 成交时间 | 成交时间 | `date` | 日期 | false |
| 4 | `key_1633923177127_368932` | 拆分业绩 | 拆分业绩 | `number` | 数字 | false |
| 5 | `key_1633923163328_69205` | 拆分比例 | 拆分比例 | `number` | 数字 | false |
| 6 | `key_1633935840807_2922` | 比例 | 比例 | `number` | 数字 | false |
| 7 | `key_1633931794275_421581` | 是否为车位拆分 | 是否为车位拆分 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1633935840807_2922` / 比例

公式原文: `VALUE(tableffd66cc9e7f740fb8b2e1a42ab7ae4ee.key_1633923163328_69205)`

#### 字段 `key_1633931794275_421581` / 是否为车位拆分

选项枚举:

```json
[
  {
    "label": "车位拆分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "非车位拆分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
