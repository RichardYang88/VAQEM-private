# main_refined.tex 精简说明（交付文档）

工作副本：`main_refined.tex`（原稿 `main.tex` 未改动）。
约束：所有数据、公式、限定语（hedges）、结论保持不变；仅合并重复表述、压缩散文、合并附录小节。
验证：pdflatex×2 + bibtex 编译通过，**14 页**（含完整参考文献），无未定义引用/引文；正文散文行宽 ≤100 列（表格数据行除外）。bibtex 需 `BSTINPUTS=/tmp/bstx:`（apsrev4-2.bst 不在默认搜索路径，见第四节第 4 条）。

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
4. **本地编译环境问题（非本次精简引入）**：TeX Live 2026 的 longtable.sty 使用 `\tl_if_empty:eTF`，本地 pdflatex 格式未提供该 expl3 变体——**原稿 main.tex 同样在 `\LT@c@ption` 处编译失败**。验证通过临时包装文件 `/tmp/refined_check.tex`（先 `\cs_generate_variant:Nn \tl_if_empty:nTF { e }` 再 `\input` 正文）完成。建议重建格式（`fmtutil-sys --byfmt pdflatex`）或核对 longtable 与 LaTeX 内核版本；论文源文件未为此做任何改动。**另：bibtex 报 "I found no style file"（apsrev4-2.bst 不在 kpsewhich 路径）**，须以 `BSTINPUTS=/tmp/bstx: bibtex refined_check` 运行（bst 已置于 `/tmp/bstx/apsrev4-2.bst`）；否则 .bbl 为空、引文全部 undefined。此前交接摘要中的"13 页"系 bibtex 未成功（参考文献为空）时的计数；含完整参考文献的真实页数为 **14 页**（移动前后一致）。
5. **缩减率与 15% 目标的差距**：按词数统计（剔除表格/图环境、标签、引用、注释）：
   - 正文（Intro–Conclusion）5176 → 4523（**12.6%**）；附录 1753 → 1652（5.8%）；图表标题 1018 → 914（10.2%）；摘要 265 → 258（2.6%）；合计 7194 → 6433（**10.6%**，含标题口径 8212 → 7347，10.5%）。本轮矛盾裁决以可复现表述替换不可复现数值、并补全 bootstrap/λ-响应的准确限定，散文略增（数据一致性优先于缩减率）。
   - 剩余散文已高度致密。要达到 15%+ 需进一步删除协议细节、限定语或数字重述（候选：Intro P5 的数字汇总、Conclusion 对正文的重述、tab:qranndepth 标题的 Gain 定义、Sec. VI 漂移段的测量细节），超出"数据/hedges/结论不变"约束，请作者决定是否放宽。

## 五、验证记录

- 编译：`/tmp/refined_check.tex` → pdflatex×2 + bibtex（`BSTINPUTS=/tmp/bstx:`），exit 0，**14 页**（含完整参考文献；浮动体移动前后均为 14 页），`LaTeX Warning: Reference/Citation undefined` 计数 0，无 "float too large"/"h float specifier changed" 警告。
- 本轮数据裁决复核：`hw_bootstrap.json` 各 gain 点估计/CI/p_boot_ge1、`p2_diagnostics.json` 家族 fold-ratio（0.0007–0.24）与 r（≥0.983）、原始计数重算 obs 均值（+0.178/+0.403/−0.100）均已核对；全文无残留 `% [待确认]` 标记，λ-响应与 bootstrap 表述全篇一致。
- 全部 `\ref` 标签存在（含新增 sec:res_qrann、sec:synthesis）。
- 行宽：仅 4 行 >100 列，均为表格数据/表头行（浮动体移动后为 L429/430/433/870），散文已全部折行。
- 统计脚本：`/tmp/wc_check.py`（可复跑）。
- 浮动体复核（第六节）：图/表编号已按首次引用顺序重排，首引序==编号严格升序（脚本复核 YES）；被移动浮动体内容多重集（去浮动参数）一致；含完整参考文献 14 页、0 未定义。

## 六、浮动体按首次引用顺序重新编号并就位（本轮）

**问题**：原稿图号不按首次引用排序——正文阅读序先见 Fig.4（aeqip_ident，Sec. III.A），再 Fig.5、Fig.3，最后才 Fig.1–2（Sec. IV.A）；表号亦倒置（sens、qranndepth 在 Sec. IV 被提前引用，scan 先于 hw）。学术规范要求图/表编号严格按首次引用顺序（自 Fig.1、Table I 起），且每个浮动体在首次引入处有引用与说明。

