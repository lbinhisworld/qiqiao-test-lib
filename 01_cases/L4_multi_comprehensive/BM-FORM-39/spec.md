# BM-FORM-39 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-39`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-08`
- 源文件名: `20261215-267851634.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 12

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e4451e71949c4ad191b059e16e70059b` / 项目关键指标库
2. `6392db5bd0b7b25bfd4525bc` / 项目_部门指标
3. `6392dbef67fa3253944ba998` / 设置指标
4. `a0b68f62195143be828c1228c032cb1a` / 部门季度考核表
5. `aa32600de9144199ab42a84b738fad04` / 员工季度考核表
6. `b3958bfbb33e4df6a0530ca48391f7e6` / 计算表
7. `b72271d9ce324913a0a0f0384f4bebed` / 项目关键指标库中间
8. `bc69afd7f01c48b790857973615c8a4c` / 项目关键指标录入
9. `cb7fa6d5a1764c63a7c9c3938172a3b3` / kpi部门指标自建表
10. `ce408325d5064aed975cdf5c66f86e72` / kpi部门指标部门重点
11. `e1192f1e7fbe4fc78ce14e7ef9e9c1cb` / kpi员工指标自建日常
12. `fa2cb846175b4081b0ce43ee5cbbc4f4` / kpi员工指标自建表

- 环: `[["bc69afd7f01c48b790857973615c8a4c", "b72271d9ce324913a0a0f0384f4bebed", "bc69afd7f01c48b790857973615c8a4c"], ["a0b68f62195143be828c1228c032cb1a", "cb7fa6d5a1764c63a7c9c3938172a3b3", "a0b68f62195143be828c1228c032cb1a"], ["a0b68f62195143be828c1228c032cb1a", "ce408325d5064aed975cdf5c66f86e72", "a0b68f62195143be828c1228c032cb1a"], ["aa32600de9144199ab42a84b738fad04", "e1192f1e7fbe4fc78ce14e7ef9e9c1cb", "aa32600de9144199ab42a84b738fad04"], ["aa32600de9144199ab42a84b738fad04", "fa2cb846175b4081b0ce43ee5cbbc4f4", "aa32600de9144199ab42a84b738fad04"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `fa2cb846175b4081b0ce43ee5cbbc4f4` | `aa32600de9144199ab42a84b738fad04` | `foreignSelection` | `key_1661418416323_5914` | 员工指标重点工作 |
| `a0b68f62195143be828c1228c032cb1a` | `e4451e71949c4ad191b059e16e70059b` | `foreignSelection` | `key_1670926823647_107662` | 项目名称 |
| `a0b68f62195143be828c1228c032cb1a` | `cb7fa6d5a1764c63a7c9c3938172a3b3` | `subform` | `key_1661417470138_972` | 项目重点工作 |
| `a0b68f62195143be828c1228c032cb1a` | `ce408325d5064aed975cdf5c66f86e72` | `subform` | `key_1661417471433_409254` | 部门重点工作 |
| `b72271d9ce324913a0a0f0384f4bebed` | `bc69afd7f01c48b790857973615c8a4c` | `foreignSelection` | `key_1661768285456_31006` | 关键指标 |
| `b72271d9ce324913a0a0f0384f4bebed` | `e4451e71949c4ad191b059e16e70059b` | `foreignSelection` | `key_1670579446507_268730` | 项目外键 |
| `6392db5bd0b7b25bfd4525bc` | `e4451e71949c4ad191b059e16e70059b` | `foreignSelection` | `key_1670568795505_182400` | 项目指标 |
| `6392db5bd0b7b25bfd4525bc` | `bc69afd7f01c48b790857973615c8a4c` | `foreignSelection` | `key_1670568795505_688419` | 项目关键指标库关联字段 |
| `cb7fa6d5a1764c63a7c9c3938172a3b3` | `a0b68f62195143be828c1228c032cb1a` | `foreignSelection` | `key_1661417398561_271422` | 部门指标项目重点 |
| `aa32600de9144199ab42a84b738fad04` | `e4451e71949c4ad191b059e16e70059b` | `foreignSelection` | `key_1670927042456_212632` | 项目名称 |
| `aa32600de9144199ab42a84b738fad04` | `fa2cb846175b4081b0ce43ee5cbbc4f4` | `subform` | `key_1661418577393_87670` | 部门重点工作计划 |
| `aa32600de9144199ab42a84b738fad04` | `e1192f1e7fbe4fc78ce14e7ef9e9c1cb` | `subform` | `key_1661418578881_391475` | 日常工作 |
| `e1192f1e7fbe4fc78ce14e7ef9e9c1cb` | `aa32600de9144199ab42a84b738fad04` | `foreignSelection` | `key_1661418537820_32305` | 员工指标日常工作 |
| `b3958bfbb33e4df6a0530ca48391f7e6` | `a0b68f62195143be828c1228c032cb1a` | `childFormAssociation` | `key_1661742148086_70828` | 部门绩效 |
| `b3958bfbb33e4df6a0530ca48391f7e6` | `aa32600de9144199ab42a84b738fad04` | `childFormAssociation` | `key_1661769774732_150967` | 员工绩效 |
| `ce408325d5064aed975cdf5c66f86e72` | `a0b68f62195143be828c1228c032cb1a` | `foreignSelection` | `key_1661417439386_417927` | 部门指标部门重点 |
| `bc69afd7f01c48b790857973615c8a4c` | `b72271d9ce324913a0a0f0384f4bebed` | `multiFormAssociation` | `key_1661768458585_6290` | 关键指标评分 |
| `bc69afd7f01c48b790857973615c8a4c` | `e4451e71949c4ad191b059e16e70059b` | `multiFormAssociation` | `key_1661768458585_6290` | 关键指标评分 |
| `6392dbef67fa3253944ba998` | `b72271d9ce324913a0a0f0384f4bebed` | `multiFormAssociation` | `key_1670568943392_93695` | 关键指标评分 |
| `6392dbef67fa3253944ba998` | `e4451e71949c4ad191b059e16e70059b` | `multiFormAssociation` | `key_1670568943392_93695` | 关键指标评分 |

## 表单与字段

### 表单 `e4451e71949c4ad191b059e16e70059b` / 项目关键指标库

- form_type: `PRIVATE`
- field_count: 2

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1670568223510_193140` | 项目 | 项目 | `textBox` | 单行文本 | false |
| 2 | `key_1661768562630_82174` | 项目状态 | 项目状态 | `singleSelect` | 单项选择 | false |

