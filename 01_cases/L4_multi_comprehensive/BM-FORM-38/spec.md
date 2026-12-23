# BM-FORM-38 物理说明书

> 本文件由 `render_spec_md.py` 从 `case.json` 固定模板渲染。仅描述表单/字段物理结构，不含业务含义解读。

## 元信息

- Case ID: `BM-FORM-38`
- 梯度: `L4_multi_comprehensive`
- 包编号: `PKG-02`
- 源文件名: `20261215-1404780796.zip`
- 业务域标签: `其他`（粗分类标签，非业务解读）
- 表数量: 9

## 建表顺序 (build_order)

被依赖的主档表排在前面。若存在环，见 `build_order_meta`。

1. `a0c3cde4d6ae431f8eba236aa99ab067` / 绩效考核计划表
2. `a5cf97ba8fc444778524686fd28cb7de` / 绩效考核打分表万隆非
3. `bd534f8e36bc43d196ed3ef372cefc4b` / 考核计划表_非在编
4. `c5917f35cf4c4e34b8702a87524a828d` / 加分项表单
5. `c6a44d6661a747f795f2d90df2dc93b7` / 绩效考核打分表
6. `d8ba74cdaf8e4cb1881a829c74484040` / 主管级以下重点工作
7. `de6edd37f069482495a5f7b1cdfb3aa5` / 主管级以下常规工作
8. `e4c2f46bd8bf43e4be37eee63d079f68` / 部长级以上运营维度
9. `f5866816331e43c5a529e5b8a4bd2838` / 绩效考核计划表万隆非

- 环: `[["c5917f35cf4c4e34b8702a87524a828d", "a5cf97ba8fc444778524686fd28cb7de", "c5917f35cf4c4e34b8702a87524a828d"], ["a0c3cde4d6ae431f8eba236aa99ab067", "c5917f35cf4c4e34b8702a87524a828d", "a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "a0c3cde4d6ae431f8eba236aa99ab067"], ["a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "a5cf97ba8fc444778524686fd28cb7de"], ["c5917f35cf4c4e34b8702a87524a828d", "a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "c5917f35cf4c4e34b8702a87524a828d"], ["d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "d8ba74cdaf8e4cb1881a829c74484040"], ["a0c3cde4d6ae431f8eba236aa99ab067", "c5917f35cf4c4e34b8702a87524a828d", "a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "de6edd37f069482495a5f7b1cdfb3aa5", "a0c3cde4d6ae431f8eba236aa99ab067"], ["a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "de6edd37f069482495a5f7b1cdfb3aa5", "a5cf97ba8fc444778524686fd28cb7de"], ["bd534f8e36bc43d196ed3ef372cefc4b", "de6edd37f069482495a5f7b1cdfb3aa5", "bd534f8e36bc43d196ed3ef372cefc4b"], ["c5917f35cf4c4e34b8702a87524a828d", "a5cf97ba8fc444778524686fd28cb7de", "d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "de6edd37f069482495a5f7b1cdfb3aa5", "c6a44d6661a747f795f2d90df2dc93b7", "c5917f35cf4c4e34b8702a87524a828d"], ["d8ba74cdaf8e4cb1881a829c74484040", "bd534f8e36bc43d196ed3ef372cefc4b", "de6edd37f069482495a5f7b1cdfb3aa5", "c6a44d6661a747f795f2d90df2dc93b7", "d8ba74cdaf8e4cb1881a829c74484040"]]`
- 环处理规则: 检测到环：先输出无环前缀（Kahn），剩余环内节点按 form_id 字典序追加；执行方需允许环内表先建空壳再回填关联。

## 跨表边

| from_form_id | to_form_id | edge_type | via_field_id | via_field_title |
|---|---|---|---|---|
| `bd534f8e36bc43d196ed3ef372cefc4b` | `de6edd37f069482495a5f7b1cdfb3aa5` | `subform` | `key_1715652933136_94191` | 常规工作维度 |
| `bd534f8e36bc43d196ed3ef372cefc4b` | `d8ba74cdaf8e4cb1881a829c74484040` | `subform` | `key_1715652933136_433945` | 重点工作维度 |
| `bd534f8e36bc43d196ed3ef372cefc4b` | `c5917f35cf4c4e34b8702a87524a828d` | `childFormAssociation` | `key_1715652933164_72035` | 加分项 |
| `a0c3cde4d6ae431f8eba236aa99ab067` | `de6edd37f069482495a5f7b1cdfb3aa5` | `subform` | `key_1701394666361_397315` | 常规工作维度 |
| `a0c3cde4d6ae431f8eba236aa99ab067` | `d8ba74cdaf8e4cb1881a829c74484040` | `subform` | `key_1701394666369_17686` | 重点工作维度 |
| `a0c3cde4d6ae431f8eba236aa99ab067` | `e4c2f46bd8bf43e4be37eee63d079f68` | `subform` | `key_1701394666370_202858` | 重点工作 |
| `a0c3cde4d6ae431f8eba236aa99ab067` | `c5917f35cf4c4e34b8702a87524a828d` | `childFormAssociation` | `key_1712828255786_619960` | 加分项 |
| `c5917f35cf4c4e34b8702a87524a828d` | `c6a44d6661a747f795f2d90df2dc93b7` | `foreignSelection` | `key_1712828049879_26928` | 关联绩效考核表 |
| `c5917f35cf4c4e34b8702a87524a828d` | `a5cf97ba8fc444778524686fd28cb7de` | `foreignSelection` | `key_1717135111005_230169` | 关联绩效考核表_万隆 |
| `f5866816331e43c5a529e5b8a4bd2838` | `de6edd37f069482495a5f7b1cdfb3aa5` | `subform` | `key_1717662352150_120430` | 常规工作维度 |
| `f5866816331e43c5a529e5b8a4bd2838` | `d8ba74cdaf8e4cb1881a829c74484040` | `subform` | `key_1717662352150_179483` | 重点工作维度 |
| `f5866816331e43c5a529e5b8a4bd2838` | `c5917f35cf4c4e34b8702a87524a828d` | `childFormAssociation` | `key_1717662352174_458021` | 加分项 |
| `e4c2f46bd8bf43e4be37eee63d079f68` | `a0c3cde4d6ae431f8eba236aa99ab067` | `foreignSelection` | `key_1701394804208_172076` | 关联绩效考核计划表 |
| `e4c2f46bd8bf43e4be37eee63d079f68` | `c6a44d6661a747f795f2d90df2dc93b7` | `foreignSelection` | `key_1713837972243_679512` | 关联绩效考核打分表 |
| `e4c2f46bd8bf43e4be37eee63d079f68` | `bd534f8e36bc43d196ed3ef372cefc4b` | `foreignSelection` | `key_1715653368089_86352` | 关联考核计划表_非在编 |
| `a5cf97ba8fc444778524686fd28cb7de` | `de6edd37f069482495a5f7b1cdfb3aa5` | `subform` | `key_1717662409823_265446` | 常规工作维度 |
| `a5cf97ba8fc444778524686fd28cb7de` | `d8ba74cdaf8e4cb1881a829c74484040` | `subform` | `key_1717662409824_198101` | 重点工作维度 |
| `a5cf97ba8fc444778524686fd28cb7de` | `c5917f35cf4c4e34b8702a87524a828d` | `childFormAssociation` | `key_1717662409860_22527` | 加分项 |
| `c6a44d6661a747f795f2d90df2dc93b7` | `de6edd37f069482495a5f7b1cdfb3aa5` | `subform` | `key_1713837811355_77097` | 常规工作维度 |
| `c6a44d6661a747f795f2d90df2dc93b7` | `d8ba74cdaf8e4cb1881a829c74484040` | `subform` | `key_1713837811355_400789` | 重点工作维度 |
| `c6a44d6661a747f795f2d90df2dc93b7` | `e4c2f46bd8bf43e4be37eee63d079f68` | `subform` | `key_1713837811356_1926` | 重点工作 |
| `c6a44d6661a747f795f2d90df2dc93b7` | `c5917f35cf4c4e34b8702a87524a828d` | `childFormAssociation` | `key_1713837811383_347615` | 加分项 |
| `de6edd37f069482495a5f7b1cdfb3aa5` | `bd534f8e36bc43d196ed3ef372cefc4b` | `foreignSelection` | `key_1715653200660_712687` | 关联考核计划表_非在编 |
| `de6edd37f069482495a5f7b1cdfb3aa5` | `a0c3cde4d6ae431f8eba236aa99ab067` | `foreignSelection` | `key_1701394746047_170675` | 关联绩效考核计划表 |
| `de6edd37f069482495a5f7b1cdfb3aa5` | `c6a44d6661a747f795f2d90df2dc93b7` | `foreignSelection` | `key_1713837932731_485560` | 关联绩效考核打分表 |
| `de6edd37f069482495a5f7b1cdfb3aa5` | `f5866816331e43c5a529e5b8a4bd2838` | `foreignSelection` | `key_1716965171581_251783` | 关联考核计划万隆 |
| `de6edd37f069482495a5f7b1cdfb3aa5` | `a5cf97ba8fc444778524686fd28cb7de` | `foreignSelection` | `key_1716965206036_82662` | 关联考核打分万隆 |
| `d8ba74cdaf8e4cb1881a829c74484040` | `a0c3cde4d6ae431f8eba236aa99ab067` | `foreignSelection` | `key_1701394787072_306777` | 关联绩效考核计划表 |
| `d8ba74cdaf8e4cb1881a829c74484040` | `c6a44d6661a747f795f2d90df2dc93b7` | `foreignSelection` | `key_1713837899061_57436` | 关联绩效考核打分表 |
| `d8ba74cdaf8e4cb1881a829c74484040` | `bd534f8e36bc43d196ed3ef372cefc4b` | `foreignSelection` | `key_1715653168424_211421` | 关联考核打分表_非在编 |
| `d8ba74cdaf8e4cb1881a829c74484040` | `f5866816331e43c5a529e5b8a4bd2838` | `foreignSelection` | `key_1716965267973_501561` | 关联计划表万隆 |
| `d8ba74cdaf8e4cb1881a829c74484040` | `a5cf97ba8fc444778524686fd28cb7de` | `foreignSelection` | `key_1716965288368_343319` | 关联打分表万隆 |

## 表单与字段

### 表单 `a0c3cde4d6ae431f8eba236aa99ab067` / 绩效考核计划表

