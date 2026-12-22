# BM-FORM-07 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-07`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-21`
- 源文件名: `202612151752599906.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 3

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `ddd27fbffb27fec5df769d58b252bb93` / 部门表
2. `a0546d79ebd12d427c2460dc629df295` / 人员列表
3. `ac56844be03b360dc36214059110397d` / 部门人员列表

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `ac56844be03b360dc36214059110397d` | `a0546d79ebd12d427c2460dc629df295` | `foreignSelection` | `key_1653907871261_185657` | 员工 |
| `ac56844be03b360dc36214059110397d` | `ddd27fbffb27fec5df769d58b252bb93` | `foreignSelection` | `key_1653907985252_57120` | 部门 |
| `a0546d79ebd12d427c2460dc629df295` | `ddd27fbffb27fec5df769d58b252bb93` | `foreignSelection` | `key_1654045767930_100104` | 所属部门编号 |

## 表单与字段

### 表单 `ddd27fbffb27fec5df769d58b252bb93` / 部门表

- form_type: `PUBLIC`
- field_count: 2

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1653907385441_425720` | 部门 | 部门ID | `textBox` | 单行文本 | true |
| 2 | `key_1653907387686_10972` | 部门名称 | 部门名称 | `textBox` | 单行文本 | true |

### 表单 `a0546d79ebd12d427c2460dc629df295` / 人员列表

- form_type: `PRIVATE`
- field_count: 4

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1653907691350_90601` | 员工姓名 | 员工姓名 | `textBox` | 单行文本 | false |
| 2 | `key_1653903559963_808718` | 人员编号 | 人员编号 | `textBox` | 单行文本 | true |
| 3 | `key_1653907759540_2552` | 手机号码 | 手机号码 | `textBox` | 单行文本 | false |
| 4 | `key_1654045767930_100104` | 所属部门编号 | 所属部门编号 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1654045767930_100104` / 所属部门编号

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["ddd27fbffb27fec5df769d58b252bb93"]`
- association_type: `formInSameApplication`
- related_field: `key_1653907385441_425720`
- display_fields:

```json
[
  {
    "id": "key_1653907387686_10972"
  }
]
```
- write_mappings:

```json
[]
```

### 表单 `ac56844be03b360dc36214059110397d` / 部门人员列表

- form_type: `PRIVATE`
- field_count: 2

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1653907871261_185657` | 员工 | 员工 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1653907985252_57120` | 部门 | 部门 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1653907871261_185657` / 员工

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0546d79ebd12d427c2460dc629df295"]`
- association_type: `formInSameApplication`
- related_field: `key_1653903559963_808718`
- display_fields:

```json
[
  {
    "id": "key_1653907691350_90601"
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1653907985252_57120` / 部门

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["ddd27fbffb27fec5df769d58b252bb93"]`
- association_type: `formInSameApplication`
- related_field: `key_1653907385441_425720`
- display_fields:

```json
[
  {
    "id": "key_1653907387686_10972"
  }
]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 3
- edge_count: 3
