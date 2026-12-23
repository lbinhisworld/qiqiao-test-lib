# BM-FORM-31 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-31`
- 梯度: `L3_dual_relation`
- 包编号: `PKG-16`
- 源文件名: `20261215129426714.zip`
- 业务域标签: `项目管理类`（粗分类标签，非业务解读）
- 表数量: 2

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `c427425df6eb4de1b86c1fc7fdaa2bd1` / 基地直发明细
2. `c1f59602a7bd48aaac8745d41d7993f0` / 基地直发

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `c1f59602a7bd48aaac8745d41d7993f0` | `c427425df6eb4de1b86c1fc7fdaa2bd1` | `relatedQuery` | `key_1654821828560_33098` | 明细表 |

## 表单与字段

### 表单 `c427425df6eb4de1b86c1fc7fdaa2bd1` / 基地直发明细

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1650880962472_54998` | billcode | 单号 | `textBox` | 单行文本 | false |
| 2 | `key_1650869936581_8439` | billtype | 单据类型 | `textBox` | 单行文本 | false |
| 3 | `key_1650868477489_180073` | mattypel3name | 窗型 | `textBox` | 单行文本 | false |
| 4 | `key_1650868523597_106656` | matcode | 物料编码 | `textBox` | 单行文本 | false |
| 5 | `key_1650868539615_125224` | matname | 物料名称 | `textBox` | 单行文本 | false |
| 6 | `key_1650868582279_32770` | qty | 数量 | `textBox` | 单行文本 | false |
| 7 | `key_1650868642766_56760` | orderno | 批号 | `textBox` | 单行文本 | false |
| 8 | `key_1650868685903_46409` | unitbasic | 库存单位 | `textBox` | 单行文本 | false |
| 9 | `key_1651219318054_28988` | 实际收获数量 | 实际收货数量 | `textBox` | 单行文本 | false |
| 10 | `key_1650868747145_467517` | model | 规格 | `textBox` | 单行文本 | false |
| 11 | `key_1650868781386_167795` | model2 | 规格2 | `textBox` | 单行文本 | false |
| 12 | `key_1654562734065_189573` | spmemo | 物料进度备注 | `textBox` | 单行文本 | false |

### 表单 `c1f59602a7bd48aaac8745d41d7993f0` / 基地直发

- form_type: `PRIVATE`
- field_count: 15

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1650765263405_167428` | billcode | 单号 | `textBox` | 单行文本 | false |
| 2 | `key_1650769198757_10444` | billtype | 单据类型 | `textBox` | 单行文本 | false |
| 3 | `key_1650769304901_90480` | engineer | 工程名称 | `textBox` | 单行文本 | false |
| 4 | `key_1650769413687_181562` | delivertime | 出货时间 | `datetime` | 日期时间 | false |
| 5 | `key_1650769747829_164848` | orderno | 销售订单 | `textBox` | 单行文本 | false |
| 6 | `key_1650769650943_36724` | remarks | 备注 | `textBox` | 单行文本 | false |
| 7 | `key_1650769501879_57094` | carno | 车牌 | `textBox` | 单行文本 | false |
| 8 | `key_1650769573795_87681` | orderdate | 下单时间 | `datetime` | 日期时间 | false |
| 9 | `key_1651216777740_8528` | 签收 | 签收状态 | `textBox` | 单行文本 | false |
| 10 | `key_1654758084936_32160` | 签收人 | 签收人 | `multiUserSelect` | 多选人员 | false |
| 11 | `key_1652150568765_673596` | 司机是否确认 | 司机确认 | `textBox` | 单行文本 | false |
| 12 | `key_1652423730848_181800` | 暂放区域 | 暂放区域 | `textBox` | 单行文本 | false |
| 13 | `key_1652423745340_198957` | 上楼区域 | 上楼存放区域 | `textBox` | 单行文本 | false |
| 14 | `key_1652423802264_57594` | 存放位置上传 | 存放照片上传 | `fileupload` | 附件 | false |
| 15 | `key_1654821828560_33098` | 关联查询1 | 明细表 | `relatedQuery` | 关联查询 | false |

#### 字段 `key_1654821828560_33098` / 明细表

关联:
- relation_type: `relatedQuery`
- target_form_ids: `["c427425df6eb4de1b86c1fc7fdaa2bd1"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1650880962472_54998",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650869936581_8439",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868477489_180073",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868523597_106656",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868539615_125224",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868582279_32770",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868642766_56760",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868685903_46409",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1651219318054_28988",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868747145_467517",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1650868781386_167795",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1654562734065_189573",
    "widgetType": "textBox",
    "permissionType": "READONLY",
    "title": null,
    "fieldName": null
  }
]
```
- write_mappings:

```json
[]
```

## golden_assertion 摘要

- form_count: 2
- edge_count: 1