**方案**：按首次引用顺序重排同类浮动体源码（LaTeX 按源码顺序编号 ⇒ 编号即首引序），并把每个浮动体置于其首引段之后；单栏 `[htbp]`、双栏通栏 `[!t]`（REVTeX 通栏浮动仅支持 t/p）；不改动图表内容、caption、`\label`、章节顺序；同类浮动体之间以正文段或异类浮动体隔开，不连续堆放。

**图新编号**（按首引序）：

| 新号 | 图 | 首引段 | 放置 |
|---|---|---|---|
| Fig.1 | aeqip_ident | Sec. III.A | III.A 段后 |
| Fig.2 | aeqip_eps | Sec. III.A | III.B 首段后（与 Fig.1 隔一段避免堆叠） |
| Fig.3 | qrann_case | Sec. III.B | repro 段后 |
| Fig.4 | rmse_panels | Sec. IV.A | headline 段后 |
| Fig.5 | heat | Sec. IV.A | 表III 之后（表隔两图） |
| Fig.6 | vqcnni_case | Sec. IV.D | VQ-CNNI 段后 |

**表新编号**（按首引序）：I=equiv、II=repro、III=summary、IV=hwbudget、**V=scan、VI=hw**（交换源码顺序，scan 首引早于 hw）、VII=depthscan、VIII=qranndepth、IX=matrix（longtable，非浮动）、X=seedgains、XI=sens。

**保留附录结构（作者选项 B）**：sens（附录 B.2）与 qranndepth（Sec. VI.A）留在有完整说明处；Sec. IV 两处提前表号引用改为引章节/附录，使表号首次出现仍严格按序：
- Sec. IV.D `(Table~\ref{tab:sens}, Appendix~\ref{app:stats})` → `(Appendix~\ref{app:stats})`。
- Sec. IV.E `as the shallow hardware variant does in Table~\ref{tab:qranndepth}` → `… does (Sec.~\ref{sec:hwdepth})`。
- scan 表移到 Sec. VI pipeline 验证段后（位于 hw 之前，与 hwbudget 隔一段）。

**验证**：
- 首引序==编号：图 [1,2,3,4,5,6]、表 [I…XI] 按首次引用（行,列）排序后严格升序（脚本复核 YES）。
- 内容：7 个被移动浮动体（6 图 + scan）内容多重集（去浮动参数）移动前后一致；其余浮动体仅改参数。
- 编译：含完整参考文献 **14 页**，0 未定义引用/引文，0 浮动警告。
- 每个浮动体均有正文引用 + caption 说明；源码紧跟首引段。
- `main.tex` 未改动；散文无 >100 列行（仅表格数据行除外）；词数 6431（删两处提前表号引用微减 2 词）。
- 落点页：图1/2 p4、图3/4 p5、图5 p6、图6 p7；表I p4、II p6、III p7、IV–VI p8、VII/VIII p10、IX p11、X/XI p13。通栏 `[!t]` 浮动受顶页槽位限制，个别表（repro/summary）落点较首引晚 1–2 页，属 LaTeX 浮动排版固有行为；源码位置均在首引段后。

## 七、表格编号写法统一（本轮）

**问题**：正文与表标题混用罗马数字（本文表格，经 `\ref` 渲染为 I–XI）与阿拉伯数字 `Table~4`。后者共 2 处（Sec. III.B 正文 L364、tab:repro 标题 L394），均指**原始 QRANN 论文（Ref. yang2026qrann）的表 4**。

**处理**：按作者要求统一为罗马数字，两处 `Table~4` → `Table~IV`。
- 注：原始 QRANN 稿（`A_quantum_residual_attention…/Manuscript.tex`，Springer `sn-jnl` 类）表格本用阿拉伯数字，其第 4 表即 few-shot 复现表；本文改用 `Table~IV` 为同一序号的罗马写法，所指不变（4=IV），读者仍可对应。

**排查其它编号**：全文其余表格引用均用 `Table~\ref{…}`（罗马 I–XI，无硬编码）；图引用均用 `Fig.~\ref{…}`（无硬编码数字）；图缩写统一 `Fig.`/`Figs.`，无 `Figure` 全拼混用；无残留阿拉伯表号。


## 八、Table VIII 数据完整性核查 + 模拟器可复现性（本轮）

**起因**：作者质疑 tab:qranndepth（Table VIII）中 Medium/Full 的 Gain 恰为 1.00、best 与 none 四位小数全等"绝对不可能"，要求查代码并重做实验。

