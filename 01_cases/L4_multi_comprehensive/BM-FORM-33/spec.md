# BM-FORM-33 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-33`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-17`
- 源文件名: `202612151378861318.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 3

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `f43122d5d9ea4ee8bf61937be754a42e` / 样机库存表
2. `e1e5b51d61334cfdb3e63e8663dc2936` / 样机借用申请单
3. `f324bbf9867d4919b7eb37068602f51b` / 样机入库单

- 环: `[["e1e5b51d61334cfdb3e63e8663dc2936", "f324bbf9867d4919b7eb37068602f51b", "e1e5b51d61334cfdb3e63e8663dc2936"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `e1e5b51d61334cfdb3e63e8663dc2936` | `f324bbf9867d4919b7eb37068602f51b` | `childFormAssociation` | `key_1644394362699_366838` | 添加样机 |
| `e1e5b51d61334cfdb3e63e8663dc2936` | `f43122d5d9ea4ee8bf61937be754a42e` | `foreignSelection` | `key_1645179728168_684485` | 外键选择1 |
| `f324bbf9867d4919b7eb37068602f51b` | `e1e5b51d61334cfdb3e63e8663dc2936` | `foreignSelection` | `key_1645177614505_505368` | 外键选择1 |

## 表单与字段

### 表单 `f43122d5d9ea4ee8bf61937be754a42e` / 样机库存表

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1645179037056_14983` | 客户 | 客户 | `textBox` | 单行文本 | false |
| 2 | `key_1645179048004_80339` | 机型 | 机型 | `textBox` | 单行文本 | false |
| 3 | `key_1645179059826_198690` | 板型 | 板型 | `textBox` | 单行文本 | false |
| 4 | `key_1645179118082_15231` | 样机内存 | 样机内存 | `textBox` | 单行文本 | false |
| 5 | `key_1645179102455_344283` | 库存数量 | 库存数量 | `number` | 数字 | false |

### 表单 `e1e5b51d61334cfdb3e63e8663dc2936` / 样机借用申请单

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1645007863997_85241` | 人员 | 人员 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1645007875879_20522` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 3 | `key_1644392687981_141842` | 借用原因 | 借用原因 | `singleSelect` | 单项选择 | true |
| 4 | `key_1644392635119_6990` | 借用数量 | 借用数量 | `textBox` | 单行文本 | true |
| 5 | `key_1644394362699_366838` | 添加样机 | 添加样机 | `childFormAssociation` | 子表单关联 | true |
| 6 | `key_1644393196813_45051` | 备注 | 备注 | `textarea` | 多行文本 | false |
| 7 | `key_1645179728168_684485` | 外键选择1 | 外键选择1 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1644392687981_141842` / 借用原因

选项枚举:

```json
[
  {
    "label": "软件测试",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "硬件测试",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "GMS测试",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "驱动测试",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1644394362699_366838` / 添加样机

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["f324bbf9867d4919b7eb37068602f51b"]`
- association_type: `formInSameApplication`
- related_field: `None`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1645179728168_684485` / 外键选择1

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["f43122d5d9ea4ee8bf61937be754a42e"]`
- association_type: `formInSameApplication`
- related_field: `key_1645179037056_14983`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1645179740641_431380",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1645179742657_91761",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1645179744140_351065",
    "associationTableField": "",
    "userField": null
  }
]
```

### 表单 `f324bbf9867d4919b7eb37068602f51b` / 样机入库单

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1644391860901_402791` | 客户 | 客户 | `textBox` | 单行文本 | true |
| 2 | `key_1644391862324_300063` | 机型 | 机型 | `textBox` | 单行文本 | true |
| 3 | `key_1644391865157_663744` | 板型 | 板型 | `textBox` | 单行文本 | true |
| 4 | `key_1644392005922_65235` | 样机内存 | 样机内存 | `textBox` | 单行文本 | true |
| 5 | `key_1644392008236_442920` | 入库数量 | 入库数量 | `textBox` | 单行文本 | true |
| 6 | `key_1644392313669_22271` | 备注 | 备注 | `textarea` | 多行文本 | false |
| 7 | `key_1645177614505_505368` | 外键选择1 | 外键选择1 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1645177614505_505368` / 外键选择1

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e1e5b51d61334cfdb3e63e8663dc2936"]`
- association_type: `formInSameApplication`
- related_field: `key_1645007863997_85241`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 3
- edge_count: 3
