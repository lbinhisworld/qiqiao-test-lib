# BM-FORM-24 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-24`
- 梯度: `L2_single_advanced`
- 包编号: `PKG-24`
- 源文件名: `202612152074686727.zip`
- 业务域标签: `设备巡检类`（粗分类标签，非业务解读）
- 表数量: 1

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `ae4a69a8e75e4703a58c8237cbeb6104` / 环化专业组化学巡检

## 跨表边

（无）

## 表单与字段

### 表单 `ae4a69a8e75e4703a58c8237cbeb6104` / 环化专业组化学巡检

- form_type: `PRIVATE`
- field_count: 13

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1669430514075_10032` | 巡检单名称 | 巡检路线名称 | `singleSelect` | 单项选择 | true |
| 2 | `key_1669430514075_89661` | 单项选择1 | 巡检区域 | `singleSelect` | 单项选择 | true |
| 3 | `key_1669430514075_891212` | 巡检人 | 巡检人 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1669446577570_321172` | 巡检日期时间 | 巡检日期时间 | `datetime` | 日期时间 | true |
| 5 | `key_1669430514075_96561` | 变更设备状态 | 变更设备状态 | `singleSelect` | 单项选择 | true |
| 6 | `key_1669430514075_41170` | 现场拍照上传 | 现场拍照上传 | `imageUpload` | 图片上传 | true |
| 7 | `key_1669430514075_583187` | 设备名称选择 | 设备名称选择 | `multiSelect` | 多项选择 | false |
| 8 | `key_1669430514075_802980` | 检查方法 | 检查方法 | `textBox` | 单行文本 | false |
| 9 | `key_1671018048654_122974` | 文明生产异样发现情况 | 文明生产异样发现情况 | `textarea` | 多行文本 | false |
| 10 | `key_1669430514076_404723` | 巡检结果 | 巡检结果 | `singleSelect` | 单项选择 | false |
| 11 | `key_1669430514076_391234` | 异常信息 | 异常信息 | `textarea` | 多行文本 | false |
| 12 | `key_1669430514076_349191` | 异常图片 | 异常图片 | `fileupload` | 附件 | false |
| 13 | `key_1669430514077_66585` | 异常视频 | 异常视频 | `video` | 视频 | false |

#### 字段 `key_1669430514075_10032` / 巡检路线名称

选项枚举:

```json
[
  {
    "label": "环化主管化学巡检路线",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "化学点检炉内巡检路线",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "化学点检原水处理巡检路线",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "化学点检外围巡检路线",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1669430514075_89661` / 巡检区域

选项枚举:

```json
[
  {
    "label": "一期机组排水槽区域",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期机组排水槽区域",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一号机凝结水精处理区域",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二号机凝结水精处理区域",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三号机凝结水精处理区域",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "四号机凝结水精处理区域",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期凝结水精处理再生区域",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期凝结水精处理再生区域",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "炉外制水系统",
    "value": "9",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "炉外制水酸碱系统",
    "value": "10",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "综合泵房系统",
    "value": "11",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "混合反应沉淀池区域",
    "value": "12",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "污泥浓缩池区域",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱水机区域",
    "value": "15",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "废水池区域",
    "value": "16",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱硫废水、排泥水加药区域",
    "value": "17",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "综合压滤机房区域",
    "value": "18",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、4号机循环水石灰处理系统",
    "value": "19",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "氨区",
    "value": "20",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水处理系统",
    "value": "21",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期渣水处理区域",
    "value": "22",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素制备区域",
    "value": "23",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "制氢站区域",
    "value": "24",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1669430514075_96561` / 变更设备状态

选项枚举:

```json
[
  {
    "label": "正常运行",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "停机检修",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "备用",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1669430514075_583187` / 设备名称选择

选项枚举:

```json
[
  {
    "label": "一期精处理酸、碱低位罐",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期精处理酸、碱输送泵",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期机组排水槽",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期机组排水槽排水泵",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期机组排水槽罗茨风机",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期机组排水槽B罗茨风机",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1号机精处理混床",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1号机精处理前置过滤器",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1号机精处理再循环泵",
    "value": "9",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2号机精处理混床",
    "value": "10",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2号机精处理前置过滤器",
    "value": "11",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2号机精处理再循环泵",
    "value": "12",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期树脂分离塔",
    "value": "13",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期阴塔",
    "value": "14",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期阳塔",
    "value": "15",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期精处理酸、碱计量泵",
    "value": "16",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期精处理再生酸、碱计量箱",
    "value": "17",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "一期精处理罗茨风机",
    "value": "18",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1号机加氧装置",
    "value": "19",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2号机加氧装置",
    "value": "20",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "1号机高温取样架",
    "value": "21",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2号机高温取样架",
    "value": "22",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号机加氧装置",
    "value": "23",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号机精处理混床",
    "value": "24",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号机精处理前置过滤器",
    "value": "25",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号机精处理再循环泵",
    "value": "26",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "4号机加氧装置",
    "value": "27",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "4号机精处理混床",
    "value": "28",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "4号机精处理前置过滤器",
    "value": "29",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "4号机精处理再循环泵",
    "value": "30",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期精处理罗茨风机",
    "value": "31",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号机高温取样架",
    "value": "32",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "4号机高温取样架",
    "value": "33",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期精处理酸、碱计量泵",
    "value": "34",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期精处理卸酸、碱泵",
    "value": "35",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期精处理酸、碱高位罐",
    "value": "36",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期机组排水槽",
    "value": "37",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期机组排水槽回水泵、排水泵",
    "value": "38",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "制氢机",
    "value": "39",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "A贮氢罐",
    "value": "40",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "B贮氢罐",
    "value": "41",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "C贮氢罐",
    "value": "42",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "D贮氢罐",
    "value": "43",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "超滤膜组件",
    "value": "44",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "反渗透膜组件",
    "value": "45",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "反渗透高压泵",
    "value": "46",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "离子除盐系统阳床",
    "value": "47",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "离子除盐中间水箱",
    "value": "48",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "离子除盐阴床",
    "value": "49",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "离子除盐混床",
    "value": "50",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "阴树脂储存罐",
    "value": "51",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "阳树脂储存罐",
    "value": "52",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "除盐水箱",
    "value": "53",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "制水酸、碱贮存罐",
    "value": "54",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "除盐车间再生废水池",
    "value": "55",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "反渗透浓水回收水池",
    "value": "56",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "综合泵房水泵",
    "value": "57",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "混合反应沉定池",
    "value": "58",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "污泥沉定池",
    "value": "59",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "污泥提升泵",
    "value": "60",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "B污泥浓缩池",
    "value": "61",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "净水站污泥缓冲池",
    "value": "62",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "净水站污泥给料泵",
    "value": "63",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "净水站混凝剂、次氯酸钠低位储罐",
    "value": "64",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "净水站混凝剂、次氯酸钠计量箱",
    "value": "65",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "净水站混凝剂、次氯酸钠计量泵",
    "value": "66",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱水机",
    "value": "67",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "PAM溶药箱",
    "value": "68",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱水剂计量泵",
    "value": "69",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "低位酸、碱贮罐",
    "value": "70",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "次氯酸钠输送泵",
    "value": "71",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "低位次氯酸钠贮罐",
    "value": "72",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "酸、碱计量箱",
    "value": "73",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "废水酸、碱计量泵",
    "value": "74",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "工业废水罗茨风机",
    "value": "77",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "废水池废水泵",
    "value": "81",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "工业废水A污泥浓缩池",
    "value": "82",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "污泥浓缩池排泥泵",
    "value": "83",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "工业废水最终中和池",
    "value": "84",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "稳定剂高位罐",
    "value": "85",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "稳定剂低位储罐",
    "value": "86",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "各加药计量泵、提升泵",
    "value": "87",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "滤池反洗水泵、回收水泵",
    "value": "88",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "污泥输送泵",
    "value": "89",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "布袋除尘器",
    "value": "90",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "聚铁、硫酸、次氯酸钠贮罐",
    "value": "91",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "变孔隙滤池",
    "value": "92",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "清水池、回收水池、污泥池",
    "value": "93",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "液氨储罐",
    "value": "94",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "液氨蒸发器、缓冲罐",
    "value": "95",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "热水箱",
    "value": "96",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "废水泵、消防水泵",
    "value": "97",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "液氨输送泵",
    "value": "98",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水絮凝剂提升泵、计量泵",
    "value": "99",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水助凝剂、次氯酸钠计量泵",
    "value": "100",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水絮凝剂、助凝剂计量箱",
    "value": "101",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水提升泵",
    "value": "102",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水池搅拌器",
    "value": "103",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水网格絮凝池",
    "value": "104",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水泥浆泵",
    "value": "105",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "雨水污泥池搅拌器",
    "value": "106",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "浓缩机",
    "value": "107",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "浓缩机泥浆泵",
    "value": "108",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "反冲洗、冷渣水泵",
    "value": "109",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "缓冲水池泥浆泵",
    "value": "110",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "渣水区排污泵",
    "value": "111",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素溶液储存罐",
    "value": "112",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素溶液制备罐",
    "value": "113",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素制氨疏水箱",
    "value": "114",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素制氨废水泵",
    "value": "115",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素制氨疏水泵",
    "value": "116",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "尿素溶液供给泵",
    "value": "117",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期树脂分离塔",
    "value": "118",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期阴塔",
    "value": "119",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "二期阳塔",
    "value": "120",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3号废水池",
    "value": "121",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱硫废水、排泥水澄清器",
    "value": "122",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "三联箱",
    "value": "123",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱硫废水、排泥水加药溶药箱设备",
    "value": "124",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱硫废水、排泥水加药泵",
    "value": "125",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "脱硫废水、排泥水平衡池",
    "value": "126",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "压滤机",
    "value": "127",
    "isDefault": false,
    "redacted": false
  }
]
```
可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ],
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1669430514075_802980` / 检查方法

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ],
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1669430514076_404723` / 巡检结果

选项枚举:

```json
[
  {
    "label": "正常",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "异常",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "未巡检",
    "value": "3",
    "isDefault": true,
    "redacted": false
  }
]
```
可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ],
    [
      {
        "field": "变更设备状态",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1669430514075_96561"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1669430514076_391234` / 异常信息

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "巡检结果",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1669430514076_404723"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1669430514076_349191` / 异常图片

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "巡检结果",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1669430514076_404723"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1669430514077_66585` / 异常视频

可用/可见条件原文:

```json
{
  "advancedConditions": [
    {
      "displayValue": "",
      "value": ""
    }
  ],
  "conditionMode": "base",
  "baseConditions": [
    [
      {
        "field": "巡检结果",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1669430514076_404723"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

## golden_assertion 摘要

- form_count: 1
- edge_count: 0