**核查结论（原回退设计）：表格正确，非 bug。**（呈现方式后经作者批准改为方案 C，见下文「Table VIII 呈现方式修订」）
- 代码 `exp_hw_depth_scan.py::analyze_variant`（L420–425）：best 初始化为 none，仅当某缓解方法 RMSE **严格更小**才替换；全劣时 best 保留 none → Gain=1.0000。表标题已注明此为"回退记录，非舍入巧合"。
- 数据证实 Medium/Full 全部 9 种缓解方法 RMSE 均 > none（Medium 最优缓解 ZNE=0.9930 vs none=0.9793；Full ZNE=1.3608 vs 1.2186），与正文及 Table VI 中心负结果自洽；各缓解 RMSE 互异且 ≠ none，排除"缓解被静默跳过"。
- 三重验证：① 从原始芯片计数重跑 Phase 3 分析 → summary 逐位相同、逐方法 RMSE 差 <1e-12；② 绕过 fusion_lib 直接从 raw counts 独立重算 none-RMSE → 吻合至 10 位小数（Full 1.2185871899 / Medium 0.9792878491 / Shallow 0.7001893842）；③ 其余单元格（Floor 0.5505/0.1795/0.0617、tv₁ 0.341/0.276/0.588、Recovery 0.78/5.46/19.74、Shallow Gain 1.63=retrain_decoder）全部核对通过。

**模拟器对照的可复现性修复**：
- 发现 `exp_depth_scan.py` 含噪采样未设种子（Aer `run(shots=1024)` 无 seed_simulator），8 行×1024 shots 涨落大；原引用值 1.08/1.55/2.08 为单次运行结果，"随深度单调递增"表述脆弱（无种子重跑得非单调 1.47/1.29/1.36）。
- 修复：含噪采样加确定性 per-(fold,row) 种子 `seed_simulator=SEED+1000*fold+i`（SEED=42）；训练为 statevector 确定性，D-VAQEM/retrain 已用 SEED → 全流程可复现。
- 加种子重跑两次**逐位一致**：Shallow 1.1642 / Medium 1.7437 / Full 2.4504（均 >1；本种子下恰单调，但结论不依赖单调性）。
- 正文措辞软化（L934–940）：删 "gain increasing with depth … because deeper circuits offer more noise bias to correct"，改为 "positive gain at all three depths (1.16/1.74/2.45-fold; fixed sampling seed) … mitigation helps throughout in simulation, the opposite of the hardware trend where the medium and full variants fail"。
- 引用 artifact `results/exp_depth_scan.json` 已更新为加种子可复现版本。

**Table VIII 呈现方式修订（作者批准，方案 C：去回退、显式负增益）**：
- 作者指出回退写法（Gain=1.00）掩盖了缓解造成的实际损害，要求记录真实缓解后数据以量化负收益。经选定方案 C：best/Gain 改为**真实最优缓解值**（排除 none 回退），Gain=none/best_mit 直接 <1。
- 新表值：Shallow best=retrain_decoder 0.4289 / Gain 1.63 / Recovery 0.78（不变）；Medium best=ZNE 0.9930 / Gain **0.99** / Recovery **5.53**；Full best=ZNE 1.3608 / Gain **0.90** / Recovery **22.04**。负收益：Medium 缓解使 RMSE 恶化 ~1.4%，Full ~10.5%。
- 代码 `exp_hw_depth_scan.py::analyze_variant` 去掉 none 回退（`best=min(非none方法)`，与模拟器脚本 `exp_depth_scan.py` 定义一致）；重跑 Phase 3 分析更新 `hw_depth_scan.json`（best_method/gain/recovery）。
- 标题：best 定义为 "lowest-RMSE mitigator, excluding the unmitigated baseline"，注明 Gain<1 即最优缓解亦恶化；正文 First 观察句显式给出 gain 0.99/0.90。列头保留 "best"（由标题定义），避免 "best mit." 加宽致 4.55pt 溢出。
- 一致性：L828–840 失败判据段落本就用真实增益 0.930（主硬件表），与方案 C 一致；L946 的 5.46 为 none/floor（相对噪声惩罚），非 Recovery，保留；tab:matrix 的 "none 1.00" 为 none 方法自身平凡增益，无关。

**验证**：pdflatex×2 + bibtex（`BSTINPUTS=/tmp/bstx:`、`BIBINPUTS=paper/`）exit 0，**14 页**，0 未定义引用/引文，0 浮动警告，**0 溢出 hbox**；编辑区行宽 ≤100 列；`main.tex` 零改动；`main_refined.pdf` 已刷新。

