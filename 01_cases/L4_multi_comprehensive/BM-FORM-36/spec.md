# BM-FORM-36 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-36`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-26`
- 源文件名: `20261215396549489.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 4

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a4d0a189103bf5ec2bb0615d22dd32ed` / 绩效考核
2. `a90725334efcf9e21c0f5caa51690028` / 考核模板
3. `ae72f8d4c68dcc218db7597938670dd2` / 绩效考核评分
4. `b77b4c65d857baf53033e51fb1877e6f` / 考核指标

- 环: `[["a90725334efcf9e21c0f5caa51690028", "b77b4c65d857baf53033e51fb1877e6f", "a90725334efcf9e21c0f5caa51690028"], ["a4d0a189103bf5ec2bb0615d22dd32ed", "ae72f8d4c68dcc218db7597938670dd2", "a4d0a189103bf5ec2bb0615d22dd32ed"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `ae72f8d4c68dcc218db7597938670dd2` | `a4d0a189103bf5ec2bb0615d22dd32ed` | `foreignSelection` | `key_1662452568644_14258` | 绩效考核 |
| `ae72f8d4c68dcc218db7597938670dd2` | `b77b4c65d857baf53033e51fb1877e6f` | `foreignSelection` | `key_1662452625950_10953` | 考核指标 |
| `a90725334efcf9e21c0f5caa51690028` | `b77b4c65d857baf53033e51fb1877e6f` | `subform` | `key_1662452261849_515171` | 考核指标明细 |
| `b77b4c65d857baf53033e51fb1877e6f` | `a90725334efcf9e21c0f5caa51690028` | `foreignSelection` | `key_1662452186735_142711` | 考核模板 |
| `a4d0a189103bf5ec2bb0615d22dd32ed` | `a90725334efcf9e21c0f5caa51690028` | `foreignSelection` | `key_1662453091870_409289` | 考核模板 |
| `a4d0a189103bf5ec2bb0615d22dd32ed` | `ae72f8d4c68dcc218db7597938670dd2` | `multiFormAssociation` | `key_1662453010943_307869` | 考核评分明细 |
| `a4d0a189103bf5ec2bb0615d22dd32ed` | `b77b4c65d857baf53033e51fb1877e6f` | `multiFormAssociation` | `key_1662453010943_307869` | 考核评分明细 |

## 表单与字段

### 表单 `a4d0a189103bf5ec2bb0615d22dd32ed` / 绩效考核

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1662451528704_15778` | 单号 | 单号 | `generateCode` | 流水号 | false |
| 2 | `key_1662451708498_47437` | 考核月 | 考核月 | `date` | 日期 | false |
| 3 | `key_1662451570059_588819` | 姓名 | 被考核人 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1662451573250_70798` | 部门 | 所属考核部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1662453091870_409289` | 考核模板 | 考核模板 | `foreignSelection` | 外键选择 | false |
| 6 | `key_1662453010943_307869` | 考核评分明细 | 考核评分明细 | `multiFormAssociation` | 多表关联 | false |
| 7 | `key_1662453219465_233732` | 自评总分 | 自评总分 | `number` | 数字 | false |
| 8 | `key_1662453244024_246994` | 评分总分 | 评分总分 | `number` | 数字 | false |
| 9 | `key_1662451632075_74762` | 绩效考核得分 | 绩效考核得分 | `number` | 数字 | false |

#### 字段 `key_1662453091870_409289` / 考核模板

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a90725334efcf9e21c0f5caa51690028"]`
- association_type: `formInSameApplication`
- related_field: `key_1662452071378_143720`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662453010943_307869` / 考核评分明细

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["ae72f8d4c68dcc218db7597938670dd2", "b77b4c65d857baf53033e51fb1877e6f"]`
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

#### 字段 `key_1662453219465_233732` / 自评总分

公式原文: `AVERAGE(tablea4d0a189103bf5ec2bb0615d22dd32ed.key_1662453010943_307869.key_1662452810468_96587)`

#### 字段 `key_1662453244024_246994` / 评分总分

公式原文: `AVERAGE(tablea4d0a189103bf5ec2bb0615d22dd32ed.key_1662453010943_307869.key_1662452667161_81435)`

#### 字段 `key_1662451632075_74762` / 绩效考核得分

公式原文: `SUM(tablea4d0a189103bf5ec2bb0615d22dd32ed.key_1662453010943_307869.key_1662452688609_396793)`

### 表单 `a90725334efcf9e21c0f5caa51690028` / 考核模板

