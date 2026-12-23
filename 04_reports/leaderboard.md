# Leaderboard（模板）

三方对比：军团（知识库 + 肌肉） vs 纯 Computer Use vs 七巧原生 Creator。

> 本表为空模板。数值须来自 `03_runs/` 中真实回填的 `run_result.v1`；在公式未由用户给定前，不要填写虚构总分。

| Case | 梯度 | 军团 duration_s | 军团 structure_accuracy | 军团 HITL | 军团 PCI | CU duration_s | CU structure_accuracy | CU HITL | CU PCI | Creator duration_s | Creator structure_accuracy | Creator HITL | Creator PCI |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BM-FORM-01 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-02 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-03 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-04 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-05 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-06 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-07 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-08 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-09 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-10 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-11 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-12 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-13 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-14 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-15 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-16 | L1 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-17 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-18 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-19 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-20 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-21 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-22 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-23 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-24 | L2 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-25 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-26 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-27 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-28 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-29 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-30 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-31 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-32 | L3 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-33 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-34 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-35 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-36 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-37 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-38 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-39 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |
| BM-FORM-40 | L4 |  |  |  |  |  |  |  |  |  |  |  |  |

## 备注

- PCI 口径与七巧军团司令一致：`PCI = 100 × llm_wakeup_count + 0.2 × capsule_total_chars + 15 × visual_screenshots_taken + 150 × prediction_errors_count`。四因子缺一项不算完整 PCI，未采集项不填 0。
- HITL 为 `hitl.total_interventions`。计次窗口从输入 `spec.md` 到导出 `.zip`。计入 `clarification`、`correction`、`takeover`、`recovery_prompt`，每发生 1 次记 `+1`。不计入开局标准发令 `T0`、终局导出 `.zip` 交给裁判算分，以及未打扰人类的后台静默自愈；静默自愈若引发返工，只计入 PCI 的 `prediction_errors_count`。
- HITL 空与 0 严格区分：空白或 `null` 表示未采集，`0` 表示已观察且没有介入。四个分项任一未采集时，总数保持空，不填 0。
- 官方加权总分公式：`undefined_by_user`（见 `run_result.v1.schema.json`）。
- 结构准确率分项可由 `02_tools/evaluate_zip_diff.py` 产出。
