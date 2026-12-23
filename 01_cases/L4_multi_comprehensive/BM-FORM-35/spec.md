# BM-FORM-35 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-35`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-10`
- 源文件名: `20261215-60839790.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 3

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `aaa854735cd54fe4a636981825be9c78` / 考试信息
2. `a3ceb4e6c5e74eb7a27d485837c1b460` / 考试成绩
3. `ebaeb8e17d2f41f090782cfa44be9133` / 考试人员明细

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `ebaeb8e17d2f41f090782cfa44be9133` | `aaa854735cd54fe4a636981825be9c78` | `foreignSelection` | `key_1661479841493_32260` | 考试名称 |
| `a3ceb4e6c5e74eb7a27d485837c1b460` | `aaa854735cd54fe4a636981825be9c78` | `foreignSelection` | `key_1661480370071_506660` | 考试名称 |

## 表单与字段

### 表单 `aaa854735cd54fe4a636981825be9c78` / 考试信息

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661479091294_272301` | 考试id | 考试id | `textBox` | 单行文本 | false |
| 2 | `key_1661479099022_40587` | 考试名称 | 考试名称 | `textBox` | 单行文本 | false |
| 3 | `key_1661479135142_836228` | 已答人数 | 已答人数 | `number` | 数字 | false |
| 4 | `key_1661479172785_191304` | 未达人数 | 未达人数 | `number` | 数字 | false |
| 5 | `key_1661479196959_72904` | 完成率 | 完成率 | `number` | 数字 | false |
| 6 | `key_1661479210699_127335` | 通过人数 | 通过人数 | `number` | 数字 | false |
| 7 | `key_1661479221419_115335` | 未通过人数 | 未通过人数 | `number` | 数字 | false |
| 8 | `key_1661479237253_546327` | 通过率 | 通过率 | `number` | 数字 | false |
| 9 | `key_1661479278457_119324` | 是否是外部考试 | 是否是外部考试 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1661479278457_119324` / 是否是外部考试

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "否",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `a3ceb4e6c5e74eb7a27d485837c1b460` / 考试成绩

- form_type: `PRIVATE`
- field_count: 16

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661398243720_367503` | 学员 | 学员 | `singleUserSelect` | 单选人员 | false |
| 2 | `key_1661480370071_506660` | 考试名称 | 考试名称 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1661398283923_248469` | 考试时长 | 考试时长 | `number` | 数字 | false |
| 4 | `key_1661398320131_154998` | 考试总分 | 考试总分 | `number` | 数字 | false |
| 5 | `key_1661398335530_111821` | 考试及格分 | 考试及格分 | `number` | 数字 | false |
| 6 | `key_1661398347140_40897` | 参考总人数 | 参考总人数 | `number` | 数字 | false |
| 7 | `key_1661480253124_475904` | 及格率 | 及格率 | `number` | 数字 | false |
| 8 | `key_1661480265922_717785` | 考试最高分 | 考试最高分 | `number` | 数字 | false |
| 9 | `key_1661480291294_514524` | 平均分 | 平均分 | `number` | 数字 | false |
| 10 | `key_1661398396808_45700` | 排名名次 | 排名名次 | `number` | 数字 | false |
| 11 | `key_1661398387756_333868` | 考试成绩 | 考试成绩 | `number` | 数字 | false |
| 12 | `key_1661480318868_523286` | 得分 | 得分 | `number` | 数字 | false |
| 13 | `key_1661398459151_6336` | 交卷时间 | 交卷时间 | `datetime` | 日期时间 | false |
| 14 | `key_1661398474758_136517` | 用时 | 用时 | `number` | 数字 | false |
| 15 | `key_1661398411438_523335` | 是否通过 | 是否通过 | `singleSelect` | 单项选择 | false |
| 16 | `key_1661398445068_288163` | 补考成绩 | 补考成绩 | `number` | 数字 | false |

#### 字段 `key_1661480370071_506660` / 考试名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["aaa854735cd54fe4a636981825be9c78"]`
- association_type: `formInSameApplication`
- related_field: `key_1661479099022_40587`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661398411438_523335` / 是否通过

选项枚举:

```json
[
  {
    "label": "不通过",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "通过",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `ebaeb8e17d2f41f090782cfa44be9133` / 考试人员明细

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661479841493_32260` | 考试名称 | 考试名称 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1661479935759_241156` | 员工 | 员工 | `singleUserSelect` | 单选人员 | false |
| 3 | `key_1661479949216_432215` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 4 | `key_1661479958611_139921` | 得分 | 得分 | `number` | 数字 | false |
| 5 | `key_1661479966509_724827` | 考试状态 | 考试状态 | `singleSelect` | 单项选择 | false |
| 6 | `key_1661480008738_6175` | 是否通过 | 是否通过 | `singleSelect` | 单项选择 | false |
| 7 | `key_1661480084281_102802` | 交卷时间 | 交卷时间 | `datetime` | 日期时间 | false |
| 8 | `key_1661480102037_52741` | 考试用时 | 考试用时 | `number` | 数字 | false |
| 9 | `key_1661480104675_174870` | 考试排名 | 考试排名 | `number` | 数字 | false |

#### 字段 `key_1661479841493_32260` / 考试名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["aaa854735cd54fe4a636981825be9c78"]`
- association_type: `formInSameApplication`
- related_field: `key_1661479099022_40587`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661479966509_724827` / 考试状态

选项枚举:

```json
[
  {
    "label": "未考",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已考",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1661480008738_6175` / 是否通过

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "否",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

## golden_assertion 摘要

- form_count: 3
- edge_count: 2