**表头术语统一（Table VII，作者批准方案 A）**：
- 作者指出 Table VII（TV̄_raw/TV̄_mit）与 Table VIII（none/best）未缓解基线标签不一致。全文 Table III/V/VI/VIII 均用 **none**，唯 VII 用 raw。
- 最小统一：Table VII 表头下标 **raw→none**（TV̄_none）；**mit. 保留**——该列专指 D-VAQEM（浅电路扫描所用方法），非 best-of-stack，故不宜改 best。
- 标题补注：TV̄_none/TV̄_mit 为未缓解 / D-VAQEM 缓解输出的平均 TV 距离，Gain 为其比值。
- 两表**度量不同**（TV 距离 vs RMSE）、**结构不同**（按深度扫描 D-VAQEM + Result 成败列 vs 按架构消融 + Floor/Recovery/n_p），列集合差异合理，仅统一术语标签。
- 编译 14 页、0 未定义、0 浮动、0 溢出；`main.tex` 零改动；PDF 已刷新。

**小节标题修正（sec:hwdepth，作者批准方案 A）**：
- 作者指出：Table VII（2-qubit）全深度 gain>1，Table VIII（5-qubit QRANN）仅 depth 17 gain>1，说明深度、qubit 数、线路结构均影响缓解；原标题 "Depth dependence on the device" 窄于内容。
- 正文 L953–957 已结论 "safe operational depth depends on both qubit count and circuit architecture"，L887–889 亦列三因素，故仅改标题匹配内容，正文不动。
- 标题改为 "Depth and circuit-structure dependence on the device"（structure 涵盖 qubit 数+架构）。L938 "depth-dependent failure" 为族内描述，保留。
- 引用均用 `\ref{sec:hwdepth}` 编号，改标题安全；编译 14 页、0 未定义、0 浮动、0 溢出；`main.tex` 零改动；PDF 已刷新。

**两实验逻辑梳理 + 通用 ansatz 澄清（作者要求，本轮）**：
- 作者疑问：补做 depth 17/27 对齐 Table VIII 能否分离 qubit 数？两比特模型是否仍是 QRANN？核查 `depth_scan.py::gates()/pars_for()/build()`：Table VII 线路为**通用硬件高效 ansatz**（H+RZ 编码 + L 层 RY--CX--RY），参数/特征均 `rng.uniform` **随机未训练**，度量 TV、缓解仅 D-VAQEM；**非 QRANN**（QRANN 为 `qrann_ref.py` attention_layer(5)+pooling、5-qubit、可观测量 2·Z₂Z₃、PCA 合金数据训练、RMSE、全栈）。故对齐深度仍混淆架构/参数/数据/度量/方法/qubit 数 ≥6 变量，**不能分离 qubit 数**；且 17/27 无硬件数据（现 depth_scan_ana.json 为 4 次运行合并），不可凭空填数。作者据此放弃补做。
- 作者批准加澄清句。opening（L844–855）重写：明确两比特为"chip-level positive control"，通用 HEA（H/RZ 编码 + RY--CX--RY，随机未训练参数），"deliberately not a QRANN circuit"，探芯片缓解能力而非 QRANN 模型。
- 互补逻辑显式化：B（Table VII）=芯片级阳性对照（证芯片+栈可缓解浅线路，排除"芯片普遍不可缓解"，且时间噪声主导深度）；C（Table VIII）=模型级深度隔离（QRANN 族内固定 qubit 数/可观测量/栈，只变深度，阈值 17–27）。caveat（L892–899）改为诚实限定：B 非 QRANN，qubit 数/架构/可观测量/方法同时不同，"cannot attribute … to any single cause"；C "isolates depth within the identical 5-qubit QRANN family, holding qubit count, observable, and mitigation stack fixed"。
- 结论段（L962–968）软化：B 在 7–37 全可缓解，对比"suggests---rather than isolates---a dependence … on circuit structure and scale"，"within the QRANN family the transition is sharp"。删去原"depends on both qubit count and circuit architecture"的过度宣称。Conclusion 节 L978–981 为准确事实陈述，保留。
- **冗余判断：不删除**。B 与 C 互补而非冗余——B 是唯一两比特证据 + 独立阳性对照（非 QRANN 专属），删去会丢失广度与 structure/scale 维度；C 单独只能证 QRANN 族内深度依赖。depth-7 单点演示已并入扫描段，无独立冗余。真正问题是"分离 qubit 数"过度宣称，已以诚实限定修正，而非删实验。
- **验证（独立复核）**：shim 编译 exit 0，**14 页**，0 未定义引用/引文，**0 溢出 hbox**；编辑区行宽 ≤100；`main.tex` 零改动；PDF 已刷新。数值复核：hw_depth_scan.json gain 1.6327/0.9862/0.8955、recovery 0.7791/5.5331/22.0444；exp_depth_scan.json 种子 gain 1.1642/1.7437/2.4504；残留坏串 19.74/mathrm{raw}/best mit. 均无。

