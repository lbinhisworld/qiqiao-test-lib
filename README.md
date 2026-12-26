# qiqiao-test-lib

七巧低代码**表单自动搭建标准测试库**（去业务化 / 纯物理说明书）。

用于三方性能公平对比：

1. **军团（知识库 + 肌肉）**
2. **纯 Computer Use**
3. **七巧原生 Creator**

仓库：https://github.com/lbinhisworld/qiqiao-test-lib

## 红线

- **原始 `.zip` 应用包绝不入库**（防客户敏感数据泄漏与仓库膨胀）。源数据仅在本地只读目录解析。
- **零业务逻辑干扰**：Case / `spec.md` 只描述表单与字段的物理结构（控件类型、必填、选项枚举原文、公式原文、可用/可见条件原文、外键/子表单/关联查询的目标与映射），不做业务含义解读。
- **匿名化**：`source.pkg_id` 使用 `PKG-01`… 编号；`zip_file` 使用已脱敏的数字文件名；`domain_tag` 仅为粗分类标签（CRM类 / 设备巡检类 / 项目管理类 / 其他），不是业务解读。`source` 保留原始 `formId` / 表单名称以便对账。 `source.app_name` 为 zip 包内应用元数据（`main.application` 的 `name`）原文，包内无名称时为 `null`。
- 明显个人隐私（手机号、邮箱、身份证等）若出现在枚举/公式/条件原文中，只替换该隐私片段本身为 `<REDACTED_PII>`，不整段替换；字段 ID / 表 ID 中的数字串不算隐私。

## 目录结构

```text
qiqiao-test-lib/
├── README.md
├── SHA256MANIFEST.txt          # 基准题与 golden 哈希锁定
├── 00_schema/                  # Case / 跑分结果契约与梯度定义
├── 01_cases/                   # 只读考题库（共 40 题：L1~L4 各 10 题）
├── 02_tools/                   # 零 Token 确定性脚本
├── 03_runs/                    # 三方跑分账本（空目录）
└── 04_reports/                 # 汇总看板模板
```

## 题库构成（共 40 题）

| Case | 梯度 | 说明 |
|---|---|---|
| BM-FORM-01 / 02、BM-FORM-09 ~ BM-FORM-16 | L1_single_basic | 单表基础（共 10 题） |
| BM-FORM-03 / 04、BM-FORM-17 ~ BM-FORM-24 | L2_single_advanced | 单表进阶（公式/条件/高级控件，共 10 题） |
| BM-FORM-05 / 06、BM-FORM-25 ~ BM-FORM-32 | L3_dual_relation | 双表关联（共 10 题） |
| BM-FORM-07 / 08、BM-FORM-33 ~ BM-FORM-40 | L4_multi_comprehensive | 多表综合（共 10 题） |

每个 Case 目录含：

- `case.json` — 机器可读物理配置 + `golden_assertion`
- `spec.md` — 固定模板渲染的物理说明书（三方同一输入）
- `golden_diff_ref.json` — 导出 zip 静态 Diff 精简标准答案

梯度阈值与抽样规则见 `00_schema/tier_definitions.md`（**本次构建采用的可复现规则**，非用户另行给定数字）。

L1 扩充说明：首期 L1 为 BM-FORM-01 / 02。其后按同一确定性排序继续扩充到 10 个 L1：在已选 BM-FORM-01 / 02 之后，继续优先尚未用于 L1 的不同 `pkg_id`，不同包不足 10 个时再按排序从同一包补足；跳过已被任何已有 Case 使用的同一张表。新增 L1 编号从 BM-FORM-09 连续到 BM-FORM-16，BM-FORM-03 ~ BM-FORM-08 不重排。`case.v1.schema.json` 的 `case_id` 接受 `BM-FORM-NN`（两位数字）。

L2 扩充说明：首期 L2 为 BM-FORM-03 / 04。其后按同一确定性排序与 L2 过滤规则继续扩充到 10 个 L2：在已选 BM-FORM-03 / 04 之后，继续优先尚未用于 L2 的不同 `pkg_id`，不同包不足 10 个时再按排序从同一包补足；跳过已被任何已有 Case 使用的同一张表；并跳过与已选 L2 物理结构相同的候选（字段名、类型、必填、选项、公式原文、可见/可用条件原文按字段顺序一致，按原文比较）。新增 L2 编号从 BM-FORM-17 连续到 BM-FORM-24，已有编号不占用、不重排。注意：公式原文中嵌有本表的 `table<form_id>`，不同包里同一模板的表即使字段结构一致，公式原文也会因表 ID 不同而不算「物理结构相同」。

