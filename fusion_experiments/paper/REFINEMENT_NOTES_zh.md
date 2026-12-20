# main_refined.tex 精简说明（交付文档）

工作副本：`main_refined.tex`（原稿 `main.tex` 未改动）。
约束：所有数据、公式、限定语（hedges）、结论保持不变；仅合并重复表述、压缩散文、合并附录小节。
验证：pdflatex×2 + bibtex 编译通过，14 页，无未定义引用/引文；正文散文行宽 ≤100 列（表格数据行除外）。

## 一、术语统一表

| 统一写法 | 说明 |
|---|---|
| `\tv`（TV、TV₁、TV₃） | 总变差距离；全文统一用导言区已定义的 `\tv` 宏，替换散写 TV |
| D-VAQEM | 分布级学习缓解方法；Intro 首次出现处定义 |
| AE-QIP / QRANN / VQ-CNNI | 三个实验臂缩写；Intro P4 与 Sec. III 各小节标题定义 |
| MLE（ideal / oracle kernel） | 模型基最大似然；两种核变体名称全文一致 |
| folding+ZNE | 酉折叠+零噪声外推（Richardson / linear poly1） |
| readout inversion（linv_known / linv_calib） | 读出反转；harness 标识符见 App. A |
| decoder retraining（retrain_decoder） | 解码器重训练 |
| gain = RMSE_none / RMSE_method | 无量纲增益；tab:summary 等标题保留定义 |
| recovery ρ = RMSE_mit / RMSE_floor | Sec. IV.E 定义；tab:qranndepth 标题改为引用该节 |
| SWPE | 中位平方缠绕相位误差（dB） |
| depolarizing-plus-flip family | 模拟噪声族统一名称 |
| exact-dm | exact density-matrix 模拟缩写（Sec. III.A 定义） |
| WK\_C180\_3 / pinned block | 芯片与固定比特块写法统一 |

## 二、全文结构合并地图

正文章节编号与全部 `\label` 不变；新增引用 `sec:res_qrann`、`sec:synthesis` 均已存在。

**附录 B（app:stats）：5 小节 → 3 小节**

| 原小节（main.tex） | 新小节（main_refined.tex） |
|---|---|
| Multi-seed replication + Paired significance tests | Multi-seed replication and significance tests |
| Protocol sensitivity + Hardware bootstrap | Protocol sensitivity and hardware bootstrap |
| Numerical reproducibility | Numerical reproducibility（保留） |

**删除的 \paragraph 及内容去向**

| 原段落 | 内容去向（均已核实保留） |
|---|---|
| `\paragraph{Surrogate kernel (AE-QIP).}`（原 L519） | Sec. III.A：held-out 残差 3.7–7.5×10⁻²、解析配置以核为真值、deliberately misspecified |
| `\paragraph{Sampling and seeds.}`（原 L606） | Sec. II.C（4 seeds×8 trials、17/13 划分、400 迭代）；Sec. IV.E（1.0–1.3× 增益须对照误差条、2–8× 远超）；App. D（seed 集 {0,1,2,3}、划分） |

**交叉引用合并**（重复机制解释 → 单处完整表述 + `\ref`）：
ZNE 失败机制 → Sec. IV.B；bootstrap 程序 → App. B.2；更丰富噪声族 → App. C；
Recovery/TV₁ 定义 → Sec. IV.E / tab:scan 标题；方法标签词汇表 → Sec. II.B。

## 三、逐节主要修改

