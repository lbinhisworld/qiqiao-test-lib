# BM-FORM-20 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-20`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-02`
- 源文件名: `20261215-1404780796.zip`
- 业务域标签: `其他`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `d892b7945f724ec28c6540ba5bd87636` / 考勤日报

## 跨表边

（无）

## 表单与字段

### 表单 `d892b7945f724ec28c6540ba5bd87636` / 考勤日报

- form_type: `PRIVATE`
- field_count: 8

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1699492297060_9194` | 日报编码 | 日报编码 | `generateCode` | 流水号 | false |
| 2 | `key_1699493559090_6375` | 汇报人员 | 汇报人员 | `singleUserSelect` | 单选人员 | true |
| 3 | `key_1699493573955_439809` | 汇报日期 | 汇报日期 | `date` | 日期 | true |
| 4 | `key_1699514551446_10003` | 星期 | 星期 | `textBox` | 单行文本 | false |
| 5 | `key_1699493597027_111045` | 今日工作详情 | 今日工作详情 | `textarea` | 多行文本 | true |
| 6 | `key_1699493609242_138223` | 明日计划 | 明日计划 | `textarea` | 多行文本 | false |
| 7 | `key_1699493620688_34022` | 其他事项 | 其他事项 | `textarea` | 多行文本 | false |
| 8 | `key_1699493632151_85647` | 附件 | 附件 | `fileupload` | 附件 | false |

#### 字段 `key_1699514551446_10003` / 星期

公式原文: `"星期"+WEEKDAY(tabled892b7945f724ec28c6540ba5bd87636.key_1699493573955_439809) | &lt;span role="presentation" style="padding-right: 0.1px;"&gt;"星期" + &lt;span class="advmthd-cm-advmthd" attrid="WEEKDAY"&gt;WEEKDAY&lt;/span&gt; (&lt;span class="advmthd-cm-field" attrid="tabled892b7945f724ec28c6540ba5bd87636.key_1699493573955_439809"&gt;汇报日期&lt;/span&gt; )&lt;/span&gt;`

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
