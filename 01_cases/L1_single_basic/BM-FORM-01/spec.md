# BM-FORM-01 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-01`
- 梯度: `L1_single_basic`
- 包编号: `PKG-03`
- 源文件名: `20261215-1648781180.zip`
- 业务域标签: `设备巡检类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `b974285ffa17469c878ef67048ca20d0` / 二区agv电池加水

## 跨表边

（无）

## 表单与字段

### 表单 `b974285ffa17469c878ef67048ca20d0` / 二区agv电池加水

- form_type: `PRIVATE`
- field_count: 5

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1646095113543_296415` | 车身编号 | 车身编号 | `singleSelect` | 单项选择 | true |
| 2 | `key_1654067551738_4408` | 铅酸蓄电池编号1 | 铅酸蓄电池编号1 | `singleSelect` | 单项选择 | true |
| 3 | `key_1637116301958_209168` | 加水人员 | 加水人员 | `multiUserSelect` | 多选人员 | true |
| 4 | `key_1637115501466_192109` | 加水日期 | 加水日期 | `date` | 日期 | true |
| 5 | `key_1637116426580_475929` | 加水确认 | 加水确认 | `singleSelect` | 单项选择 | true |

#### 字段 `key_1646095113543_296415` / 车身编号

选项枚举:

```json
[
  {
    "label": "4#AGV",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "6#AGV",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "12#AGV",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "13#AGV",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "14#AGV",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "16#AGV",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1#AGV",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2#AGV",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3#AGV",
    "value": "9",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "5#AGV",
    "value": "10",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "7#AGV",
    "value": "11",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "8#AGV",
    "value": "12",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "11#AGV",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "15#AGV",
    "value": "14",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1654067551738_4408` / 铅酸蓄电池编号1

选项枚举:

```json
[
  {
    "label": "2109",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1906",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2010",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "220113",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "210728-1",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "210713",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2009",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "210728-2",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1603",
    "value": "9",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "200714",
    "value": "10",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "200526",
    "value": "11",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "211213",
    "value": "12",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1906-1",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "210713-1",
    "value": "14",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2202",
    "value": "15",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1637116426580_475929` / 加水确认

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": true,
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
