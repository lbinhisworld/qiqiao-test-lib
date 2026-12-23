# L1~L4 梯度定义与抽样规则

> **声明**：用户指定了四档名称（`L1_single_basic` / `L2_single_advanced` / `L3_dual_relation` / `L4_multi_comprehensive`）与首期各 2 个 Case，**没有另行给定数值阈值**。下文阈值是本次构建根据实际解析结构制定的**可复现规则**，不是用户给定数字。

## 连通图切分

- 节点：通过跳过规则后的有效表单（`field_count > 0`，且名称不命中跳过正则）。
- 边：字段类型为以下之一，且目标 `form_id` 同包内存在：
  - `foreignSelection`（外键选择）
  - `subform` / `childFormAssociation`（子表单 / 子表单关联）
  - `relatedQuery`（关联查询）
  - `multiFormAssociation`（多表关联；物理上同样产生跨表依赖，纳入连通）
- 每个连通分量成为一个候选 Case；无跨表边的独立表为单表候选。

## 跳过规则（与帕累托口径一致）

正则（忽略大小写）：

```text
(测试|test|临时|demo|空白|空表|探针|临时表|sandbox|sample)
```

另：`field_count == 0` 的表跳过。

## 梯度阈值（本次构建采用）

| 梯度 | 目录 | 阈值 |
|---|---|---|
| L1 | `L1_single_basic` | 恰好 1 表；无跨表边；字段类型均不在高级集合；无公式；无真实 `usage_condition` |
| L2 | `L2_single_advanced` | 恰好 1 表；无（或仅指向包外缺失表的）跨表边；有公式 **或** 可见条件 **或** 高级/关联类控件 |
| L3 | `L3_dual_relation` | 连通分量恰好 2 表 |
| L4 | `L4_multi_comprehensive` | 连通分量 ≥ 3 表 |

高级控件集合 `ADVANCED_TYPES` 见 `02_tools/build_form_benchmark.py`（含外键/子表单/关联查询/富文本/定位等）。

## 抽样规则（确定性、可复跑）

1. 对每个梯度的候选先做过滤（**本次构建采用，非用户另行给定数字**）：
   - L1：`5 <= field_count <= 30`
   - L2：优先 `field_count >= 5` 且（有公式 **或** 真实可见条件）；否则退化为 `field_count >= 5` 的高级单表
   - L3：`field_count >= 5`
   - L4：`field_count >= 8`
2. 过滤后按元组升序排序：
   `(form_count, field_count, edge_count, pkg_id, ",".join(sorted(form_ids)))`
3. 优先选取 **不同 `pkg_id`** 的前 2 个；不足则按序补足；再不足则回退到未过滤池。
   - L1 扩充：在上述前 2 个之后，按同一排序继续优先 **尚未用于 L1 的不同 `pkg_id`**，补足到 10 个；不同包不足 10 个时，再按排序从同一包补足。跳过已被任何已选 Case 使用的同一张表（同 `pkg_id` + `form_id`）。
   - L2 扩充：在上述前 2 个之后，按同一排序与 L2 过滤顺序（先公式/真实可见条件，再高级单表）继续优先 **尚未用于 L2 的不同 `pkg_id`**，补足到 10 个；不同包不足 10 个时，再按排序从同一包补足。跳过已被任何已选 Case 使用的同一张表，并跳过与已选 L2（含 BM-FORM-03/04）物理结构相同的候选：字段名、类型、必填、选项、公式原文、可见/可用条件原文按字段顺序一致（按原文比较）。凑不满时不硬塞重复题。
4. 首期固定 Case ID：
   - L1 → `BM-FORM-01`, `BM-FORM-02`，扩充追加 `BM-FORM-09` ~ `BM-FORM-16`（`BM-FORM-03` ~ `BM-FORM-08` 不重排）
   - L2 → `BM-FORM-03`, `BM-FORM-04`，扩充追加 `BM-FORM-17` ~ `BM-FORM-24`（已有编号不占用、不重排）
   - L3 → `BM-FORM-05`, `BM-FORM-06`
   - L4 → `BM-FORM-07`, `BM-FORM-08`

## 拓扑建表顺序

- 若表 A 通过关联边指向表 B，则 B 依赖被满足后 A 再建（B 在 `build_order` 中靠前）。
- 若存在环：先输出无环前缀（Kahn），剩余环内节点按 `form_id` 字典序追加；并在 `build_order_meta` 记录环与可执行规则，不静默丢弃。
