# BM-FORM-06 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-06`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-10`
- 源文件名: `20261215-60839790.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e8bd8692d9f04e768c612baa57069cc4` / 课程信息
2. `fac117ecf99e472898d03606a99e5132` / 课程人员明细

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `fac117ecf99e472898d03606a99e5132` | `e8bd8692d9f04e768c612baa57069cc4` | `foreignSelection` | `key_1661480713533_352882` | 课程名称 |

## 表单与字段

### 表单 `e8bd8692d9f04e768c612baa57069cc4` / 课程信息

- form_type: `PRIVATE`
- field_count: 10

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661480479911_2875` | 课程id | 课程id | `textBox` | 单行文本 | false |
| 2 | `key_1661480481689_601338` | 课程名称 | 课程名称 | `textBox` | 单行文本 | false |
| 3 | `key_1661480517749_247973` | 课程来源 | 课程来源 | `singleSelect` | 单项选择 | false |
| 4 | `key_1661480519193_218683` | 授课方式 | 授课方式 | `singleSelect` | 单项选择 | false |
| 5 | `key_1661480583011_52131` | 讲师名称 | 讲师名称 | `textBox` | 单行文本 | false |
| 6 | `key_1661480593270_240124` | 课件数量 | 课件数量 | `number` | 数字 | false |
| 7 | `key_1661480608976_149036` | 开课日期 | 开课日期 | `date` | 日期 | false |
| 8 | `key_1661480622057_371994` | 学习人数 | 学习人数 | `number` | 数字 | false |
| 9 | `key_1661480632214_584536` | 完课人数 | 完课人数 | `number` | 数字 | false |
| 10 | `key_1661480650693_439951` | 课程考试平均成绩 | 课程考试平均成绩 | `number` | 数字 | false |

#### 字段 `key_1661480517749_247973` / 课程来源

选项枚举:

```json
[
  {
    "label": "自建",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "购买",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1661480519193_218683` / 授课方式

选项枚举:

```json
[
  {
    "label": "必学课",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "选学",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "专题课",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `fac117ecf99e472898d03606a99e5132` / 课程人员明细

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661480713533_352882` | 课程名称 | 课程名称 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1661480728745_23516` | 员工 | 员工 | `singleUserSelect` | 单选人员 | false |
| 3 | `key_1661480746298_36726` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |

#### 字段 `key_1661480713533_352882` / 课程名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e8bd8692d9f04e768c612baa57069cc4"]`
- association_type: `formInSameApplication`
- related_field: `key_1661480481689_601338`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 1