L3 / L4 扩充说明：首期 L3 为 BM-FORM-05 / 06，L4 为 BM-FORM-07 / 08。其后按同一确定性排序与各梯度过滤规则继续扩充到各 10 个：在该梯度已选的 2 题之后，继续优先尚未用于该梯度的不同 `pkg_id`，不同包不足 10 个时再按排序从同一包补足；跳过已被任何已有 Case 使用的同一张表。新增候选若与同梯度已选 Case 物理结构相同则跳过并记录在 `benchmark_index.json` 的 `selection_log`：比较各表字段名、类型、必填、选项、公式、可见/可用条件、外键过滤、关联类型与目标、显示/写入映射、子表关系及跨表边；公式和条件里嵌入的 `table<form_id>`、字段 key 等源 ID 先归一化；`build_order` 中并列分支的先后不影响判定（同一组表仅顺序不同仍视为同一结构）。表名相同不是必要条件。新增 L3 编号为 BM-FORM-25 ~ BM-FORM-32，新增 L4 编号为 BM-FORM-33 ~ BM-FORM-40，已有编号不重排。

## 工具

```bash
# 从本地 33 个 zip 只读重建 01_cases（不会把 zip 拷进仓库）
python3 02_tools/build_form_benchmark.py \
  --archive /path/to/app-archive-33-readonly \
  --out 01_cases \
  --repo-root .

# 渲染全部 spec.md
python3 02_tools/render_spec_md.py --all --cases-dir 01_cases

# 裁判自洽检查（无三方导出包时）：golden 对自身应满分
python3 02_tools/evaluate_zip_diff.py --self-check --cases-dir 01_cases

# 有导出包时对账
python3 02_tools/evaluate_zip_diff.py \
  --golden 01_cases/L1_single_basic/BM-FORM-01/golden_diff_ref.json \
  --export /path/to/exported.zip
```

`qiqiao-archive-warehouse/` 位于本仓库同级目录，存放本地冷备份原包（`00_raw_zips/`）、单文件 SQLite 索引库（`01_catalog.sqlite`）及临时工坊包（`02_composed_workshops/`），严禁提交进本 Git 仓库。

## 跑分指标（回填契约）

`00_schema/run_result.v1.schema.json` 要求回填：

- `duration_seconds`（耗时）
- `structure_accuracy`（结构准确率；脚本默认分项见 `evaluate_zip_diff.py`）
- `hitl`（人工介入次数）。计次窗口是单次 Case 从输入 `spec.md` 开始，到最终导出 `.zip` 结束。计入的是人类为帮系统脱困、纠偏、补信息或代操作而介入的有效打断次数，每发生 1 次记 `+1`。
  - 计入的 4 类：`clarification`（澄清/拍板：熔断呈报《卡点咨询函》或开工前澄清，由人类回答或拍板解锁下一步）；`correction`（纠偏/叫停：系统打转或偏离要求，由人类叫停或纠正方向）；`takeover`（人工接管/代操作：UI 控件或弹窗处卡死，由人类接管鼠标或键盘完成点击、拖拽或填值）；`recovery_prompt`（补齐环境/重试指令：登录态过期或意外报错停手后，由人类续期或手动下令继续）。
  - 不计入：开局把同一份 `spec.md` 贴给三方启动测试的那 1 次标准发令（`T0`）；终局验收时人类导出 `.zip` 交给 `evaluate_zip_diff.py` 算分；系统后台静默自愈且未打扰人类。静默自愈若引发返工，只计入 PCI 的 `prediction_errors_count`。
  - 回填结构：`total_interventions`、`breakdown.clarification` / `correction` / `takeover` / `recovery_prompt`、`human_wait_seconds`。空与 0 严格区分：`null` 表示未采集，`0` 表示已观察且没有发生。四个分项任一为 `null` 时，`total_interventions` 保持 `null`；四项都已采集时，总数等于四项之和。
- `pci`（Prompt Context Inflation）。口径与七巧军团司令所用《军团智能体设计规范》v0.1.11 §4.2 一致：
  `PCI = 100 × llm_wakeup_count + 0.2 × capsule_total_chars + 15 × visual_screenshots_taken + 150 × prediction_errors_count`
  四因子分别是推理唤醒次数、上下文胶囊字符数、实际看图张数、预期误差/返工次数。缺一项不算完整 PCI，未采集项保持空，禁止填 0。单位字段平均 PCI = 完整 PCI / 本 Case 字段数。

**不要把本仓库里的默认分项公式当成已批准的官方总分公式。**

## 跑分账本

`03_runs/2026-12_v1_baseline/{legion_kg_muscle,computer_use,qiqiao_creator}/` 先建空目录，后续按 Case 回填 `run_result` JSON。