- form_type: `PRIVATE`
- field_count: 6

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1662452038691_271675` | 考核模板编号 | 考核模板编号 | `generateCode` | 流水号 | false |
| 2 | `key_1662452071378_143720` | 考核模板名称 | 考核模板名称 | `textBox` | 单行文本 | false |
| 3 | `key_1662452107774_711641` | 考核部门 | 考核部门 | `multiDepartmentSelect` | 多选部门 | false |
| 4 | `key_1662452110207_63703` | 被考核人范围 | 被考核人范围 | `multiUserSelect` | 多选人员 | false |
| 5 | `key_1662452261849_515171` | 考核指标明细 | 考核指标明细 | `subform` | 子表单 | false |
| 6 | `key_1662452148730_85287` | 总权重 | 总权重 | `number` | 数字 | false |

#### 字段 `key_1662452261849_515171` / 考核指标明细

关联:
- relation_type: `subform`
- target_form_ids: `["b77b4c65d857baf53033e51fb1877e6f"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1662451969997_103392",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1662451397636_189049",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1662451979807_39685",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1662451452530_482140",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662452148730_85287` / 总权重

公式原文: `SUM(tablea90725334efcf9e21c0f5caa51690028.key_1662452261849_515171.key_1662451452530_482140)*100`

### 表单 `ae72f8d4c68dcc218db7597938670dd2` / 绩效考核评分

- form_type: `PRIVATE`
- field_count: 10

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1662452568644_14258` | 绩效考核 | 绩效考核 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1662452625950_10953` | 考核指标 | 考核指标 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1662452568643_156839` | 类别 | 类别 | `textBox` | 单行文本 | false |
| 4 | `key_1662452568644_220901` | 考核指标权重 | 考核指标权重 | `number` | 数字 | false |
| 5 | `key_1662452568644_788467` | 评分标准 | 评分标准 | `textarea` | 多行文本 | false |
| 6 | `key_1662452810468_96587` | 自评分 | 自评分 | `number` | 数字 | false |
| 7 | `key_1662452799649_40740` | 情况说明 | 情况说明 | `textarea` | 多行文本 | false |
| 8 | `key_1662452667161_81435` | 考核评分 | 考核评分 | `number` | 数字 | false |
| 9 | `key_1662452873693_53111` | 评语备注 | 评语备注 | `textarea` | 多行文本 | false |
| 10 | `key_1662452688609_396793` | 考核得分 | 考核得分 | `number` | 数字 | false |

#### 字段 `key_1662452568644_14258` / 绩效考核

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a4d0a189103bf5ec2bb0615d22dd32ed"]`
- association_type: `formInSameApplication`
- related_field: `key_1662451528704_15778`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662452625950_10953` / 考核指标

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b77b4c65d857baf53033e51fb1877e6f"]`
- association_type: `formInSameApplication`
- related_field: `key_1662451397636_189049`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662452688609_396793` / 考核得分

公式原文: `tableae72f8d4c68dcc218db7597938670dd2.key_1662452568644_220901*tableae72f8d4c68dcc218db7597938670dd2.key_1662452667161_81435`

### 表单 `b77b4c65d857baf53033e51fb1877e6f` / 考核指标

- form_type: `PRIVATE`
- field_count: 7

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1662452186735_142711` | 考核模板 | 考核模板 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1662451969997_103392` | 类别 | 类别 | `textBox` | 单行文本 | false |
| 3 | `key_1662451397636_189049` | 考核指标 | 考核指标 | `textBox` | 单行文本 | false |
| 4 | `key_1662451452530_482140` | 考核指标权重 | 考核指标权重 | `number` | 数字 | false |
| 5 | `key_1662451979807_39685` | 评分标准 | 评分标准 | `textarea` | 多行文本 | false |
| 6 | `key_1662516229932_13314` | 适用部门 | 考核部门 | `multiDepartmentSelect` | 多选部门 | false |
| 7 | `key_1662516227129_51973` | 被考核范围 | 被考核人范围 | `multiUserSelect` | 多选人员 | false |

#### 字段 `key_1662452186735_142711` / 考核模板

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a90725334efcf9e21c0f5caa51690028"]`
- association_type: `formInSameApplication`
- related_field: `key_1662452071378_143720`
- display_fields:

```json
[]
```
- write_mappings:

```json
[
  {
    "thisFormField": "key_1662516229932_13314",
    "associationTableField": "",
    "userField": null
  },
  {
    "thisFormField": "key_1662516227129_51973",
    "associationTableField": "",
    "userField": null
  }
]
```

## golden_assertion 摘要

- form_count: 4
- edge_count: 7