## 2026-12-20（第二轮：表格精简、外部编号统一、措辞/浮动判断）

- **item 1（verbose + 本地引用）**：sec:hwdepth "Second" 观察删去 "(p=0.002, q=0.02, same protocol, fixed sampling seed)" 过程赘述与 "artifact \texttt{exp_depth_scan.json}" 本地文件引用，保留三个增益值（1.16-/1.74-/2.45-fold）。全第 V 章扫描确认无其他本地文件引用。
- **item 2（编号统一）**：根因——原始 QRANN 论文用 Springer sn-jnl.cls，\thetable=\@Alph\c@section\arabic{table}（阿拉伯），其 few-shot 表为 tab4="Table 4"；本文外部引用误写罗马 "Table~IV"。改为 "Table~4"（阿拉伯，匹配原文）。本文自身表格均 REVTeX 罗马（I–IX）内部一致，图阿拉伯；仅外部引用风格不匹配，已修。
- **item 5（Table I 判断：保留）**：tab:equiv 是"比特精确复现/可验证噪声地板"论点的证据 backbone（unitary diff 0.0、functional/output <1e-15、0/78 gate-slot、cross-training R² diff 2.2e-4）；结论与摘要反复依赖 "verified re-implementation"。近零差值正是核心内容，非"无信息"。保留（版面紧张可移附录，但不应删）。
- **item 6（Table II/IV 判断：删除）**：
  - Table II（tab:repro 复现表）删除——prose 已述"三指标在 reported std 内一致"，与 Table I cross-training 验证部分重叠；三对数值（R²/RMSE/MAE paper vs this work）+ 深度约定差异（原文 14 不可复现，本文 39）并入 prose L363–370。
  - Table IV（tab:hwbudget 配额预算表）删除——prose L582–588 已含全部数字（36 线路、4 keymap、8+8 行、folds{1,3}、16/组、1024 shots、33568 总、800 keymap、深度 38–107），表无增量；删表并去 \ref。
- **item 3（"every method fails" 判断：不软化）**：点估计全<1、最优 mitigator CI 全<1，且 L700–714 已充分限定（非 ZNE 法 CI 含 1、bootstrap 2.4–8.5%）。为准确点估计陈述，非过度宣称；不必软化，保留。
- **item 4（stuck-float 判断：不专门修）**：删 2 表后 stuck 警告由 2 处（510/670）减为 1 处（L573）。日志诊断为 fig:heat（Fig 5 单栏热图）良性延迟至第 7 页（Section V 起始页），已正确放置；tab:summary（Table II）第 6 页正常。论文 14 页干净，专门浮动手术风险>收益，本轮不修；camera-ready 抛光再处理。
- **验证**：shim 编译 exit 0，14 页，0 未定义引用/引文，0 溢出 hbox；无悬挂 \ref（tab:repro/tab:hwbudget 无残留）、无残留 "Table~IV"/exp_depth_scan；表格重编号 9 张（I=equiv, II=summary, III=scan, IV=hw, V=depthscan, VI=qranndepth, VII=matrix, VIII=seedgains, IX=sens），所有 \ref 自动更新；编辑区行宽≤100；main.tex 零改动；PDF 刷新。

## 2026-12-20（第三轮：Appendix C 精简、Appendix D 删除、Data Availability 清理）