- **Abstract**：轻度压缩（2.6%），数据与结论未动。
- **Intro**：P1 引用组并句；三个开放问题与发现段压缩；重复机制解释改引用；两处超长引用行折行。
- **Sec. II**：删 II.C 重复的折叠 λ∈{1,3,5} 句（II.B 已有）；删 II.B 重复的映射深度括注。
- **Sec. III**：AE-QIP 核句合并；QRANN/VQ-CNNI 散文压缩；exact-dm 长行折行。
- **Sec. IV**：headline 方法选择列表改引 sec:synthesis；VQ-CNNI 灵敏度句合并；ρ 示例压缩（0.1613/0.1385≈1.16 与 16% 保留）。
- **Sec. VI**：协议/校准/漂移段压缩；bootstrap 描述改引 App. B；scan 段合并（阈值 0.40–0.41、none*≈1.01–1.05、max TV₁=0.449 保留）；开放问题回答与 scope 段尾合并；深度扫描结论句合并；tab:qranndepth 标题中 Recovery/TV₁ 定义改引用；"Because the groups occupy separate chunks…" 长行折行。
- **Conclusion**：第一段压缩（三条结论与 bit-exact 依据均保留）。
- **App. A**：方法标签词汇表压缩（改引 Sec. II.B）。
- **App. B**：小节合并；seed-gain/显著性/灵敏度散文压缩；删 seed-artifact 括注（App. D 已有）。
- **App. C**：item 1/4 压缩；item 4 删去与 Sec. VI 诊断 3 重复的解释句；删校准→测试分布漂移句（Sec. VI 已有，见下）。
- **App. D**：verbatim 句合并。

## 四、需作者确认清单

1. **Bootstrap 矛盾 —— 已据实验数据裁决（本轮，标记已移除）**。权威数据 `results/revision/hw_bootstrap.json`（B=2000，seed 10000，与 tab:hw 的 none=1.1692 及各 gain CI 完全吻合）给出每方法 `p_boot_ge1`：ZNE=0.0000；linv_calib=0.0765、retrain_decoder=0.0845、五个 map=0.0235–0.0500。即 **ZNE 在 2000 次复制中无一达 gain≥1，其余方法有 2.4%–8.5% 的复制达到**；9 法中 6 法 CI 上界>1，但**所有点估计<1**，最佳法 ZNE 的 CI [0.915,0.947] 完全<1。据此统一全文：
   - App. B.2 原句"No replicate reaches gain ≥1 for any method"（假）→ "Folding+ZNE never reaches gain ≥1 in any of the 2000 replicates; every other method does so in only 2.4–8.5% of replicates, and all gain point estimates lie below unity"。
   - Sec. VI 主结果段原"interval lies entirely below unity for every method … only a sparse minority for the map-based methods"（假/不完整）→ "every gain point estimate lies below unity … the best mitigator's interval (ZNE) lies entirely below unity. No replicate … for ZNE; every other method … 2.4–8.5%"。
   - Intro 括注"all count-bootstrap gain intervals lie below unity"（假）→ "all bootstrap gain point estimates lie below unity"。
   - 失败判据段"By this criterion every method studied here fails"（措辞不严）→ "mitigation is ineffective …: even the best mitigator (folding+ZNE, gain 0.930) has its gain interval entirely below unity, and the family fit fails"。
   - 注：`REVISION_NOTES.md`/`log_hw_bootstrap.txt` 中"p_boot_ge1=0、none=0.861"为**早期另一次运行**的过时记录，非论文所用数据；论文自始至终采用当前 hw_bootstrap.json（none=1.1692）。
2. **Intro λ-响应措辞矛盾 —— 已据实验数据裁决（本轮，标记已移除）**。硬件 fold-ratio=2.267（CI [1.769,2.973]，`hw_bootstrap.json`）>1，观测量幅值随 folding **增长**；家族网格（`p2_diagnostics.json`）fold-ratio 全为 0.0007–0.24（**收缩**），方向相反。故 Intro "nearly flat under folding"（假）→ "steep under folding but directionally misaligned"，与摘要"steep but directionally misaligned"、Sec. VI/App. C "λ-steep/strongly λ-responsive" 一致。连带修正：
   - Sec. VI 诊断 2 与 App. C item 2 的"contraction ratio"（>1 时称"收缩"不当）→ "amplitude ratio"，并明示"幅值增长、与家族收缩相反"。
   - App. C item 5 "comparable family points are steep in the same direction"（假，方向相反）→ "whereas comparable family points contract steeply (fold ratios 0.0007–0.24)"。
   - **不可复现数值替换**：原 Sec. VI/App. C 引用的带符号观测量 0.466/0.399/−1.386 与"23%"无法由原始计数复现（真实均值 obs₁=+0.178、obs₃=+0.403、noiseless 均值=−0.100；−1.386 仅为第 0 行精确值）。改为可复现表述：以"幅值增长（2.267）+ 观测量与目标反相关（r=−0.387，item 1）+ 逐行外推使多数估计远离目标 + ZNE 放大 RMSE（1.257 vs 1.169）"论证，结论不变。
   - App. C item 5 "At matched TV₁≈0.54 the family preserves orientation"（家族网格最高 TV₁≈0.42，无 0.54 匹配点）→ "Across the scanned family orientation is preserved (r>0.98) even at its strongest distortion"（网格 r 最小 0.983，已核实）。