#### 字段 `key_1661768562630_82174` / 项目状态

选项枚举:

```json
[
  {
    "label": "启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "不启用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `6392db5bd0b7b25bfd4525bc` / 项目_部门指标

- form_type: `PRIVATE`
- field_count: 11

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1670568795505_182400` | 关联指标库 | 项目指标 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1670568795505_785709` | 项目名称 | 部门指标 | `singleDepartmentSelect` | 单选部门 | true |
| 3 | `key_1670568795505_138405` | 年度 | 年度 | `date` | 日期 | true |
| 4 | `key_1670568795505_513327` | 季度 | 季度 | `singleSelect` | 单项选择 | false |
| 5 | `key_1670568795505_33408` | 合约指标 | 合约指标 | `number` | 数字 | true |
| 6 | `key_1670568795505_595140` | 安全质量环保指标 | 安全质量环保指标 | `number` | 数字 | true |
| 7 | `key_1670568795505_596410` | 进度指标 | 进度指标 | `number` | 数字 | true |
| 8 | `key_1670568795505_412140` | 科研指标 | 科研指标 | `number` | 数字 | true |
| 9 | `key_1670568795505_234867` | 财务指标 | 财务指标 | `number` | 数字 | true |
| 10 | `key_1670568795505_444472` | 物资指标 | 物资指标 | `number` | 数字 | true |
| 11 | `key_1670568795505_688419` | 项目关键指标库关联字段 | 项目关键指标库关联字段 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1670568795505_182400` / 项目指标

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e4451e71949c4ad191b059e16e70059b"]`
- association_type: `formInSameApplication`
- related_field: `key_1661482036392_538150`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1670568795505_513327` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1670568795505_688419` / 项目关键指标库关联字段

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["bc69afd7f01c48b790857973615c8a4c"]`
- association_type: `formInSameApplication`
- related_field: `key_1661476710513_47289`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `6392dbef67fa3253944ba998` / 设置指标

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1670568943391_223689` | 系统编码 | 系统编码 | `generateCode` | 流水号 | false |
| 2 | `key_1670568943391_515243` | 项目状态 | 项目状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1670568943391_34473` | 年度 | 年度 | `date` | 日期 | true |
| 4 | `key_1670568943392_372893` | 季度 | 季度 | `singleSelect` | 单项选择 | true |
| 5 | `key_1670568943392_93695` | 关键指标评分 | 关键指标评分 | `multiFormAssociation` | 多表关联 | true |

#### 字段 `key_1670568943391_515243` / 项目状态

选项枚举:

```json
[
  {
    "label": "启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "不启用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1670568943392_372893` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1670568943392_93695` / 关键指标评分

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["b72271d9ce324913a0a0f0384f4bebed", "e4451e71949c4ad191b059e16e70059b"]`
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

### 表单 `a0b68f62195143be828c1228c032cb1a` / 部门季度考核表

- form_type: `PRIVATE`
- field_count: 14

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661476212963_277030` | 系统编号 | 系统编号 | `generateCode` | 流水号 | false |
| 2 | `key_1670571543416_36780` | 填报日期 | 填报日期 | `date` | 日期 | false |
| 3 | `key_1661417134951_262747` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1670930152120_352747` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1661417134951_618700` | 年度 | 年度 | `date` | 日期 | true |
| 6 | `key_1661417134951_200829` | 季度 | 季度 | `singleSelect` | 单项选择 | true |
| 7 | `key_1670926823647_107662` | 项目 | 项目名称 | `foreignSelection` | 外键选择 | true |
| 8 | `key_1661417470138_972` | 项目重点工作 | 项目重点工作 | `subform` | 子表单 | true |
| 9 | `key_1661417471433_409254` | 部门重点工作 | 部门重点工作 | `subform` | 子表单 | true |
| 10 | `key_1661417695506_587629` | 考核打分 | 考核打分 | `number` | 数字 | true |
| 11 | `key_1662342606318_299801` | 考核评价结果 | 考核评价结果 | `singleSelect` | 单项选择 | true |
| 12 | `key_1661417738293_581435` | 考核评价 | 考核评价 | `textarea` | 多行文本 | true |
| 13 | `key_1670575640577_229636` | 权重得分 | 权重得分 | `number` | 数字 | false |
| 14 | `key_1670575643482_195027` | 绩效得分 | 绩效得分 | `number` | 数字 | false |

#### 字段 `key_1661417134951_200829` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1670926823647_107662` / 项目名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e4451e71949c4ad191b059e16e70059b"]`
- association_type: `formInSameApplication`
- related_field: `key_1670568223510_193140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661417470138_972` / 项目重点工作

关联:
- relation_type: `subform`
- target_form_ids: `["cb7fa6d5a1764c63a7c9c3938172a3b3"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1661417398561_271422",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661417274256_523153",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661417282066_739862",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661417471433_409254` / 部门重点工作

关联:
- relation_type: `subform`
- target_form_ids: `["ce408325d5064aed975cdf5c66f86e72"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1661417439386_417927",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661417382522_409709",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661417382522_296663",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662342606318_299801` / 考核评价结果

选项枚举:

```json
[
  {
    "label": "优秀",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "良好",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "称职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "基本称职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "需改进",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `aa32600de9144199ab42a84b738fad04` / 员工季度考核表

- form_type: `PRIVATE`
- field_count: 14

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661476317604_274732` | 系统编号 | 系统编号 | `generateCode` | 流水号 | false |
| 2 | `key_1670570065286_153835` | 填报日期 | 填报日期 | `date` | 日期 | false |
| 3 | `key_1661416860598_233789` | 姓名 | 姓名 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1670570156110_75537` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1661416961809_414458` | 年度 | 年度 | `date` | 日期 | true |
| 6 | `key_1661416988575_526165` | 季度 | 季度 | `singleSelect` | 单项选择 | true |
| 7 | `key_1670927042456_212632` | 项目名称 | 项目名称 | `foreignSelection` | 外键选择 | true |
| 8 | `key_1661418577393_87670` | 部门重点工作计划 | 部门重点工作计划 | `subform` | 子表单 | true |
| 9 | `key_1661418578881_391475` | 日常工作 | 日常工作 | `subform` | 子表单 | true |
| 10 | `key_1661418621459_418664` | 考核打分 | 考核打分 | `number` | 数字 | true |
| 11 | `key_1662342704434_597611` | 考核评价结果 | 考核评价结果 | `singleSelect` | 单项选择 | true |
| 12 | `key_1661418623263_568` | 多行文本1 | 考核评价 | `textarea` | 多行文本 | true |
| 13 | `key_1670575944033_284431` | 权重得分 | 权重得分 | `number` | 数字 | false |
| 14 | `key_1670575946497_628523` | 绩效得分 | 绩效得分 | `number` | 数字 | false |

#### 字段 `key_1661416988575_526165` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1670927042456_212632` / 项目名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e4451e71949c4ad191b059e16e70059b"]`
- association_type: `formInSameApplication`
- related_field: `key_1670568223510_193140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661418577393_87670` / 部门重点工作计划

关联:
- relation_type: `subform`
- target_form_ids: `["fa2cb846175b4081b0ce43ee5cbbc4f4"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1661418416323_5914",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661418454691_388714",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661418455725_256371",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1661418578881_391475` / 日常工作

关联:
- relation_type: `subform`
- target_form_ids: `["e1192f1e7fbe4fc78ce14e7ef9e9c1cb"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1661418537820_32305",
    "widgetType": "foreignSelection",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661418514571_7421",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1661418514571_313991",
    "widgetType": "textarea",
    "permissionType": "DEFAULT",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1662342704434_597611` / 考核评价结果

选项枚举:

```json
[
  {
    "label": "优秀",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "良好",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "称职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "基本称职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "需改进",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `b3958bfbb33e4df6a0530ca48391f7e6` / 计算表

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661742097810_481083` | 生成编码1 | 系统编码 | `generateCode` | 流水号 | false |
| 2 | `key_1661742148086_70828` | 部门绩效 | 部门绩效 | `childFormAssociation` | 子表单关联 | false |
| 3 | `key_1661769774732_150967` | 员工绩效 | 员工绩效 | `childFormAssociation` | 子表单关联 | false |

#### 字段 `key_1661742148086_70828` / 部门绩效

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["a0b68f62195143be828c1228c032cb1a"]`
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

#### 字段 `key_1661769774732_150967` / 员工绩效

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["aa32600de9144199ab42a84b738fad04"]`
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

### 表单 `b72271d9ce324913a0a0f0384f4bebed` / 项目关键指标库中间

- form_type: `PRIVATE`
- field_count: 11

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1670579436636_205393` | 项目 | 项目 | `textBox` | 单行文本 | false |
| 2 | `key_1661768285456_31006` | 项目关键指标库关联字段 | 关键指标 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1670579446507_268730` | 关联项目指标 | 项目外键 | `foreignSelection` | 外键选择 | false |
| 4 | `key_1668494485864_369131` | 年度 | 年度 | `date` | 日期 | true |
| 5 | `key_1668494508702_4840` | 季度 | 季度 | `singleSelect` | 单项选择 | false |
| 6 | `key_1661768285456_846391` | 合约指标 | 合约指标 | `number` | 数字 | true |
| 7 | `key_1661768285456_30273` | 安全质量环保指标 | 安全质量环保指标 | `number` | 数字 | true |
| 8 | `key_1661768285456_847515` | 进度指标 | 进度指标 | `number` | 数字 | true |
| 9 | `key_1661768285456_245473` | 科研指标 | 科研指标 | `number` | 数字 | true |
| 10 | `key_1661768285456_15021` | 财务指标 | 财务指标 | `number` | 数字 | true |
| 11 | `key_1661768285456_583270` | 物资指标 | 物资指标 | `number` | 数字 | true |

#### 字段 `key_1661768285456_31006` / 关键指标

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["bc69afd7f01c48b790857973615c8a4c"]`
- association_type: `formInSameApplication`
- related_field: `key_1661476710513_47289`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1670579446507_268730` / 项目外键

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e4451e71949c4ad191b059e16e70059b"]`
- association_type: `formInSameApplication`
- related_field: `key_1670568223510_193140`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1668494508702_4840` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

### 表单 `bc69afd7f01c48b790857973615c8a4c` / 项目关键指标录入

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661476710513_47289` | 系统编码 | 系统编码 | `generateCode` | 流水号 | false |
| 2 | `key_1661768603790_201508` | 项目状态 | 项目状态 | `singleSelect` | 单项选择 | false |
| 3 | `key_1668494240056_59598` | 年度 | 年度 | `date` | 日期 | true |
| 4 | `key_1668494272336_130675` | 季度 | 季度 | `singleSelect` | 单项选择 | true |
| 5 | `key_1661768458585_6290` | 关键指标评分 | 关键指标评分 | `multiFormAssociation` | 多表关联 | true |

#### 字段 `key_1661768603790_201508` / 项目状态

选项枚举:

```json
[
  {
    "label": "启用",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "不启用",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1668494272336_130675` / 季度

选项枚举:

```json
[
  {
    "label": "一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1661768458585_6290` / 关键指标评分

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["b72271d9ce324913a0a0f0384f4bebed", "e4451e71949c4ad191b059e16e70059b"]`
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

### 表单 `cb7fa6d5a1764c63a7c9c3938172a3b3` / kpi部门指标自建表

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661417398561_271422` | 部门指标项目重点 | 部门指标项目重点 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1661417274256_523153` | 工作计划 | 工作计划 | `textarea` | 多行文本 | true |
| 3 | `key_1661417282066_739862` | 完成情况 | 完成情况 | `textarea` | 多行文本 | true |

#### 字段 `key_1661417398561_271422` / 部门指标项目重点

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0b68f62195143be828c1228c032cb1a"]`
- association_type: `formInSameApplication`
- related_field: `key_1661417134951_262747`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `ce408325d5064aed975cdf5c66f86e72` / kpi部门指标部门重点

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661417439386_417927` | 部门指标部门重点 | 部门指标部门重点 | `foreignSelection` | 外键选择 | true |
| 2 | `key_1661417382522_409709` | 工作计划 | 工作计划 | `textarea` | 多行文本 | true |
| 3 | `key_1661417382522_296663` | 完成情况 | 完成情况 | `textarea` | 多行文本 | true |

#### 字段 `key_1661417439386_417927` / 部门指标部门重点

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0b68f62195143be828c1228c032cb1a"]`
- association_type: `formInSameApplication`
- related_field: `key_1661417134951_262747`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `e1192f1e7fbe4fc78ce14e7ef9e9c1cb` / kpi员工指标自建日常

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661418537820_32305` | 员工指标日常工作 | 员工指标日常工作 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1661418514571_7421` | 工作计划 | 工作计划 | `textarea` | 多行文本 | true |
| 3 | `key_1661418514571_313991` | 完成情况 | 完成情况 | `textarea` | 多行文本 | true |

#### 字段 `key_1661418537820_32305` / 员工指标日常工作

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["aa32600de9144199ab42a84b738fad04"]`
- association_type: `formInSameApplication`
- related_field: `key_1661416860598_233789`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `fa2cb846175b4081b0ce43ee5cbbc4f4` / kpi员工指标自建表

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1661418416323_5914` | 员工指标重点工作 | 员工指标重点工作 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1661418454691_388714` | 工作计划 | 工作计划 | `textarea` | 多行文本 | true |
| 3 | `key_1661418455725_256371` | 完成情况 | 完成情况 | `textarea` | 多行文本 | true |

#### 字段 `key_1661418416323_5914` / 员工指标重点工作

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["aa32600de9144199ab42a84b738fad04"]`
- association_type: `formInSameApplication`
- related_field: `key_1661416860598_233789`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 12
- edge_count: 20