- **item 1（Appendix C 冗余精简）**：app:diag 原 5 项大量重复 Section V 的定性叙述（"device has inverted not merely compressed"、"structural failure not shot-count"、"outside symmetric family"，item 5 又重复 fold ratio/bin offsets/orientation）。Section V 已有 3 项诊断 enumerate + "Choice of simulator noise family" 段。精简 C 为纯定量补充：保留全部 bootstrap CI、sign agreement 5/8 [5/8,6/8]、TV CI [0.169,0.189]、fold ratio CI [1.769,2.973]、uniform-contraction 预测向量 (0.042,0.003,-0.028,-0.017)、max-row 0.568、shot-noise floor 0.021/0.035、calib/science CI、extended-family fit（coherent/T1/T2/asymmetric readout，relaxation→0）；删冗余解释（intro 明示 "interpretation is given there and not repeated"）。app:diag 仍被 Section V 引用 4 次，标签保留。C 由 ~64 行缩至 ~35 行。
- **item 2（Appendix D 删除）**：app:repro "Reproducibility and data availability" 整段删除——无任何 \ref{app:repro}；代码仓库已在 Data Availability（GitHub URL）提供，复现细节见代码 readme。删去软件版本/种子{0,1,2,3}/17-13 与 8-8 split/无 test 选参等 consolidated 陈述（要素散见 Section III median-R² 选参、Appendix B 多种子、Section V 8+8 行；完整复现以 repo/readme 为准）。附录现 A=matrix, B=stats, C=diag。
- **item 3（Data Availability 清理）**：删结论脚注（WK_C180_2 早期 R=5 执行跨代确认负结果）；删 \paragraph*{Competing interests.} 与 \paragraph*{AI-use disclosure.} 两段。Data Availability 节（GitHub URL）与 acknowledgments 保留。
- **验证**：shim 编译 exit 0，14 页，0 未定义引用/引文，0 溢出 hbox；无残留 app:repro/Competing/AI-use/WK_C180_2/脚注；app:diag 4 处引用有效；正文 1225 行（净减 76 行）；main.tex 零改动；PDF 刷新；既有 fig:heat 良性 stuck-float 不变（未触及）。
- **补记（Appendix D 缺失要素补回）**：逐项核查 D 删除内容在正文的覆盖——已散见者保留（17/13 split L230–231、无 test 调参 L243、exact density-matrix L250、四种子 0–3 L239/1077、8/8+S=1024 Section V、scan 参考+2 种子 L613/719、seed-0 复现 L1184、median-R² 选参 L371、pinned block L606、repo URL Data Availability）。**真正缺失者补回**：① Section II 协议段末补软件栈句（qiskit 2.5.2/aer 0.17.2 exact density-matrix、autograd map training、numpy 2.2.6/scipy 1.15.3/matplotlib 3.10.9）；② Section V pipeline 将 "gate-list conversion to the vendor SDK" 扩为 "via pyqpanda3 to the OriginQ quantum cloud SDK, with server-side mapping onto the pinned qubit block"（补 pyqpanda3/OriginQ 云/server-side mapping）。重编译 exit 0、14 页、0 undefined/0 overfull、行宽合规、main.tex 未动。

## 2026-12-20（第四轮：摘要压缩）

- **单位澄清**：用户称摘要"2000 word"欲压至"1200–1500 词"。实测原摘要仅 261 词，但去 LaTeX 命令后约 2017 字符（含命令 2079），与"2000"吻合；目标 1200–1500 词反比原文长，故按**字符数**理解并执行（压缩至 1200–1500 可见字符）。
- **压缩结果**：摘要由 261 词/~2017 可见字符缩至 **176 词/1486 可见字符**（原始含命令 1514）。保留核心：三层级对比、三模型族、QRANN 比特精确复现、四种子、distribution-level maps 唯一全配置改善（best-map 1.9–8.0）、ZNE 结构性受限、ML 精确噪声下才胜、单次超导 QPU 执行负结果、噪声 outside family（反关联/λ 失配/calibration-science drift）、TV≈0.40 边界与 device tv1=0.543、浅线路阳性 margins。删冗余修饰与重复解释，未改正文/数值。
- **验证**：shim 编译 exit 0，**13 页**（较前 14 页减 1），0 未定义引用/引文，0 溢出 hbox；编辑区行宽≤100；main.tex 零改动；PDF 刷新。摘要缩短引起分页重排，stuck-float 警告位置移至 L653/L868（各 2 + clearpage deferred 2），但 aux 确认 tab:hw/tab:qranndepth 等仍正常放置（页 8/10），无缺失浮动；属良性延迟，待 camera-ready 抛光。
- **更正既有笔记**：前几条"0 浮动警告"不准确。独立编译发现 **4 处既有 stuck-float 警告**（L510、L670 各 2 + clearpage deferred）；用暂存区基线（本次编辑前，1325 行）同法编译对比，警告**完全相同**、14 页、0 溢出——证明为**既有浮动漂移问题，非本轮编辑引入**（本轮编辑均在 L844+ 下游）。此即遗留的 tab:repro/tab:summary 浮动晚 1–2 页问题，待后续处理。