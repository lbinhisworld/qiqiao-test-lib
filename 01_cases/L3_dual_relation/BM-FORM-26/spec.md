# BM-FORM-26 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-26`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-21`
- 源文件名: `202612151752599906.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a4889a51af0f630533e163f93e19d0b5` / 任务管理表
2. `ada404084a179e6563878fb5b57fb0bd` / 任务完成明细表

- 环: `[["a4889a51af0f630533e163f93e19d0b5", "ada404084a179e6563878fb5b57fb0bd", "a4889a51af0f630533e163f93e19d0b5"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `a4889a51af0f630533e163f93e19d0b5` | `ada404084a179e6563878fb5b57fb0bd` | `subform` | `key_1653465810571_162291` | 任务跟进明细 |
| `ada404084a179e6563878fb5b57fb0bd` | `a4889a51af0f630533e163f93e19d0b5` | `foreignSelection` | `key_1653465912184_368` | 任务名称 |

## 表单与字段

### 表单 `a4889a51af0f630533e163f93e19d0b5` / 任务管理表

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1653460816220_347563` | 任务内容编码 | 任务内容编码 | `generateCode` | 流水号 | false |
| 2 | `key_1653464480527_171964` | 任务名称 | 任务名称 | `textBox` | 单行文本 | true |
| 3 | `key_1653460229641_73973` | 新增客户数量 | 新增客户数量 | `number` | 数字 | true |
| 4 | `key_1653460231040_47383` | 新增项目数 | 新增项目数 | `number` | 数字 | true |
| 5 | `key_1653460232457_2945` | 拜访客户数 | 拜访客户数 | `number` | 数字 | true |
| 6 | `key_1653464572397_647377` | 任务结束日期 | 任务结束日期 | `date` | 日期 | true |
| 7 | `key_1653464549809_231762` | 任务开始日期 | 任务开始日期 | `date` | 日期 | true |
| 8 | `key_1653460599970_587901` | 任务归属部门 | 任务归属部门 | `multiDepartmentSelect` | 多选部门 | true |
| 9 | `key_1653465810571_162291` | 任务跟进明细 | 任务跟进明细 | `subform` | 子表单 | true |

#### 字段 `key_1653465810571_162291` / 任务跟进明细

关联:
- relation_type: `subform`
- target_form_ids: `["ada404084a179e6563878fb5b57fb0bd"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1653465682821_95464",
    "widgetType": "singleUserSelect",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1653465376032_286294",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1653465377372_11770",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1653465378377_768173",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1653465437187_99122",
    "widgetType": "date",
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

### 表单 `ada404084a179e6563878fb5b57fb0bd` / 任务完成明细表

- form_type: `PRIVATE`
- field_count: 6

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1653465912184_368` | 任务名称 | 任务名称 | `foreignSelection` | 外键选择 | true |
| 2 | `key_1653465682821_95464` | 任务跟进人员 | 任务跟进人员 | `singleUserSelect` | 单选人员 | true |
| 3 | `key_1653465376032_286294` | 新增客户数量 | 新增客户数量 | `number` | 数字 | true |
| 4 | `key_1653465377372_11770` | 新增项目数量 | 新增项目数量 | `number` | 数字 | true |
| 5 | `key_1653465378377_768173` | 拜访客户数 | 拜访客户数 | `number` | 数字 | true |
| 6 | `key_1653465437187_99122` | 任务跟进日期 | 任务跟进日期 | `date` | 日期 | true |

#### 字段 `key_1653465912184_368` / 任务名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a4889a51af0f630533e163f93e19d0b5"]`
- association_type: `formInSameApplication`
- related_field: `key_1653464480527_171964`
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
- edge_count: 2