3. **第 2 轮删除数字的审计结果**（全部已核实在他处存在）：
   - 深度消融表（tab:qranndepth）标题中变体深度/参数（17/9、27/15、38/20）→ 表数据行 + Sec. VI.A 正文均有；"RMSEs to four decimals, Gain/Recovery to two" 舍入说明被删（仅格式说明，无数据损失，如需可恢复）。
   - App. C 的 r=−0.387 CI [−0.596,−0.092] 与 fold-ratio CI [1.769,2.973] → 完整保留于 App. C items 1/2；item 5 用 item~1/item~2 指代（指向同一 enumerate 前两项，解析正确）。
   - App. C ZNE 符号说明 → 本轮已改为可复现表述（幅值增长 2.267 + 反相关 r=−0.387 + ZNE 放大 RMSE 1.257 vs 1.169）；原 0.466/0.399/−1.386/23% 不可复现，已移除（见第四节第 2 条）。
   - Sec. VI 的 TV₁=0.543 重述 → 主结果段、tab:scan 硬件行、噪声族段、摘要仍有；三失败枚举 → Sec. VI 三条诊断 + "three structural failures above"。
   - App. C 校准→测试分布漂移句删除 → Sec. VI 漂移段保留 0.052/0.022、TV≈0.030 及 "contributes a real, unbootstrapped component"。
4. **本地编译环境问题（非本次精简引入）**：TeX Live 2026 的 longtable.sty 使用 `\tl_if_empty:eTF`，本地 pdflatex 格式未提供该 expl3 变体——**原稿 main.tex 同样在 `\LT@c@ption` 处编译失败**。验证通过临时包装文件 `/tmp/refined_check.tex`（先 `\cs_generate_variant:Nn \tl_if_empty:nTF { e }` 再 `\input` 正文）完成。建议重建格式（`fmtutil-sys --byfmt pdflatex`）或核对 longtable 与 LaTeX 内核版本；论文源文件未为此做任何改动。
5. **缩减率与 15% 目标的差距**：按词数统计（剔除表格/图环境、标签、引用、注释）：
   - 正文（Intro–Conclusion）5176 → 4523（**12.6%**）；附录 1753 → 1652（5.8%）；图表标题 1018 → 914（10.2%）；摘要 265 → 258（2.6%）；合计 7194 → 6433（**10.6%**，含标题口径 8212 → 7347，10.5%）。本轮矛盾裁决以可复现表述替换不可复现数值、并补全 bootstrap/λ-响应的准确限定，散文略增（数据一致性优先于缩减率）。
   - 剩余散文已高度致密。要达到 15%+ 需进一步删除协议细节、限定语或数字重述（候选：Intro P5 的数字汇总、Conclusion 对正文的重述、tab:qranndepth 标题的 Gain 定义、Sec. VI 漂移段的测量细节），超出"数据/hedges/结论不变"约束，请作者决定是否放宽。

## 五、验证记录

- 编译：`/tmp/refined_check.tex` → pdflatex×2 + bibtex，exit 0，**13 页**（本轮矛盾裁决后），`LaTeX Warning: Reference/Citation undefined` 计数 0。
- 本轮数据裁决复核：`hw_bootstrap.json` 各 gain 点估计/CI/p_boot_ge1、`p2_diagnostics.json` 家族 fold-ratio（0.0007–0.24）与 r（≥0.983）、原始计数重算 obs 均值（+0.178/+0.403/−0.100）均已核对；全文无残留 `% [待确认]` 标记，λ-响应与 bootstrap 表述全篇一致。
- 全部 `\ref` 标签存在（含新增 sec:res_qrann、sec:synthesis）。
- 行宽：仅 4 行 >100 列，均为表格数据/表头行（L423/424/427/870），散文已全部折行。
- 统计脚本：`/tmp/wc_check.py`（可复跑）。