- form_type: `PRIVATE`
- field_count: 67

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1701394666354_36263` | 考核人员姓名 | 考核人姓名 | `singleUserSelect` | 单选人员 | true |
| 2 | `key_1715586951716_373254` | 考核人所属公司 | 考核人所属公司 | `singleSelect` | 单项选择 | true |
| 3 | `key_1701394666356_633507` | 人员所属部门 | 考核人所属部门 | `singleDepartmentSelect` | 单选部门 | true |
| 4 | `key_1708675662864_91435` | 职务岗位 | 职务/岗位 | `textBox` | 单行文本 | true |
| 5 | `key_1701394666359_364603` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | true |
| 6 | `key_1701394666357_438352` | 填写日期 | 季度考核开始日期 | `date` | 日期 | true |
| 7 | `key_1701394666358_57701` | 考核截止日期 | 季度考核截止日期 | `date` | 日期 | true |
| 8 | `key_1701394666360_288679` | 人员类型 | 绩效考核类型 | `singleSelect` | 单项选择 | true |
| 9 | `key_1701394666353_107200` | 考核表编号 | 考核计划表编号 | `generateCode` | 流水号 | false |
| 10 | `key_1713863668043_442368` | 考核打分类型 | 考核打分类型 | `singleSelect` | 单项选择 | true |
| 11 | `key_1718680706070_252762` | 审批人 | 审批人 | `singleUserSelect` | 单选人员 | true |
| 12 | `key_1701654416961_181196` | 当前状态 | 当前状态 | `singleSelect` | 单项选择 | false |
| 13 | `key_1701394666361_397315` | 常规工作维度 | 常规工作维度 | `subform` | 子表单 | false |
| 14 | `key_1701394666369_17686` | 重点工作维度 | 重点工作维度 | `subform` | 子表单 | false |
| 15 | `key_1701394666370_202858` | 运营维度细分项 | 重点工作 | `subform` | 子表单 | true |
| 16 | `key_1715654874593_124053` | 干部工作能力总分 | 干部工作能力总分 | `number` | 数字 | false |
| 17 | `key_1715654907637_214753` | 员工工作能力总分 | 员工工作能力总分 | `number` | 数字 | false |
| 18 | `key_1712827401877_364981` | 自评总分 | 工作能力自评总分 | `number` | 数字 | false |
| 19 | `key_1712827454962_4932` | 工作能力总分 | 工作能力总分 | `number` | 数字 | false |
| 20 | `key_1712806257265_103487` | 劳动风险 | 劳动风险（3分） | `number` | 数字 | true |
| 21 | `key_1712829582300_29053` | 单行文本6 | ‍ | `textBox` | 单行文本 | false |
| 22 | `key_1712806275392_237336` | 培养能力 | 培养能力（3分） | `number` | 数字 | true |
| 23 | `key_1712829584393_19022` | 单行文本7 | ‍ | `textBox` | 单行文本 | false |
| 24 | `key_1712806277132_39573` | 本季度培训情况 | 本季度培训情况（2分） | `number` | 数字 | true |
| 25 | `key_1712829604532_23383` | 多行文本10 | ‍ | `textarea` | 多行文本 | false |
| 26 | `key_1712806279476_4327` | 职业规划能力 | 职业规划能力（2分） | `number` | 数字 | true |
| 27 | `key_1712829618682_238110` | 多行文本11 | ‍ | `textarea` | 多行文本 | false |
| 28 | `key_1712806454723_231459` | 统筹规划能力 | 统筹规划能力（2分） | `number` | 数字 | true |
| 29 | `key_1712828981312_1050` | 单行文本1 | ‍ | `textBox` | 单行文本 | false |
| 30 | `key_1712806483314_92350` | 沟通协调能力 | 沟通协调能力（2分） | `number` | 数字 | true |
| 31 | `key_1712829081212_76203` | 单行文本2 | ‍ | `textBox` | 单行文本 | false |
| 32 | `key_1712806498548_145122` | 学习能力 | 学习能力（2分） | `number` | 数字 | true |
| 33 | `key_1712829193115_256582` | 多行文本1 | ‍ | `textarea` | 多行文本 | false |
| 34 | `key_1712806539149_313574` | 有团队合作意识能以集体利益为重 | 有团队合作意识，能以集体利益为重（2分） | `number` | 数字 | true |
| 35 | `key_1712829162868_501021` | 单行文本4 | ‍ | `textBox` | 单行文本 | false |
| 36 | `key_1712806562305_77352` | 遵守公司各项规章制度 | 遵守公司各项规章制度（2分） | `number` | 数字 | true |
| 37 | `key_1712829164719_240094` | 单行文本5 | ‍ | `textBox` | 单行文本 | false |
| 38 | `key_1712806881221_203270` | 总结复盘能力 | 总结复盘能力（20分） | `number` | 数字 | true |
| 39 | `key_1712829346501_87764` | 多行文本2 | ‍ | `textarea` | 多行文本 | false |
| 40 | `key_1712807356591_159322` | 本季度出勤情况 | 本季度出勤情况（5分） | `number` | 数字 | false |
| 41 | `key_1712829360194_29708` | 多行文本3 | ‍ | `textarea` | 多行文本 | false |
| 42 | `key_1712807399283_43564` | 季度课程培训 | 季度课程培训（5分） | `number` | 数字 | false |
| 43 | `key_1712829362810_26286` | 多行文本4 | ‍ | `textarea` | 多行文本 | false |
| 44 | `key_1712807421568_769111` | 日报周报时效性 | 日报周报时效性（5分） | `number` | 数字 | false |
| 45 | `key_1712829425340_322897` | 单行文本3 | ‍ | `textBox` | 单行文本 | false |
| 46 | `key_1712807449797_411188` | 工作执行力 | 工作执行力（5分） | `number` | 数字 | false |
| 47 | `key_1712829368260_12590` | 多行文本6 | ‍ | `textarea` | 多行文本 | false |
| 48 | `key_1712807491181_77092` | 办公环境检查 | 办公环境检查（5分） | `number` | 数字 | false |
| 49 | `key_1712829450737_144668` | 多行文本5 | ‍ | `textarea` | 多行文本 | false |
| 50 | `key_1712807509618_223641` | 有团队合作意识能以集体利益为重2 | 有团队合作意识，能以集体利益为重（5分） | `number` | 数字 | false |
| 51 | `key_1712829453394_407277` | 多行文本7 | ‍ | `textarea` | 多行文本 | false |
| 52 | `key_1712807544348_453164` | 良好的组织能力和协调沟通能力 | 良好的组织能力和协调沟通能力（5分） | `number` | 数字 | false |
| 53 | `key_1712829456227_814302` | 多行文本8 | ‍ | `textarea` | 多行文本 | false |
| 54 | `key_1712807571549_173252` | 主动发现问题和解决问题的态度和能力 | 主动发现问题和解决问题的态度和能力（5分） | `number` | 数字 | false |
| 55 | `key_1712829461402_261664` | 多行文本9 | ‍ | `textarea` | 多行文本 | false |
| 56 | `key_1712827823905_47105` | 减分 | 减分分数 | `number` | 数字 | false |
| 57 | `key_1712827848018_19418` | 多项选择1 | 减分项 | `multiSelect` | 多项选择 | false |
| 58 | `key_1712828255786_619960` | 加分项 | 加分项 | `childFormAssociation` | 子表单关联 | false |
| 59 | `key_1712828279499_401395` | 加分分数 | 加分分数 | `number` | 数字 | false |
| 60 | `key_1712827632866_40900` | 总分 | 总分 | `number` | 数字 | false |
| 61 | `key_1717058548961_210529` | 提示 | 提示 | `textarea` | 多行文本 | false |
| 62 | `key_1701394666696_662830` | 备注 | 备注 | `editor` | 富文本 | false |
| 63 | `key_1703487933507_232210` | 是否已发起流程 | 是否已发起流程 | `singleSelect` | 单项选择 | false |
| 64 | `key_1712891581665_47623` | 工作能力总分值 | 工作能力总分值 | `number` | 数字 | false |
| 65 | `key_1701394666351_140079` | 考核中间日期 | 考核中间日期 | `date` | 日期 | false |
| 66 | `key_1701402891777_278644` | 考核年份 | 考核年份 | `date` | 日期 | false |
| 67 | `key_1701394666352_271135` | 考核截止日期下个月 | 考核截止日期下个月 | `date` | 日期 | false |

#### 字段 `key_1715586951716_373254` / 考核人所属公司

选项枚举:

```json
[
  {
    "label": "商管集团",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1701394666359_364603` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1701394666360_288679` / 绩效考核类型

选项枚举:

```json
[
  {
    "label": "干部",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "员工",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713863668043_442368` / 考核打分类型

选项枚举:

```json
[
  {
    "label": "职能部门部长级",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "职能部门副部级",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位正职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位副职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "主管及以下",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1701654416961_181196` / 当前状态

选项枚举:

```json
[
  {
    "label": "直接领导填写",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "审批中-直接上级审核",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已完成",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "本人确认",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "未发起流程",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已终止",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已驳回",
    "value": "7",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1701394666361_397315` / 常规工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["de6edd37f069482495a5f7b1cdfb3aa5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698046827959_398816",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046866608_561386",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039296334_455459",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046926746_46656",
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

#### 字段 `key_1701394666369_17686` / 重点工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["d8ba74cdaf8e4cb1881a829c74484040"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698047474970_622923",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698047482316_320654",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039311035_45896",
    "widgetType": "textarea",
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

#### 字段 `key_1701394666370_202858` / 重点工作

关联:
- relation_type: `subform`
- target_form_ids: `["e4c2f46bd8bf43e4be37eee63d079f68"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698117230536_86902",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698117230536_822608",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039336550_277218",
    "widgetType": "textarea",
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

#### 字段 `key_1715654874593_124053` / 干部工作能力总分

公式原文: `SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666370_202858.key_1698117230536_822608)`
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
        "field": "人员类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1701394666360_288679"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1715654907637_214753` / 员工工作能力总分

公式原文: `SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666361_397315.key_1698046866608_561386)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666369_17686.key_1698047482316_320654)`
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
        "field": "人员类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1701394666360_288679"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1712827401877_364981` / 工作能力自评总分

公式原文: `SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666361_397315.key_1698046926746_46656)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666369_17686.key_1698047533562_23479)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666370_202858.key_1698117230536_136397)`

#### 字段 `key_1712827454962_4932` / 工作能力总分

公式原文: `SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666361_397315.key_1698046987321_94568)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666369_17686.key_1698047572792_728851)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666370_202858.key_1698117230536_578008)`

#### 字段 `key_1712827848018_19418` / 减分项

选项枚举:

```json
[
  {
    "label": "1、产生重大工作失误减1分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2、工作中严重推诿、拖沓、不配合减1分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、通报1次减1分",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1712828255786_619960` / 加分项

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["c5917f35cf4c4e34b8702a87524a828d"]`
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

#### 字段 `key_1712827632866_40900` / 总分

公式原文: `tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712827454962_4932+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806257265_103487+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806275392_237336+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806277132_39573+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806279476_4327+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806454723_231459+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806483314_92350+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806498548_145122+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806539149_313574+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806562305_77352+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712806881221_203270+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807356591_159322+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807399283_43564+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807421568_769111+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807449797_411188+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807491181_77092+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807509618_223641+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807544348_453164+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712807571549_173252+tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712828279499_401395-tablea0c3cde4d6ae431f8eba236aa99ab067.key_1712827823905_47105`

#### 字段 `key_1703487933507_232210` / 是否已发起流程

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
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1712891581665_47623` / 工作能力总分值

公式原文: `SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666361_397315.key_1698046866608_561386)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666369_17686.key_1698047482316_320654)+SUM(tablea0c3cde4d6ae431f8eba236aa99ab067.key_1701394666370_202858.key_1698117230536_822608)`

### 表单 `a5cf97ba8fc444778524686fd28cb7de` / 绩效考核打分表万隆非

- form_type: `PRIVATE`
- field_count: 54

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1717662409812_264354` | 考核表编号 | 考核打分表编号 | `generateCode` | 流水号 | false |
| 2 | `key_1717662409812_335884` | 考核人员姓名 | 考核人姓名 | `singleUserSelect` | 单选人员 | true |
| 3 | `key_1717662409813_13784` | 考核人所属公司 | 考核人所属公司 | `singleSelect` | 单项选择 | false |
| 4 | `key_1717662409814_605503` | 人员所属部门 | 考核人所属部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1717662409814_496070` | 职务岗位 | 职务/岗位 | `textBox` | 单行文本 | false |
| 6 | `key_1717662409815_53109` | 填写日期 | 季度考核开始日期 | `date` | 日期 | true |
| 7 | `key_1717662409815_352817` | 考核截止日期 | 季度考核截止日期 | `date` | 日期 | false |
| 8 | `key_1717662409816_143834` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | false |
| 9 | `key_1717662409817_281207` | 人员类型 | 人员绩效考核类型 | `singleSelect` | 单项选择 | true |
| 10 | `key_1717662409817_529609` | 当前状态 | 当前状态 | `singleSelect` | 单项选择 | false |
| 11 | `key_1718764447025_25195` | 审批人 | 审批人 | `singleUserSelect` | 单选人员 | false |
| 12 | `key_1719212603680_146001` | 直接打分 | 武总直接领导打分 | `singleSelect` | 单项选择 | false |
| 13 | `key_1717662409823_356208` | 考核打分类型 | 考核打分类型 | `singleSelect` | 单项选择 | false |
| 14 | `key_1717662409823_265446` | 常规工作维度 | 常规工作维度 | `subform` | 子表单 | true |
| 15 | `key_1717662409824_198101` | 重点工作维度 | 重点工作维度 | `subform` | 子表单 | true |
| 16 | `key_1717662409825_154450` | 工作能力总分 | 工作能力总分 | `number` | 数字 | false |
| 17 | `key_1717662409846_172889` | 本季度出勤情况 | 本季度出勤情况（4分） | `number` | 数字 | false |
| 18 | `key_1717662409847_175568` | 多行文本3 | ‍ | `textarea` | 多行文本 | false |
| 19 | `key_1717662409847_59673` | 季度课程培训 | 季度课程培训（4分） | `number` | 数字 | false |
| 20 | `key_1717662409848_532047` | 多行文本4 | ‍ | `textarea` | 多行文本 | false |
| 21 | `key_1717662409849_35178` | 日报周报时效性 | 日报周报时效性（4分） | `number` | 数字 | false |
| 22 | `key_1717662409849_567707` | 单行文本3 | ‍ | `textBox` | 单行文本 | false |
| 23 | `key_1717662409850_83508` | 工作执行力 | 工作执行力（8分） | `number` | 数字 | false |
| 24 | `key_1717662409852_61513` | 多行文本6 | ‍ | `textarea` | 多行文本 | false |
| 25 | `key_1717662409853_37827` | 办公环境检查 | 办公环境检查（2分） | `number` | 数字 | false |
| 26 | `key_1717662409854_270461` | 多行文本5 | ‍ | `textarea` | 多行文本 | false |
| 27 | `key_1717662409854_323343` | 有团队合作意识能以集体利益为重2 | 有团队合作意识，能以集体利益为重（6分） | `number` | 数字 | false |
| 28 | `key_1717662409855_125403` | 多行文本7 | ‍ | `textarea` | 多行文本 | false |
| 29 | `key_1717662409855_620212` | 良好的组织能力和协调沟通能力 | 良好的组织能力和协调沟通能力（4分） | `number` | 数字 | false |
| 30 | `key_1717662409856_6782` | 多行文本8 | ‍ | `textarea` | 多行文本 | false |
| 31 | `key_1717662409856_363431` | 主动发现问题和解决问题的态度和能力 | 主动发现问题和解决问题的态度和能力（8分） | `number` | 数字 | false |
| 32 | `key_1717662409858_444703` | 多行文本9 | ‍ | `textarea` | 多行文本 | false |
| 33 | `key_1717662409859_280171` | 减分 | 减分分数 | `number` | 数字 | false |
| 34 | `key_1717662409859_118038` | 多项选择1 | 减分项 | `multiSelect` | 多项选择 | false |
| 35 | `key_1717662409860_22527` | 加分项 | 加分项 | `childFormAssociation` | 子表单关联 | false |
| 36 | `key_1717662409861_519666` | 加分分数 | 加分分数 | `number` | 数字 | false |
| 37 | `key_1719306350409_519344` | 吴总打分 | 万隆商业副总经理打分 | `number` | 数字 | true |
| 38 | `key_1717662409861_89542` | 总分 | 打分总分 | `number` | 数字 | false |
| 39 | `key_1717662409862_129442` | 打分成绩_直接领导 | 打分成绩（直接领导） | `number` | 数字 | false |
| 40 | `key_1717662409863_137704` | 成绩占比_直接领导 | 成绩占比（直接领导） | `number` | 数字 | false |
| 41 | `key_1717662409864_5324` | 最后得分_直接领导 | 最后得分（直接领导） | `number` | 数字 | false |
| 42 | `key_1717662409865_385390` | 打分成绩_分管领导 | 打分成绩（分管领导） | `number` | 数字 | false |
| 43 | `key_1717662409866_666713` | 成绩占比_分管领导 | 成绩占比（分管领导） | `number` | 数字 | false |
| 44 | `key_1717662409866_17015` | 最后得分_分管领导 | 最后得分（分管领导） | `number` | 数字 | false |
| 45 | `key_1717662409869_260541` | 最终得分 | 最终得分 | `number` | 数字 | false |
| 46 | `key_1717662409871_502148` | 提示 | 提示 | `textarea` | 多行文本 | false |
| 47 | `key_1717662409871_582809` | 备注 | 备注 | `editor` | 富文本 | false |
| 48 | `key_1717662409872_2603` | 直属领导总分 | 直属领导总分 | `number` | 数字 | false |
| 49 | `key_1717662409872_28420` | 分管领导总分 | 分管领导总分 | `number` | 数字 | false |
| 50 | `key_1717662409873_744037` | 是否已发起流程 | 是否已发起流程 | `singleSelect` | 单项选择 | false |
| 51 | `key_1717662409874_63573` | 工作能力总分值 | 工作能力总分值 | `number` | 数字 | false |
| 52 | `key_1717662409874_17471` | 考核中间日期 | 考核中间日期 | `date` | 日期 | false |
| 53 | `key_1717662409875_551936` | 考核年份 | 考核年份 | `date` | 日期 | false |
| 54 | `key_1717662409877_226950` | 考核截止日期下个月 | 考核截止日期下个月 | `date` | 日期 | false |

#### 字段 `key_1717662409813_13784` / 考核人所属公司

选项枚举:

```json
[
  {
    "label": "商管集团",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409816_143834` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409817_281207` / 人员绩效考核类型

选项枚举:

```json
[
  {
    "label": "员工",
    "value": "2",
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409817_529609` / 当前状态

选项枚举:

```json
[
  {
    "label": "审批中-计划表填写",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-直接上级审核",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已完成-流程结束",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "未发起流程",
    "value": "4",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "审批中-分管领导审核",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-办公室主任审核",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-本人确认",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已终止",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已驳回",
    "value": "9",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1719212603680_146001` / 武总直接领导打分

选项枚举:

```json
[
  {
    "label": "是",
    "value": "1",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409823_356208` / 考核打分类型

选项枚举:

```json
[
  {
    "label": "主管及以下",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409823_265446` / 常规工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["de6edd37f069482495a5f7b1cdfb3aa5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698046827959_398816",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046866608_561386",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039296334_455459",
    "widgetType": "textarea",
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

#### 字段 `key_1717662409824_198101` / 重点工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["d8ba74cdaf8e4cb1881a829c74484040"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698047474970_622923",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698047482316_320654",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039311035_45896",
    "widgetType": "textarea",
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

#### 字段 `key_1717662409825_154450` / 工作能力总分

公式原文: `SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409823_265446.key_1717119591012_142564)+SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409823_265446.key_1717393943288_76966)+SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409824_198101.key_1717119616626_297065)+SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409824_198101.key_1717386312670_436795)`

#### 字段 `key_1717662409859_118038` / 减分项

选项枚举:

```json
[
  {
    "label": "1、产生重大工作失误减1分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2、工作中严重推诿、拖沓、不配合减1分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、通报1次减1分",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409860_22527` / 加分项

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["c5917f35cf4c4e34b8702a87524a828d"]`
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

#### 字段 `key_1717662409861_89542` / 打分总分

公式原文: `tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409825_154450+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409846_172889+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409847_59673+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409849_35178+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409850_83508+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409853_37827+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409854_323343+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409855_620212+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409856_363431-tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409859_280171+tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409861_519666`

#### 字段 `key_1717662409862_129442` / 打分成绩（直接领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409863_137704` / 成绩占比（直接领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409864_5324` / 最后得分（直接领导）

公式原文: `PRODUCT(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409861_89542,tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409863_137704)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409865_385390` / 打分成绩（分管领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409866_666713` / 成绩占比（分管领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409866_17015` / 最后得分（分管领导）

公式原文: `PRODUCT(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409861_89542,tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409866_666713)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1717662409823_356208"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662409869_260541` / 最终得分

公式原文: `tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409864_5324+tablea5cf97ba8fc444778524686fd28cb7de.key_1719306350409_519344`

#### 字段 `key_1717662409873_744037` / 是否已发起流程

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
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1717662409874_63573` / 工作能力总分值

公式原文: `SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409823_265446.key_1698046866608_561386)+SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409824_198101.key_1698047482316_320654)+SUM(tablea5cf97ba8fc444778524686fd28cb7de.key_1717662409825_634226.key_1698117230536_822608)`

### 表单 `bd534f8e36bc43d196ed3ef372cefc4b` / 考核计划表_非在编

- form_type: `PRIVATE`
- field_count: 63

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1715652933124_366216` | 考核表编号 | 考核计划表编号 | `generateCode` | 流水号 | false |
| 2 | `key_1715652933124_142909` | 考核人员姓名 | 考核人姓名 | `singleUserSelect` | 单选人员 | true |
| 3 | `key_1715652933125_23737` | 人员所属部门 | 考核人所属部门 | `singleDepartmentSelect` | 单选部门 | true |
| 4 | `key_1715652933125_324871` | 考核人所属公司 | 考核人所属公司 | `singleSelect` | 单项选择 | true |
| 5 | `key_1715652933125_649715` | 职务岗位 | 职务/岗位 | `textBox` | 单行文本 | true |
| 6 | `key_1715652933126_214448` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | true |
| 7 | `key_1715652933126_79410` | 填写日期 | 季度考核开始日期 | `date` | 日期 | true |
| 8 | `key_1715652933126_222038` | 考核截止日期 | 季度考核截止日期 | `date` | 日期 | true |
| 9 | `key_1715652933127_23873` | 人员类型 | 绩效考核类型 | `singleSelect` | 单项选择 | true |
| 10 | `key_1715652933127_109915` | 当前状态 | 当前状态 | `singleSelect` | 单项选择 | false |
| 11 | `key_1715652933136_358614` | 考核打分类型 | 考核打分类型 | `singleSelect` | 单项选择 | true |
| 12 | `key_1715652933136_94191` | 常规工作维度 | 常规工作维度 | `subform` | 子表单 | true |
| 13 | `key_1715652933136_433945` | 重点工作维度 | 重点工作维度 | `subform` | 子表单 | true |
| 14 | `key_1715655529068_194312` | 员工工作能力总分 | 员工工作能力总分 | `number` | 数字 | false |
| 15 | `key_1715652933137_369200` | 自评总分 | 工作能力自评总分 | `number` | 数字 | false |
| 16 | `key_1715652933137_363814` | 工作能力总分 | 工作能力总分 | `number` | 数字 | false |
| 17 | `key_1715652933138_188224` | 劳动风险 | 劳动风险（3分） | `number` | 数字 | false |
| 18 | `key_1715652933138_6977` | 单行文本6 | ‍ | `textBox` | 单行文本 | false |
| 19 | `key_1715652933146_193482` | 培养能力 | 培养能力（3分） | `number` | 数字 | false |
| 20 | `key_1715652933146_941025` | 单行文本7 | ‍ | `textBox` | 单行文本 | false |
| 21 | `key_1715652933147_123258` | 本季度培训情况 | 本季度培训情况（2分） | `number` | 数字 | false |
| 22 | `key_1715652933147_402370` | 多行文本10 | ‍ | `textarea` | 多行文本 | false |
| 23 | `key_1715652933147_197091` | 职业规划能力 | 职业规划能力（2分） | `number` | 数字 | false |
| 24 | `key_1715652933148_299204` | 多行文本11 | ‍ | `textarea` | 多行文本 | false |
| 25 | `key_1715652933148_677061` | 统筹规划能力 | 统筹规划能力（2分） | `number` | 数字 | false |
| 26 | `key_1715652933148_269724` | 单行文本1 | ‍ | `textBox` | 单行文本 | false |
| 27 | `key_1715652933149_297550` | 沟通协调能力 | 沟通协调能力（2分） | `number` | 数字 | false |
| 28 | `key_1715652933149_451707` | 单行文本2 | ‍ | `textBox` | 单行文本 | false |
| 29 | `key_1715652933149_67358` | 学习能力 | 学习能力（2分） | `number` | 数字 | false |
| 30 | `key_1715652933151_75193` | 多行文本1 | ‍ | `textarea` | 多行文本 | false |
| 31 | `key_1715652933151_31635` | 有团队合作意识能以集体利益为重 | 有团队合作意识，能以集体利益为重（2分） | `number` | 数字 | false |
| 32 | `key_1715652933152_250805` | 单行文本4 | ‍ | `textBox` | 单行文本 | false |
| 33 | `key_1715652933152_275986` | 遵守公司各项规章制度 | 遵守公司各项规章制度（2分） | `number` | 数字 | false |
| 34 | `key_1715652933152_82936` | 单行文本5 | ‍ | `textBox` | 单行文本 | false |
| 35 | `key_1715652933153_820785` | 总结复盘能力 | 总结复盘能力（20分） | `number` | 数字 | false |
| 36 | `key_1715652933153_14610` | 多行文本2 | ‍ | `textarea` | 多行文本 | false |
| 37 | `key_1715652933153_447549` | 本季度出勤情况 | 本季度出勤情况（5分） | `number` | 数字 | false |
| 38 | `key_1715652933154_162892` | 多行文本3 | ‍ | `textarea` | 多行文本 | false |
| 39 | `key_1715652933154_26674` | 季度课程培训 | 季度课程培训（5分） | `number` | 数字 | false |
| 40 | `key_1715652933155_656153` | 多行文本4 | ‍ | `textarea` | 多行文本 | false |
| 41 | `key_1715652933158_409565` | 日报周报时效性 | 日报周报时效性（5分） | `number` | 数字 | false |
| 42 | `key_1715652933158_15679` | 单行文本3 | ‍ | `textBox` | 单行文本 | false |
| 43 | `key_1715652933159_64715` | 工作执行力 | 工作执行力（5分） | `number` | 数字 | false |
| 44 | `key_1715652933159_993325` | 多行文本6 | ‍ | `textarea` | 多行文本 | false |
| 45 | `key_1715652933159_30005` | 办公环境检查 | 办公环境检查（5分） | `number` | 数字 | false |
| 46 | `key_1715652933160_556305` | 多行文本5 | ‍ | `textarea` | 多行文本 | false |
| 47 | `key_1715652933160_178826` | 有团队合作意识能以集体利益为重2 | 有团队合作意识，能以集体利益为重（5分） | `number` | 数字 | false |
| 48 | `key_1715652933160_416992` | 多行文本7 | ‍ | `textarea` | 多行文本 | false |
| 49 | `key_1715652933161_198562` | 良好的组织能力和协调沟通能力 | 良好的组织能力和协调沟通能力（5分） | `number` | 数字 | false |
| 50 | `key_1715652933161_276380` | 多行文本8 | ‍ | `textarea` | 多行文本 | false |
| 51 | `key_1715652933161_523212` | 主动发现问题和解决问题的态度和能力 | 主动发现问题和解决问题的态度和能力（5分） | `number` | 数字 | false |
| 52 | `key_1715652933163_140074` | 多行文本9 | ‍ | `textarea` | 多行文本 | false |
| 53 | `key_1715652933164_510265` | 减分 | 减分分数 | `number` | 数字 | false |
| 54 | `key_1715652933164_111406` | 多项选择1 | 减分项 | `multiSelect` | 多项选择 | false |
| 55 | `key_1715652933164_72035` | 加分项 | 加分项 | `childFormAssociation` | 子表单关联 | false |
| 56 | `key_1715652933164_461417` | 加分分数 | 加分分数 | `number` | 数字 | false |
| 57 | `key_1715652933165_23860` | 总分 | 总分 | `number` | 数字 | false |
| 58 | `key_1715652933165_165269` | 备注 | 备注 | `editor` | 富文本 | false |
| 59 | `key_1715652933165_451090` | 是否已发起流程 | 是否已发起流程 | `singleSelect` | 单项选择 | false |
| 60 | `key_1715652933166_47926` | 工作能力总分值 | 工作能力总分值 | `number` | 数字 | false |
| 61 | `key_1715652933166_614522` | 考核中间日期 | 考核中间日期 | `date` | 日期 | false |
| 62 | `key_1715652933166_15031` | 考核年份 | 考核年份 | `date` | 日期 | false |
| 63 | `key_1715652933168_994683` | 考核截止日期下个月 | 考核截止日期下个月 | `date` | 日期 | false |

#### 字段 `key_1715652933125_324871` / 考核人所属公司

选项枚举:

```json
[
  {
    "label": "商管集团",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933126_214448` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933127_23873` / 绩效考核类型

选项枚举:

```json
[
  {
    "label": "员工",
    "value": "2",
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933127_109915` / 当前状态

选项枚举:

```json
[
  {
    "label": "直接领导填写",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "审批中-直接上级审核",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已完成",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "本人确认",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933136_358614` / 考核打分类型

选项枚举:

```json
[
  {
    "label": "职能部门部长级",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "职能部门副部级",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位正职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位副职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "主管及以下",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933136_94191` / 常规工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["de6edd37f069482495a5f7b1cdfb3aa5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698046827959_398816",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046866608_561386",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039296334_455459",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046926746_46656",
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

#### 字段 `key_1715652933136_433945` / 重点工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["d8ba74cdaf8e4cb1881a829c74484040"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698047474970_622923",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698047482316_320654",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039311035_45896",
    "widgetType": "textarea",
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

#### 字段 `key_1715655529068_194312` / 员工工作能力总分

公式原文: `SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_94191.key_1698046866608_561386)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_94191.key_1698046866608_561386)`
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
        "field": "人员类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1715652933127_23873"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1715652933137_369200` / 工作能力自评总分

公式原文: `SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_94191.key_1698046926746_46656)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_433945.key_1698047533562_23479)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933137_283259.key_1698117230536_136397)`

#### 字段 `key_1715652933137_363814` / 工作能力总分

公式原文: `SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_94191.key_1698046987321_94568)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_433945.key_1698047572792_728851)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933137_283259.key_1698117230536_578008)`

#### 字段 `key_1715652933164_111406` / 减分项

选项枚举:

```json
[
  {
    "label": "1、产生重大工作失误减1分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2、工作中严重推诿、拖沓、不配合减1分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、通报1次减1分",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933164_72035` / 加分项

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["c5917f35cf4c4e34b8702a87524a828d"]`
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

#### 字段 `key_1715652933165_23860` / 总分

公式原文: `tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933137_363814+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933138_188224+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933146_193482+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933147_123258+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933147_197091+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933148_677061+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933149_297550+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933149_67358+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933151_31635+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933152_275986+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933153_820785+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933153_447549+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933154_26674+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933158_409565+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933159_64715+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933159_30005+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933160_178826+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933161_198562+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933161_523212+tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933164_461417-tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933164_510265`

#### 字段 `key_1715652933165_451090` / 是否已发起流程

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
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1715652933166_47926` / 工作能力总分值

公式原文: `SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_94191.key_1698046866608_561386)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933136_433945.key_1698047482316_320654)+SUM(tablebd534f8e36bc43d196ed3ef372cefc4b.key_1715652933137_283259.key_1698117230536_822608)`

### 表单 `c5917f35cf4c4e34b8702a87524a828d` / 加分项表单

- form_type: `PRIVATE`
- field_count: 9

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1712827962071_133045` | 绩效加分编码 | 绩效加分编码 | `generateCode` | 流水号 | false |
| 2 | `key_1712828034695_191764` | 申请日期 | 申请日期 | `date` | 日期 | false |
| 3 | `key_1712827996100_73768` | 加分人员 | 加分人员 | `singleUserSelect` | 单选人员 | false |
| 4 | `key_1712828000682_755106` | 部门 | 部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1712828100754_243122` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | false |
| 6 | `key_1712828049879_26928` | 关联绩效考核表 | 关联绩效考核表 | `foreignSelection` | 外键选择 | false |
| 7 | `key_1717135111005_230169` | 关联绩效考核表_万隆 | 关联绩效考核表_万隆 | `foreignSelection` | 外键选择 | false |
| 8 | `key_1712828140147_33588` | 加分说明 | 加分说明 | `textBox` | 单行文本 | false |
| 9 | `key_1712828151297_200757` | 加分分数 | 加分分数 | `number` | 数字 | false |

#### 字段 `key_1712828100754_243122` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1712828049879_26928` / 关联绩效考核表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c6a44d6661a747f795f2d90df2dc93b7"]`
- association_type: `formInSameApplication`
- related_field: `key_1713837811340_161971`
- display_fields:

