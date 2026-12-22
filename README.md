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
├── 01_cases/                   # 只读考题库（首期 8 题）
├── 02_tools/                   # 零 Token 确定性脚本
├── 03_runs/                    # 三方跑分账本（空目录）
└── 04_reports/                 # 汇总看板模板
```

## 首期 8 题

| Case | 梯度 | 说明 |
|---|---|---|
| BM-FORM-01 / 02 | L1_single_basic | 单表基础 |
| BM-FORM-03 / 04 | L2_single_advanced | 单表进阶（公式/条件/高级控件） |
| BM-FORM-05 / 06 | L3_dual_relation | 双表关联 |
| BM-FORM-07 / 08 | L4_multi_comprehensive | 多表综合 |

每个 Case 目录含：

- `case.json` — 机器可读物理配置 + `golden_assertion`
- `spec.md` — 固定模板渲染的物理说明书（三方同一输入）
- `golden_diff_ref.json` — 导出 zip 静态 Diff 精简标准答案

梯度阈值与抽样规则见 `00_schema/tier_definitions.md`（**本次构建采用的可复现规则**，非用户另行给定数字）。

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

## 跑分指标（回填契约）

`00_schema/run_result.v1.schema.json` 要求回填：

- `duration_seconds`（耗时）
- `structure_accuracy`（结构准确率；脚本默认分项见 `evaluate_zip_diff.py`）
- `hitl`（人工介入计数占位）
- `pci`（Prompt Context Inflation）。口径与七巧军团司令所用《军团智能体设计规范》v0.1.11 §4.2 一致：
  `PCI = 100 × llm_wakeup_count + 0.2 × capsule_total_chars + 15 × visual_screenshots_taken + 150 × prediction_errors_count`
  四因子分别是推理唤醒次数、上下文胶囊字符数、实际看图张数、预期误差/返工次数。缺一项不算完整 PCI，未采集项保持空，禁止填 0。单位字段平均 PCI = 完整 PCI / 本 Case 字段数。

**不要把本仓库里的默认分项公式当成已批准的官方总分公式。**

## 跑分账本

`03_runs/2026-12_v1_baseline/{legion_kg_muscle,computer_use,qiqiao_creator}/` 先建空目录，后续按 Case 回填 `run_result` JSON。
