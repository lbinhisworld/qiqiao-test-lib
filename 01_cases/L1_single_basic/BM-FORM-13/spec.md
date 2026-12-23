# BM-FORM-13 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-13`
- 梯度: `L1_single_basic`
- 包编号: `PKG-19`
- 源文件名: `202612151522028985.zip`
- 业务域标签: `CRM类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `68c8c207881800279d169027` / 工作日

## 跨表边

（无）

## 表单与字段

### 表单 `68c8c207881800279d169027` / 工作日

- form_type: `PUBLIC`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1757987352605_720522` | 年份 | 年份 | `date` | 日期 | false |
| 2 | `key_1757987374051_3923` | 日期 | 日期 | `date` | 日期 | false |
| 3 | `key_1757987380057_31286` | 星期 | 星期 | `singleSelect` | 单项选择 | false |
| 4 | `key_1757987386781_252394` | 是否工作日 | 是否工作日 | `singleSelect` | 单项选择 | false |
| 5 | `key_1757987392501_445075` | 假期说明 | 假期说明 | `textBox` | 单行文本 | false |

#### 字段 `key_1757987380057_31286` / 星期

选项枚举:

```json
[
  {
    "label": "一",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "五",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "六",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "七",
    "value": "7",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1757987386781_252394` / 是否工作日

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

- form_count: 1
- edge_count: 0