```json
[
  {
    "id": "key_1713837811341_652746"
  },
  {
    "id": "key_1713837811342_44229"
  },
  {
    "id": "key_1713837811342_592412"
  },
  {
    "id": "key_1713837811343_205314"
  }
]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1717135111005_230169` / 关联绩效考核表_万隆

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a5cf97ba8fc444778524686fd28cb7de"]`
- association_type: `formInSameApplication`
- related_field: `key_1717662409812_264354`
- display_fields:

```json
[
  {
    "id": "key_1717662409812_335884"
  },
  {
    "id": "key_1717662409814_496070"
  },
  {
    "id": "key_1717662409815_53109"
  },
  {
    "id": "key_1717662409816_143834"
  }
]
```
- write_mappings:

```json
[]
```

### 表单 `c6a44d6661a747f795f2d90df2dc93b7` / 绩效考核打分表

- form_type: `PRIVATE`
- field_count: 127

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1713837811340_161971` | 考核表编号 | 考核打分表编号 | `generateCode` | 流水号 | false |
| 2 | `key_1713837811341_652746` | 考核人员姓名 | 考核人姓名 | `singleUserSelect` | 单选人员 | true |
| 3 | `key_1715595217638_59872` | 考核人所属公司 | 考核人所属公司 | `singleSelect` | 单项选择 | false |
| 4 | `key_1713837811341_113334` | 人员所属部门 | 考核人所属部门 | `singleDepartmentSelect` | 单选部门 | false |
| 5 | `key_1713837811342_44229` | 职务岗位 | 职务/岗位 | `textBox` | 单行文本 | false |
| 6 | `key_1713837811342_592412` | 填写日期 | 季度考核开始日期 | `date` | 日期 | true |
| 7 | `key_1713837811343_309463` | 考核截止日期 | 季度考核截止日期 | `date` | 日期 | false |
| 8 | `key_1713837811343_205314` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | false |
| 9 | `key_1713837811344_186513` | 人员类型 | 人员绩效考核类型 | `singleSelect` | 单项选择 | true |
| 10 | `key_1713837811354_576423` | 当前状态 | 当前状态 | `singleSelect` | 单项选择 | false |
| 11 | `key_1718682039409_462552` | 审批人 | 审批人 | `singleUserSelect` | 单选人员 | false |
| 12 | `key_1713863553081_16067` | 考核打分类型 | 考核打分类型 | `singleSelect` | 单项选择 | false |
| 13 | `key_1713837811355_77097` | 常规工作维度 | 常规工作维度 | `subform` | 子表单 | true |
| 14 | `key_1713837811355_400789` | 重点工作维度 | 重点工作维度 | `subform` | 子表单 | true |
| 15 | `key_1713837811356_1926` | 运营维度细分项 | 重点工作 | `subform` | 子表单 | true |
| 16 | `key_1713837811357_34125` | 工作能力总分 | 工作能力总分 | `number` | 数字 | false |
| 17 | `key_1713837811357_542393` | 劳动风险 | 劳动风险（3分） | `number` | 数字 | false |
| 18 | `key_1713837811358_779842` | 单行文本6 | ‍ | `textBox` | 单行文本 | false |
| 19 | `key_1713837811358_16714` | 培养能力 | 培养能力（3分） | `number` | 数字 | false |
| 20 | `key_1713837811359_377396` | 单行文本7 | ‍ | `textBox` | 单行文本 | false |
| 21 | `key_1713837811359_319` | 本季度培训情况 | 本季度培训情况（2分） | `number` | 数字 | false |
| 22 | `key_1713837811360_125199` | 多行文本10 | ‍ | `textarea` | 多行文本 | false |
| 23 | `key_1713837811365_24484` | 职业规划能力 | 职业规划能力（2分） | `number` | 数字 | false |
| 24 | `key_1713837811366_22477` | 多行文本11 | ‍ | `textarea` | 多行文本 | false |
| 25 | `key_1713837811366_240636` | 统筹规划能力 | 统筹规划能力（2分） | `number` | 数字 | false |
| 26 | `key_1713837811367_426546` | 单行文本1 | ‍ | `textBox` | 单行文本 | false |
| 27 | `key_1713837811367_32213` | 沟通协调能力 | 沟通协调能力（2分） | `number` | 数字 | false |
| 28 | `key_1713837811367_307426` | 单行文本2 | ‍ | `textBox` | 单行文本 | false |
| 29 | `key_1713837811368_40860` | 学习能力 | 学习能力（2分） | `number` | 数字 | false |
| 30 | `key_1713837811368_6125` | 多行文本1 | ‍ | `textarea` | 多行文本 | false |
| 31 | `key_1713837811369_48279` | 有团队合作意识能以集体利益为重 | 有团队合作意识，能以集体利益为重（2分） | `number` | 数字 | false |
| 32 | `key_1713837811370_79256` | 单行文本4 | ‍ | `textBox` | 单行文本 | false |
| 33 | `key_1713837811370_2807` | 遵守公司各项规章制度 | 遵守公司各项规章制度（2分） | `number` | 数字 | false |
| 34 | `key_1713837811371_12647` | 单行文本5 | ‍ | `textBox` | 单行文本 | false |
| 35 | `key_1713837811373_89552` | 总结复盘能力 | 总结复盘能力（20分） | `number` | 数字 | false |
| 36 | `key_1713837811373_399396` | 多行文本2 | ‍ | `textarea` | 多行文本 | false |
| 37 | `key_1713837811374_110400` | 本季度出勤情况 | 本季度出勤情况（5分） | `number` | 数字 | false |
| 38 | `key_1713837811375_633081` | 多行文本3 | ‍ | `textarea` | 多行文本 | false |
| 39 | `key_1713837811375_193783` | 季度课程培训 | 季度课程培训（5分） | `number` | 数字 | false |
| 40 | `key_1713837811376_293170` | 多行文本4 | ‍ | `textarea` | 多行文本 | false |
| 41 | `key_1713837811376_188994` | 日报周报时效性 | 日报周报时效性（5分） | `number` | 数字 | false |
| 42 | `key_1713837811377_251233` | 单行文本3 | ‍ | `textBox` | 单行文本 | false |
| 43 | `key_1713837811377_340180` | 工作执行力 | 工作执行力（5分） | `number` | 数字 | false |
| 44 | `key_1713837811377_31511` | 多行文本6 | ‍ | `textarea` | 多行文本 | false |
| 45 | `key_1713837811378_667101` | 办公环境检查 | 办公环境检查（5分） | `number` | 数字 | false |
| 46 | `key_1713837811378_415097` | 多行文本5 | ‍ | `textarea` | 多行文本 | false |
| 47 | `key_1713837811380_61477` | 有团队合作意识能以集体利益为重2 | 有团队合作意识，能以集体利益为重（5分） | `number` | 数字 | false |
| 48 | `key_1713837811380_200063` | 多行文本7 | ‍ | `textarea` | 多行文本 | false |
| 49 | `key_1713837811381_298906` | 良好的组织能力和协调沟通能力 | 良好的组织能力和协调沟通能力（5分） | `number` | 数字 | false |
| 50 | `key_1713837811381_956085` | 多行文本8 | ‍ | `textarea` | 多行文本 | false |
| 51 | `key_1713837811382_130186` | 主动发现问题和解决问题的态度和能力 | 主动发现问题和解决问题的态度和能力（5分） | `number` | 数字 | false |
| 52 | `key_1713837811382_430932` | 多行文本9 | ‍ | `textarea` | 多行文本 | false |
| 53 | `key_1713837811383_304365` | 减分 | 减分分数 | `number` | 数字 | false |
| 54 | `key_1713837811383_118772` | 多项选择1 | 减分项 | `multiSelect` | 多项选择 | false |
| 55 | `key_1713837811383_347615` | 加分项 | 加分项 | `childFormAssociation` | 子表单关联 | false |
| 56 | `key_1713837811384_90904` | 加分分数 | 加分分数 | `number` | 数字 | false |
| 57 | `key_1713837811385_347943` | 总分 | 打分总分 | `number` | 数字 | false |
| 58 | `key_1729480026991_107471` | 打分成绩主管 | 打分成绩（主管） | `number` | 数字 | false |
| 59 | `key_1729480027744_9611` | 成绩占比主管 | 成绩占比（主管） | `number` | 数字 | false |
| 60 | `key_1729480028546_18161` | 最后得分主管 | 最后得分（主管） | `number` | 数字 | false |
| 61 | `key_1717560972541_121506` | 打分成绩_直接领导 | 打分成绩（直接领导） | `number` | 数字 | false |
| 62 | `key_1717561410138_834645` | 成绩占比_直接领导 | 成绩占比（直接领导） | `number` | 数字 | false |
| 63 | `key_1717561419054_234638` | 最后得分_直接领导 | 最后得分（直接领导） | `number` | 数字 | false |
| 64 | `key_1717561428458_556493` | 打分成绩_分管领导 | 打分成绩（分管领导） | `number` | 数字 | false |
| 65 | `key_1717561428637_16306` | 成绩占比_分管领导 | 成绩占比（分管领导） | `number` | 数字 | false |
| 66 | `key_1717561428801_61947` | 最后得分_分管领导 | 最后得分（分管领导） | `number` | 数字 | false |
| 67 | `key_1717561430872_58155` | 打分成绩_办公室主任 | 打分成绩（办公室主任） | `number` | 数字 | false |
| 68 | `key_1717561431032_239422` | 成绩占比_办公室主任 | 成绩占比（办公室主任） | `number` | 数字 | false |
| 69 | `key_1717561431194_402752` | 最后得分_办公室主任 | 最后得分（办公室主任） | `number` | 数字 | false |
| 70 | `key_1717566069117_563148` | 最终得分 | 最终得分 | `number` | 数字 | false |
| 71 | `key_1717645519837_108818` | 提示 | 提示 | `textarea` | 多行文本 | false |
| 72 | `key_1713837811385_622596` | 备注 | 备注 | `editor` | 富文本 | false |
| 73 | `key_1717405134890_163940` | 直属领导总分 | 直属领导总分 | `number` | 数字 | false |
| 74 | `key_1717405157100_368926` | 分管领导总分 | 分管领导总分 | `number` | 数字 | false |
| 75 | `key_1713837811387_130876` | 是否已发起流程 | 是否已发起流程 | `singleSelect` | 单项选择 | false |
| 76 | `key_1713837811387_351041` | 工作能力总分值 | 工作能力总分值 | `number` | 数字 | false |
| 77 | `key_1713837811388_101259` | 考核中间日期 | 考核中间日期 | `date` | 日期 | false |
| 78 | `key_1713837811389_393239` | 考核年份 | 考核年份 | `date` | 日期 | false |
| 79 | `key_1713837811389_313197` | 考核截止日期下个月 | 考核截止日期下个月 | `date` | 日期 | false |
| 80 | `key_1729480922996_500956` | 劳动风险主管 | 劳动风险主管 | `number` | 数字 | false |
| 81 | `key_1729480951679_78212` | 劳动风险直管 | 劳动风险直管 | `number` | 数字 | false |
| 82 | `key_1729480965994_379921` | 劳动风险分管 | 劳动风险分管 | `number` | 数字 | false |
| 83 | `key_1729481202884_331332` | 劳动风险办公室 | 劳动风险办公室 | `number` | 数字 | false |
| 84 | `key_1729481147081_16647` | 培养能力主管 | 培养能力主管 | `number` | 数字 | false |
| 85 | `key_1729481147426_160979` | 培养能力直管 | 培养能力直管 | `number` | 数字 | false |
| 86 | `key_1729481147773_64610` | 培养能力分管 | 培养能力分管 | `number` | 数字 | false |
| 87 | `key_1729481130879_113475` | 培养能力办公室 | 培养能力办公室 | `number` | 数字 | false |
| 88 | `key_1729481215783_90254` | 本季度培训情况主管 | 本季度培训情况主管 | `number` | 数字 | false |
| 89 | `key_1729481216146_19351` | 本季度培训情况直管 | 本季度培训情况直管 | `number` | 数字 | false |
| 90 | `key_1729481216517_559656` | 本季度培训情况分管 | 本季度培训情况分管 | `number` | 数字 | false |
| 91 | `key_1729481218886_269983` | 本季度培训情况办公室 | 本季度培训情况办公室 | `number` | 数字 | false |
| 92 | `key_1729481260350_554558` | 职业规划能力主管 | 职业规划能力主管 | `number` | 数字 | false |
| 93 | `key_1729481260716_37625` | 职业规划能力直管 | 职业规划能力直管 | `number` | 数字 | false |
| 94 | `key_1729481261080_586170` | 职业规划能力分管 | 职业规划能力分管 | `number` | 数字 | false |
| 95 | `key_1729481258376_44469` | 职业规划能力办公室 | 职业规划能力办公室 | `number` | 数字 | false |
| 96 | `key_1729481312052_255707` | 统筹规划能力主管 | 统筹规划能力主管 | `number` | 数字 | false |
| 97 | `key_1729481312463_104538` | 统筹规划能力直管 | 统筹规划能力直管 | `number` | 数字 | false |
| 98 | `key_1729481312872_183977` | 统筹规划能力分管 | 统筹规划能力分管 | `number` | 数字 | false |
| 99 | `key_1729481327340_241497` | 统筹规划能力办公室 | 统筹规划能力办公室 | `number` | 数字 | false |
| 100 | `key_1729481471240_155397` | 沟通协调能力主管 | 沟通协调能力主管 | `number` | 数字 | false |
| 101 | `key_1729481471659_554889` | 沟通协调能力直管 | 沟通协调能力直管 | `number` | 数字 | false |
| 102 | `key_1729481472126_884422` | 沟通协调能力分管 | 沟通协调能力分管 | `number` | 数字 | false |
| 103 | `key_1729481687647_70227` | 沟通协调能力办公室 | 沟通协调能力办公室 | `number` | 数字 | false |
| 104 | `key_1729481544657_270674` | 学习能力主管 | 学习能力主管 | `number` | 数字 | false |
| 105 | `key_1729481545081_17381` | 学习能力直管 | 学习能力直管 | `number` | 数字 | false |
| 106 | `key_1729481545524_33329` | 学习能力分管 | 学习能力分管 | `number` | 数字 | false |
| 107 | `key_1729481496600_379286` | 学习能力办公室 | 学习能力办公室 | `number` | 数字 | false |
| 108 | `key_1729481708689_87910` | 团队合作意识主管 | 团队合作意识主管 | `number` | 数字 | false |
| 109 | `key_1729481709131_214409` | 团队合作意识直管 | 团队合作意识直管 | `number` | 数字 | false |
| 110 | `key_1729481709564_565263` | 团队合作意识分管 | 团队合作意识分管 | `number` | 数字 | false |
| 111 | `key_1729481706736_455411` | 团队合作意识办公室 | 团队合作意识办公室 | `number` | 数字 | false |
| 112 | `key_1729481763097_118327` | 遵守公司各项规章制度主管 | 遵守公司各项规章制度主管 | `number` | 数字 | false |
| 113 | `key_1729481763543_235887` | 遵守公司各项规章制度直管 | 遵守公司各项规章制度直管 | `number` | 数字 | false |
| 114 | `key_1729481764013_31980` | 遵守公司各项规章制度分管 | 遵守公司各项规章制度分管 | `number` | 数字 | false |
| 115 | `key_1729481846084_104359` | 总结复盘能力主管 | 总结复盘能力主管 | `number` | 数字 | false |
| 116 | `key_1729481846578_209632` | 总结复盘能力直管 | 总结复盘能力直管 | `number` | 数字 | false |
| 117 | `key_1729481847206_349897` | 总结复盘能力分管 | 总结复盘能力分管 | `number` | 数字 | false |
| 118 | `key_1729481879684_12761` | 总结复盘能力办公室 | 总结复盘能力办公室 | `number` | 数字 | false |
| 119 | `key_1729481803595_249577` | 遵守公司各项规章制度办公室 | 遵守公司各项规章制度办公室 | `number` | 数字 | false |
| 120 | `key_1729482021195_234267` | 办公环境检查主管 | 办公环境检查主管 | `number` | 数字 | false |
| 121 | `key_1729482022685_699302` | 办公环境检查直管 | 办公环境检查直管 | `number` | 数字 | false |
| 122 | `key_1729482045421_66089` | 有团队合作意识主管 | 有团队合作意识主管 | `number` | 数字 | false |
| 123 | `key_1729482045930_378256` | 有团队合作意识直管 | 有团队合作意识直管 | `number` | 数字 | false |
| 124 | `key_1729482085351_877541` | 良好的组织能力主管 | 良好的组织能力主管 | `number` | 数字 | false |
| 125 | `key_1729482085811_75957` | 良好的组织能力直管 | 良好的组织能力直管 | `number` | 数字 | false |
| 126 | `key_1729482082103_33387` | 主动发现问题主管 | 主动发现问题主管 | `number` | 数字 | false |
| 127 | `key_1729482082563_711161` | 主动发现问题直管 | 主动发现问题直管 | `number` | 数字 | false |

#### 字段 `key_1715595217638_59872` / 考核人所属公司

选项枚举:

```json
[
  {
    "label": "商管集团",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811343_205314` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811344_186513` / 人员绩效考核类型

选项枚举:

```json
[
  {
    "label": "干部",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "员工",
    "value": "2",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811354_576423` / 当前状态

选项枚举:

```json
[
  {
    "label": "审批中-计划表填写",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-直接上级审核",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已完成-流程结束",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "未发起流程",
    "value": "4",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "审批中-分管领导审核",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-办公室主任审核",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "审批中-本人确认",
    "value": "7",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已终止",
    "value": "8",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已驳回",
    "value": "9",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713863553081_16067` / 考核打分类型

选项枚举:

```json
[
  {
    "label": "管理层",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "职能部门部长级",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "职能部门副部级",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位正职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位副职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "主管及以下",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811355_77097` / 常规工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["de6edd37f069482495a5f7b1cdfb3aa5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698046827959_398816",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046866608_561386",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039296334_455459",
    "widgetType": "textarea",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046926746_46656",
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

#### 字段 `key_1713837811355_400789` / 重点工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["d8ba74cdaf8e4cb1881a829c74484040"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698047474970_622923",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698047482316_320654",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039311035_45896",
    "widgetType": "textarea",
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

#### 字段 `key_1713837811356_1926` / 重点工作

关联:
- relation_type: `subform`
- target_form_ids: `["e4c2f46bd8bf43e4be37eee63d079f68"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698117230536_86902",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698117230536_822608",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039336550_277218",
    "widgetType": "textarea",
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

#### 字段 `key_1713837811357_34125` / 工作能力总分

公式原文: `IFS(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="职能部门部长级",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393945879_72072)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386318312_14540)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_552798)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_324041),tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="职能部门副部级",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717119591012_142564)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717119616626_297065)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_324041)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393945879_72072)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386318312_14540)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_552798),tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="业务单位正职",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393943288_76966)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386312670_436795)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1717562317615_114847)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393945879_72072)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386318312_14540)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_552798),tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="主管及以下",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717119591012_142564)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717119616626_297065)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_324041),tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="业务单位副职",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717119591012_142564)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717119616626_297065)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_324041)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1717562317615_114847)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393943288_76966)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386312670_436795)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_552798)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1717386318312_14540)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1717393945879_72072),tablec6a44d6661a747f795f2d90df2dc93b7.key_1713863553081_16067=="管理层",SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_552798))`

#### 字段 `key_1713837811383_118772` / 减分项

选项枚举:

```json
[
  {
    "label": "1、产生重大工作失误减1分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2、工作中严重推诿、拖沓、不配合减1分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、通报1次减1分",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811383_347615` / 加分项

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["c5917f35cf4c4e34b8702a87524a828d"]`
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

#### 字段 `key_1713837811385_347943` / 打分总分

公式原文: `tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811357_34125+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811357_542393+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811358_16714+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811359_319+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811365_24484+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811366_240636+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811367_32213+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811368_40860+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811369_48279+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811370_2807+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811373_89552+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811374_110400+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811375_193783+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811376_188994+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811377_340180+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811378_667101+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811380_61477+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811381_298906+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811382_130186-tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811383_304365+tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811384_90904`

#### 字段 `key_1729480026991_107471` / 打分成绩（主管）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      },
      {
        "field": "考核人员姓名",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "contain",
        "type": "singleUserSelect",
        "value": "850a70a2d02aa3fe6ebd35b96b8aac44,18436d37a6791ad31a2f0d671f60a64d,3f77f5bd8604fa7d98cd3fc70e70953c,f2a00291ea496f85808ae9ec3dbced94,46ea6eee2f31066b3ae1982766df9667,7b2d5929d00306dcd6a5b46819aee248,fd2dba2aa813feeb9c66792c832f3e08,8510bc4d757dc5effef5ef01e34ae430,9274b36782404407d8998489e8778753",
        "valueFilterType": "",
        "fieldId": "key_1713837811341_652746"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1729480027744_9611` / 成绩占比（主管）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      },
      {
        "field": "考核人员姓名",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "contain",
        "type": "singleUserSelect",
        "value": "850a70a2d02aa3fe6ebd35b96b8aac44,18436d37a6791ad31a2f0d671f60a64d,3f77f5bd8604fa7d98cd3fc70e70953c,f2a00291ea496f85808ae9ec3dbced94,46ea6eee2f31066b3ae1982766df9667,7b2d5929d00306dcd6a5b46819aee248,fd2dba2aa813feeb9c66792c832f3e08,8510bc4d757dc5effef5ef01e34ae430,9274b36782404407d8998489e8778753",
        "valueFilterType": "",
        "fieldId": "key_1713837811341_652746"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1729480028546_18161` / 最后得分（主管）

公式原文: `PRODUCT(tablec6a44d6661a747f795f2d90df2dc93b7.key_1729480026991_107471,tablec6a44d6661a747f795f2d90df2dc93b7.key_1729480027744_9611)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      },
      {
        "field": "考核人员姓名",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "contain",
        "type": "singleUserSelect",
        "value": "850a70a2d02aa3fe6ebd35b96b8aac44,18436d37a6791ad31a2f0d671f60a64d,3f77f5bd8604fa7d98cd3fc70e70953c,f2a00291ea496f85808ae9ec3dbced94,46ea6eee2f31066b3ae1982766df9667,7b2d5929d00306dcd6a5b46819aee248,fd2dba2aa813feeb9c66792c832f3e08,8510bc4d757dc5effef5ef01e34ae430,9274b36782404407d8998489e8778753",
        "valueFilterType": "",
        "fieldId": "key_1713837811341_652746"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717560972541_121506` / 打分成绩（直接领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561410138_834645` / 成绩占比（直接领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561419054_234638` / 最后得分（直接领导）

公式原文: `PRODUCT(tablec6a44d6661a747f795f2d90df2dc93b7.key_1717560972541_121506,tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561410138_834645)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "5",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561428458_556493` / 打分成绩（分管领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561428637_16306` / 成绩占比（分管领导）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561428801_61947` / 最后得分（分管领导）

公式原文: `PRODUCT(tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561428458_556493,tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561428637_16306)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561430872_58155` / 打分成绩（办公室主任）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561431032_239422` / 成绩占比（办公室主任）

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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717561431194_402752` / 最后得分（办公室主任）

公式原文: `PRODUCT(tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561430872_58155,tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561431032_239422)`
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
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "1",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "3",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ],
    [
      {
        "field": "考核打分类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "4",
        "valueFilterType": "",
        "fieldId": "key_1713863553081_16067"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717566069117_563148` / 最终得分

公式原文: `tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561419054_234638+tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561428801_61947+tablec6a44d6661a747f795f2d90df2dc93b7.key_1717561431194_402752+tablec6a44d6661a747f795f2d90df2dc93b7.key_1729480028546_18161`

#### 字段 `key_1713837811387_130876` / 是否已发起流程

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
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1713837811387_351041` / 工作能力总分值

公式原文: `SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_77097.key_1698046866608_561386)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811355_400789.key_1698047482316_320654)+SUM(tablec6a44d6661a747f795f2d90df2dc93b7.key_1713837811356_1926.key_1698117230536_822608)`

### 表单 `d8ba74cdaf8e4cb1881a829c74484040` / 主管级以下重点工作

- form_type: `PRIVATE`
- field_count: 12

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1717119616626_297065` | 得分 | 此项得分 | `number` | 数字 | false |
| 2 | `key_1717386312670_436795` | 得分_分管领导 | 此项得分 | `number` | 数字 | false |
| 3 | `key_1717386318312_14540` | 得分_办公室主任 | 此项得分 | `number` | 数字 | false |
| 4 | `key_1729494092987_102285` | 此项得分_主管 | 此项得分 | `number` | 数字 | false |
| 5 | `key_1698047474970_622923` | 细分项 | 考核内容 | `textBox` | 单行文本 | false |
| 6 | `key_1698047482316_320654` | 分数 | 考核分值 | `number` | 数字 | false |
| 7 | `key_1717039311035_45896` | 考核标准 | 考核标准 | `textarea` | 多行文本 | false |
| 8 | `key_1701394787072_306777` | 关联绩效考核计划表 | 关联绩效考核计划表 | `foreignSelection` | 外键选择 | false |
| 9 | `key_1713837899061_57436` | 关联绩效考核打分表 | 关联绩效考核打分表 | `foreignSelection` | 外键选择 | false |
| 10 | `key_1715653168424_211421` | 关联考核打分表_非在编 | 关联考核打分表_非在编 | `foreignSelection` | 外键选择 | false |
| 11 | `key_1716965267973_501561` | 关联计划表万隆 | 关联计划表万隆 | `foreignSelection` | 外键选择 | false |
| 12 | `key_1716965288368_343319` | 关联打分表万隆 | 关联打分表万隆 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1701394787072_306777` / 关联绩效考核计划表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0c3cde4d6ae431f8eba236aa99ab067"]`
- association_type: `formInSameApplication`
- related_field: `key_1701394666353_107200`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1713837899061_57436` / 关联绩效考核打分表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c6a44d6661a747f795f2d90df2dc93b7"]`
- association_type: `formInSameApplication`
- related_field: `key_1713837811340_161971`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1715653168424_211421` / 关联考核打分表_非在编

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["bd534f8e36bc43d196ed3ef372cefc4b"]`
- association_type: `formInSameApplication`
- related_field: `key_1715652933124_142909`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1716965267973_501561` / 关联计划表万隆

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["f5866816331e43c5a529e5b8a4bd2838"]`
- association_type: `formInSameApplication`
- related_field: `key_1717662352144_5005`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1716965288368_343319` / 关联打分表万隆

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a5cf97ba8fc444778524686fd28cb7de"]`
- association_type: `formInSameApplication`
- related_field: `key_1717662409812_264354`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `de6edd37f069482495a5f7b1cdfb3aa5` / 主管级以下常规工作

- form_type: `PRIVATE`
- field_count: 13

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1717119591012_142564` | 得分 | 此项得分 | `number` | 数字 | false |
| 2 | `key_1717393943288_76966` | 得分_分管领导 | 此项得分 | `number` | 数字 | false |
| 3 | `key_1717393945879_72072` | 得分_办公室主任 | 此项得分 | `number` | 数字 | false |
| 4 | `key_1729494113441_41762` | 此项得分_主管 | 此项得分 | `number` | 数字 | false |
| 5 | `key_1698046827959_398816` | 细分项 | 考核内容 | `textBox` | 单行文本 | false |
| 6 | `key_1698046866608_561386` | 分数 | 考核分值 | `number` | 数字 | false |
| 7 | `key_1717039296334_455459` | 考核标准 | 考核标准 | `textarea` | 多行文本 | false |
| 8 | `key_1698046926746_46656` | 自评分 | 自评分 | `number` | 数字 | false |
| 9 | `key_1715653200660_712687` | 关联考核计划表_非在编 | 关联考核计划表_非在编 | `foreignSelection` | 外键选择 | false |
| 10 | `key_1701394746047_170675` | 关联绩效考核计划表 | 关联绩效考核计划表 | `foreignSelection` | 外键选择 | false |
| 11 | `key_1713837932731_485560` | 关联绩效考核打分表 | 关联绩效考核打分表 | `foreignSelection` | 外键选择 | false |
| 12 | `key_1716965171581_251783` | 关联考核计划万隆 | 关联考核计划万隆 | `foreignSelection` | 外键选择 | false |
| 13 | `key_1716965206036_82662` | 关联考核打分 | 关联考核打分万隆 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1715653200660_712687` / 关联考核计划表_非在编

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["bd534f8e36bc43d196ed3ef372cefc4b"]`
- association_type: `formInSameApplication`
- related_field: `key_1715652933124_142909`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1701394746047_170675` / 关联绩效考核计划表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0c3cde4d6ae431f8eba236aa99ab067"]`
- association_type: `formInSameApplication`
- related_field: `key_1701394666353_107200`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1713837932731_485560` / 关联绩效考核打分表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c6a44d6661a747f795f2d90df2dc93b7"]`
- association_type: `formInSameApplication`
- related_field: `key_1713837811340_161971`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1716965171581_251783` / 关联考核计划万隆

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["f5866816331e43c5a529e5b8a4bd2838"]`
- association_type: `formInSameApplication`
- related_field: `key_1717662352144_5005`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1716965206036_82662` / 关联考核打分万隆

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a5cf97ba8fc444778524686fd28cb7de"]`
- association_type: `formInSameApplication`
- related_field: `key_1717662409812_264354`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `e4c2f46bd8bf43e4be37eee63d079f68` / 部长级以上运营维度

- form_type: `PRIVATE`
- field_count: 14

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1698117230536_86902` | 细分项 | 考核内容 | `textBox` | 单行文本 | false |
| 2 | `key_1698117230536_822608` | 分数 | 考核分值 | `number` | 数字 | false |
| 3 | `key_1717039336550_277218` | 考核标准 | 考核标准 | `textarea` | 多行文本 | false |
| 4 | `key_1698117230536_269326` | 实际达成结果 | 实际达成结果 | `textBox` | 单行文本 | false |
| 5 | `key_1698117230536_81118` | 原因分析改进 | 原因分析改进 | `textBox` | 单行文本 | false |
| 6 | `key_1698117251578_177029` | 备注 | 备注 | `textarea` | 多行文本 | false |
| 7 | `key_1698117230536_324041` | 直接上级评分 | 直接上级评分 | `number` | 数字 | false |
| 8 | `key_1717562317615_114847` | 分管领导评分 | 分管领导评分 | `number` | 数字 | false |
| 9 | `key_1698117230536_552798` | 公司层面评分 | 绩效考核办公室主任评分 | `number` | 数字 | false |
| 10 | `key_1698117230536_578008` | 最终得分 | 最终得分 | `number` | 数字 | false |
| 11 | `key_1698117230536_136397` | 自评分 | 自评分 | `number` | 数字 | false |
| 12 | `key_1701394804208_172076` | 关联绩效考核计划表 | 关联绩效考核计划表 | `foreignSelection` | 外键选择 | false |
| 13 | `key_1713837972243_679512` | 关联绩效考核打分表 | 关联绩效考核打分表 | `foreignSelection` | 外键选择 | false |
| 14 | `key_1715653368089_86352` | 关联考核计划表_非在编 | 关联考核计划表_非在编 | `foreignSelection` | 外键选择 | false |

#### 字段 `key_1698117230536_578008` / 最终得分

公式原文: `tablee4c2f46bd8bf43e4be37eee63d079f68.key_1698117230536_136397*0.2+(tablee4c2f46bd8bf43e4be37eee63d079f68.key_1698117230536_324041+tablee4c2f46bd8bf43e4be37eee63d079f68.key_1698117230536_552798)*0.4`

#### 字段 `key_1701394804208_172076` / 关联绩效考核计划表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["a0c3cde4d6ae431f8eba236aa99ab067"]`
- association_type: `formInSameApplication`
- related_field: `key_1701394666353_107200`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1713837972243_679512` / 关联绩效考核打分表

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["c6a44d6661a747f795f2d90df2dc93b7"]`
- association_type: `formInSameApplication`
- related_field: `key_1713837811340_161971`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

#### 字段 `key_1715653368089_86352` / 关联考核计划表_非在编

关联:
- relation_type: `foreignSelection`
- target_form_ids: `["bd534f8e36bc43d196ed3ef372cefc4b"]`
- association_type: `formInSameApplication`
- related_field: `key_1715652933124_142909`
- display_fields:

```json
[]
```
- write_mappings:

```json
[]
```

### 表单 `f5866816331e43c5a529e5b8a4bd2838` / 绩效考核计划表万隆非

- form_type: `PRIVATE`
- field_count: 44

| # | field_id | field_name | title | type | type_label | required |
|---:|---|---|---|---|---|---|
| 1 | `key_1717662352144_5005` | 考核人员姓名 | 考核人姓名 | `singleUserSelect` | 单选人员 | true |
| 2 | `key_1717662352145_4398` | 考核人所属公司 | 考核人所属公司 | `singleSelect` | 单项选择 | true |
| 3 | `key_1717662352145_28814` | 人员所属部门 | 考核人所属部门 | `singleDepartmentSelect` | 单选部门 | true |
| 4 | `key_1717662352145_582779` | 职务岗位 | 职务/岗位 | `textBox` | 单行文本 | true |
| 5 | `key_1717662352146_206997` | 考核季度 | 考核季度 | `singleSelect` | 单项选择 | true |
| 6 | `key_1717662352147_694586` | 填写日期 | 季度考核开始日期 | `date` | 日期 | true |
| 7 | `key_1717662352148_128575` | 考核截止日期 | 季度考核截止日期 | `date` | 日期 | true |
| 8 | `key_1717662352148_106585` | 人员类型 | 绩效考核类型 | `singleSelect` | 单项选择 | true |
| 9 | `key_1717662352148_160031` | 考核表编号 | 考核计划表编号 | `generateCode` | 流水号 | false |
| 10 | `key_1717662352149_63995` | 考核打分类型 | 考核打分类型 | `singleSelect` | 单项选择 | true |
| 11 | `key_1718763608538_216634` | 审批人 | 审批人 | `singleUserSelect` | 单选人员 | true |
| 12 | `key_1717662352149_692404` | 当前状态 | 当前状态 | `singleSelect` | 单项选择 | false |
| 13 | `key_1717662352150_120430` | 常规工作维度 | 常规工作维度 | `subform` | 子表单 | false |
| 14 | `key_1717662352150_179483` | 重点工作维度 | 重点工作维度 | `subform` | 子表单 | false |
| 15 | `key_1717662352152_259935` | 员工工作能力总分 | 员工工作能力总分 | `number` | 数字 | false |
| 16 | `key_1717662352153_160505` | 工作能力总分 | 工作能力总分 | `number` | 数字 | false |
| 17 | `key_1717662352164_270442` | 本季度出勤情况 | 本季度出勤情况（4分） | `number` | 数字 | false |
| 18 | `key_1717662352164_72799` | 多行文本3 | ‍ | `textarea` | 多行文本 | false |
| 19 | `key_1717662352165_245509` | 季度课程培训 | 季度课程培训（4分） | `number` | 数字 | false |
| 20 | `key_1717662352165_799066` | 多行文本4 | ‍ | `textarea` | 多行文本 | false |
| 21 | `key_1717662352166_382739` | 日报周报时效性 | 日报周报时效性（4分） | `number` | 数字 | false |
| 22 | `key_1717662352166_236558` | 单行文本3 | ‍ | `textBox` | 单行文本 | false |
| 23 | `key_1717662352167_81968` | 工作执行力 | 工作执行力（8分） | `number` | 数字 | false |
| 24 | `key_1717662352168_171945` | 多行文本6 | ‍ | `textarea` | 多行文本 | false |
| 25 | `key_1717662352169_52990` | 办公环境检查 | 办公环境检查（2分） | `number` | 数字 | true |
| 26 | `key_1717662352169_429264` | 多行文本5 | ‍ | `textarea` | 多行文本 | false |
| 27 | `key_1717662352169_31402` | 有团队合作意识能以集体利益为重2 | 有团队合作意识，能以集体利益为重（6分） | `number` | 数字 | true |
| 28 | `key_1717662352170_89199` | 多行文本7 | ‍ | `textarea` | 多行文本 | false |
| 29 | `key_1717662352170_475029` | 良好的组织能力和协调沟通能力 | 良好的组织能力和协调沟通能力（4分） | `number` | 数字 | true |
| 30 | `key_1717662352170_712245` | 多行文本8 | ‍ | `textarea` | 多行文本 | false |
| 31 | `key_1717662352170_95108` | 主动发现问题和解决问题的态度和能力 | 主动发现问题和解决问题的态度和能力（8分） | `number` | 数字 | true |
| 32 | `key_1717662352171_6098` | 多行文本9 | ‍ | `textarea` | 多行文本 | false |
| 33 | `key_1717662352171_707352` | 减分 | 减分分数 | `number` | 数字 | false |
| 34 | `key_1717662352173_248901` | 多项选择1 | 减分项 | `multiSelect` | 多项选择 | false |
| 35 | `key_1717662352174_458021` | 加分项 | 加分项 | `childFormAssociation` | 子表单关联 | false |
| 36 | `key_1717662352174_48265` | 加分分数 | 加分分数 | `number` | 数字 | false |
| 37 | `key_1717662352174_233450` | 总分 | 总分 | `number` | 数字 | false |
| 38 | `key_1717662352175_291100` | 提示 | 提示 | `textarea` | 多行文本 | false |
| 39 | `key_1717662352175_90701` | 备注 | 备注 | `editor` | 富文本 | false |
| 40 | `key_1717662352176_66638` | 是否已发起流程 | 是否已发起流程 | `singleSelect` | 单项选择 | false |
| 41 | `key_1717662352176_360092` | 工作能力总分值 | 工作能力总分值 | `number` | 数字 | false |
| 42 | `key_1717662352176_354172` | 考核中间日期 | 考核中间日期 | `date` | 日期 | false |
| 43 | `key_1717662352177_187759` | 考核年份 | 考核年份 | `date` | 日期 | false |
| 44 | `key_1717662352178_9873` | 考核截止日期下个月 | 考核截止日期下个月 | `date` | 日期 | false |

#### 字段 `key_1717662352145_4398` / 考核人所属公司

选项枚举:

```json
[
  {
    "label": "商管集团",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "百盛经纪",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "万隆商业",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "兴泰物业",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "乐泰业务",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352146_206997` / 考核季度

选项枚举:

```json
[
  {
    "label": "第一季度",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第二季度",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第三季度",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "第四季度",
    "value": "4",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352148_106585` / 绩效考核类型

选项枚举:

```json
[
  {
    "label": "员工",
    "value": "2",
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352149_63995` / 考核打分类型

选项枚举:

```json
[
  {
    "label": "职能部门部长级",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "职能部门副部级",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位正职",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "业务单位副职",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "主管及以下",
    "value": "5",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352149_692404` / 当前状态

选项枚举:

```json
[
  {
    "label": "直接领导填写",
    "value": "1",
    "isDefault": true,
    "redacted": false
  },
  {
    "label": "审批中-直接上级审核",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已完成",
    "value": "3",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "本人确认",
    "value": "4",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "未发起流程",
    "value": "5",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已终止",
    "value": "6",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "已驳回",
    "value": "7",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352150_120430` / 常规工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["de6edd37f069482495a5f7b1cdfb3aa5"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698046827959_398816",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698046866608_561386",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039296334_455459",
    "widgetType": "textarea",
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

#### 字段 `key_1717662352150_179483` / 重点工作维度

关联:
- relation_type: `subform`
- target_form_ids: `["d8ba74cdaf8e4cb1881a829c74484040"]`
- association_type: `None`
- related_field: `None`
- display_fields:

```json
[
  {
    "id": "key_1698047474970_622923",
    "widgetType": "textBox",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1698047482316_320654",
    "widgetType": "number",
    "permissionType": "MODIFY",
    "title": null,
    "fieldName": null
  },
  {
    "id": "key_1717039311035_45896",
    "widgetType": "textarea",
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

#### 字段 `key_1717662352152_259935` / 员工工作能力总分

公式原文: `SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_120430.key_1698046866608_561386)+SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_179483.key_1698047482316_320654)`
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
        "field": "人员类型",
        "roleLineId": "",
        "valueType": "CONST",
        "alias": "",
        "logic": "eq",
        "type": "singleSelect",
        "value": "2",
        "valueFilterType": "",
        "fieldId": "key_1717662352148_106585"
      }
    ]
  ],
  "conditionType": "fieldUsage",
  "usageTips": ""
}
```

#### 字段 `key_1717662352153_160505` / 工作能力总分

公式原文: `SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_120430.key_1698046987321_94568)+SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_179483.key_1698047572792_728851)+SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_5225.key_1698117230536_578008)`

#### 字段 `key_1717662352173_248901` / 减分项

选项枚举:

```json
[
  {
    "label": "1、产生重大工作失误减1分",
    "value": "1",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "2、工作中严重推诿、拖沓、不配合减1分",
    "value": "2",
    "isDefault": false,
    "redacted": false
  },
  {
    "label": "3、通报1次减1分",
    "value": "3",
    "isDefault": false,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352174_458021` / 加分项

关联:
- relation_type: `childFormAssociation`
- target_form_ids: `["c5917f35cf4c4e34b8702a87524a828d"]`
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

#### 字段 `key_1717662352174_233450` / 总分

公式原文: `tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352153_160505+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352153_149459+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352154_372371+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352155_100616+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352156_49103+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352159_28273+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352159_166435+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352160_56263+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352161_42661+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352162_195405+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352163_696045+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352164_270442+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352165_245509+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352166_382739+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352167_81968+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352169_52990+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352169_31402+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352170_475029+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352170_95108+tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352174_48265-tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352171_707352`

#### 字段 `key_1717662352176_66638` / 是否已发起流程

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
    "isDefault": true,
    "redacted": false
  }
]
```

#### 字段 `key_1717662352176_360092` / 工作能力总分值

公式原文: `SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_120430.key_1698046866608_561386)+SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_179483.key_1698047482316_320654)+SUM(tablef5866816331e43c5a529e5b8a4bd2838.key_1717662352150_5225.key_1698117230536_822608)`

## golden_assertion 摘要

- form_count: 9
- edge_count: 32
