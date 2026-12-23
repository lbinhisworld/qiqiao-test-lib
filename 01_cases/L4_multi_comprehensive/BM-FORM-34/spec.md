# BM-FORM-34 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-34`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-23`
- 源文件名: `202612152057871056.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 3

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `e6b111296a6a4b30903ed50287a6df47` / 报价产品
2. `b49b49c9f0564c0a9904c5e67cdcc2ad` / 报价单
3. `d292c8a9a039404082bc5452836cb97b` / 选择报价产品

- 环: `[["b49b49c9f0564c0a9904c5e67cdcc2ad", "d292c8a9a039404082bc5452836cb97b", "b49b49c9f0564c0a9904c5e67cdcc2ad"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `b49b49c9f0564c0a9904c5e67cdcc2ad` | `d292c8a9a039404082bc5452836cb97b` | `multiFormAssociation` | `key_1774577614308_485995` | 选择报价产品 |
| `b49b49c9f0564c0a9904c5e67cdcc2ad` | `e6b111296a6a4b30903ed50287a6df47` | `multiFormAssociation` | `key_1774577614308_485995` | 选择报价产品 |
| `d292c8a9a039404082bc5452836cb97b` | `b49b49c9f0564c0a9904c5e67cdcc2ad` | `foreignSelection` | `key_1774577436407_90156` | 报价单 |
| `d292c8a9a039404082bc5452836cb97b` | `e6b111296a6a4b30903ed50287a6df47` | `foreignSelection` | `key_1774577438780_548377` | 产品名称 |

## 表单与字段

### 表单 `e6b111296a6a4b30903ed50287a6df47` / 报价产品

- form_type: `PRIVATE`
- field_count: 13

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1770196736841_66904` | 报价产品 | 报价产品 | `textBox` | 单行文本 | true |
| 2 | `key_1770196824327_361840` | 产品图片 | 产品图片 | `imageUpload` | 图片上传 | false |
| 3 | `key_1774432396868_700741` | 产品型号 | 产品型号 | `textBox` | 单行文本 | false |
| 4 | `key_1774432398452_73081` | 产品功率 | 产品功率 | `textBox` | 单行文本 | false |
| 5 | `key_1774432399775_305252` | 产品净重 | 产品净重 | `textBox` | 单行文本 | false |
| 6 | `key_1774578853087_317547` | 产品承重 | 产品承重 | `textBox` | 单行文本 | false |
| 7 | `key_1774432401348_527886` | 产品尺寸 | 产品尺寸 | `textBox` | 单行文本 | false |
| 8 | `key_1774432439443_84246` | 系统配置 | 系统配置 | `textBox` | 单行文本 | false |
| 9 | `key_1774432448301_51349` | 游戏数量 | 游戏数量 | `textBox` | 单行文本 | false |
| 10 | `key_1774432446436_59344` | 电脑配置 | 电脑配置 | `textBox` | 单行文本 | false |
| 11 | `key_1774432468123_1206` | 眼镜配置 | 眼镜配置 | `textBox` | 单行文本 | false |
| 12 | `key_1774432482532_22650` | 玩家数量 | 玩家数量 | `textBox` | 单行文本 | false |
| 13 | `key_1774432491628_593744` | 其他 | 其他 | `textarea` | 多行文本 | false |

### 表单 `b49b49c9f0564c0a9904c5e67cdcc2ad` / 报价单

- form_type: `PRIVATE`
- field_count: 3

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1774577402253_64818` | 报价单号 | 报价单号 | `generateCode` | 流水号 | false |
| 2 | `key_1774577614308_485995` | 选择报价产品 | 选择报价产品 | `multiFormAssociation` | 多表关联 | true |
| 3 | `key_1774583593509_104683` | 报价单 | 报价单 | `fileupload` | 附件 | false |

#### 字段 `key_1774577614308_485995` / 选择报价产品

关联:
- relation_type: `multiFormAssociation`
- target_form_ids: `["d292c8a9a039404082bc5452836cb97b", "e6b111296a6a4b30903ed50287a6df47"]`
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

### 表单 `d292c8a9a039404082bc5452836cb97b` / 选择报价产品

- form_type: `PRIVATE`
- field_count: 15

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1774577436407_90156` | 报价单 | 报价单 | `foreignSelection` | 外键选择 | false |
| 2 | `key_1774577438780_548377` | 产品名称 | 产品名称 | `foreignSelection` | 外键选择 | false |
| 3 | `key_1774577129366_7518170` | 报价产品 | 报价产品 | `textBox` | 单行文本 | true |
| 4 | `key_1774577129366_9188141` | 产品图片 | 产品图片 | `imageUpload` | 图片上传 | false |
| 5 | `key_1774577129366_3332452` | 产品型号 | 产品型号 | `textBox` | 单行文本 | false |
| 6 | `key_1774577129366_2026433` | 产品功率 | 产品功率 | `textBox` | 单行文本 | false |
| 7 | `key_1774577129366_4137374` | 产品净重 | 产品净重 | `textBox` | 单行文本 | false |
| 8 | `key_1774578891036_42955` | 产品承重 | 产品承重 | `textBox` | 单行文本 | false |
| 9 | `key_1774577129366_989375` | 产品尺寸 | 产品尺寸 | `textBox` | 单行文本 | false |
| 10 | `key_1774577129366_3356686` | 系统配置 | 系统配置 | `textBox` | 单行文本 | false |
| 11 | `key_1774577129366_5754097` | 游戏数量 | 游戏数量 | `textBox` | 单行文本 | false |
| 12 | `key_1774577129366_4116758` | 电脑配置 | 电脑配置 | `textBox` | 单行文本 | false |
| 13 | `key_1774577129366_5213819` | 眼镜配置 | 眼镜配置 | `textBox` | 单行文本 | false |
| 14 | `key_1774577129367_3125890` | 玩家数量 | 玩家数量 | `textBox` | 单行文本 | false |
| 15 | `key_1774577185750_579493` | 其他 | 其他 | `textarea` | 多行文本 | false |

#### 字段 `key_1774577436407_90156` / 报价单

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["b49b49c9f0564c0a9904c5e67cdcc2ad"]`
- association_type: `formInSameApplication`
- related_field: `key_1774577402253_64818`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1774577438780_548377` / 产品名称

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["e6b111296a6a4b30903ed50287a6df47"]`
- association_type: `formInSameApplication`
- related_field: `key_1770196736841_66904`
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
- edge_count: 4
