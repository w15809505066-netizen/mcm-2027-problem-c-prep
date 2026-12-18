# 2027 美赛 C 题学习资料与练习册

配合 [六周半路线图](./ROADMAP.md) 使用。日期和两次模考安排不变；每周先完成「必做」，有余力再看选修。F 奖是备赛目标，不是靠页数或模型数量达成的验收标准。

- **现在只做一件事**：第 1 周用 2026 C 把 CSV → 图 → 英文 PDF 跑通。
- **保护模考**：2024 C 和 2025 C 在对应模考开场再读题；当周交卷以后再看优秀论文和复盘卡。
- **每周留四样东西**：数据来源和口径、可重跑脚本或笔记本、带标题和单位的图、两三句能直接放进论文的结论。每周让一位没写代码的队友按说明重跑一次。来不及就保「可重跑 + 可解释」，先砍可选模型和图。

## 第 1 周 · 12.15–12.21：读表、画图、交付一页 PDF

**必读（按顺序）**：[pandas 入门](https://pandas.pydata.org/docs/getting_started/) 的读写表格、汇总统计和 reshape 三节；[Matplotlib Quick Start](https://matplotlib.org/stable/users/explain/quick_start.html) 的 Figure/Axes 和标签；[Overleaf 30 分钟 LaTeX](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes) 的插图和交叉引用。模板先用 [COMAP 规则页](https://www.contest.comap.com/undergraduate/contests/mcm/instructions.html) 给出的 Word 或 LaTeX Summary Sheet；第三方模板并非必需。

**60–90 分钟练习**：打开 [2026 官方题目与 CSV](https://www.contest.comap.com/undergraduate/contests/mcm/contests/2026/problems/)，只做第 1 季的描述性分析，不做观众票数推断。

1. 读入 CSV；先限制评分列（列名形如 `week1_judge1_score`），再分别汇报缺失值及零分数。题面第 4 页解释了两者：未安排该评委或该周未播是 N/A；淘汰后有记录的评分是 0。不要整表填零。
2. 用 `melt` 转成长表，从列名提取周次，保留正分。按周算评分条数和分数均值；图的横轴用 `Week`，纵轴用 `Mean judge score`。这里的均值以评分记录为单位，不是选手得分总和。
3. 导出 `weekly_scores.pdf`，在 Overleaf 插图，写一句英文图注说明规则，并注明随着选手淘汰，参与均值的人群会变化，不要把趋势直接解释成选手水平提高。

**对答案**：第 1 季有效周次应为 1–6；题面举例 Trista Sutter 第 2 周被淘汰，第 3–6 周有记录的评分为 0。用这两条做检查；只对有效评委给出的正分求均值。**验收**：脚本可重跑，英文 PDF 能编译，图注说明排除项和统计口径。时间还有余裕，再加一张每周有效评分条数图和一张分布图。

## 第 2 周 · 12.22–12.28：数据审计、特征和统计结论

**必读**：[pandas 入门](https://pandas.pydata.org/docs/getting_started/) 的合并与分组；[SciPy 统计参考](https://docs.scipy.org/doc/scipy/reference/stats.html) 里按需要看 Pearson、Spearman 或 Mann–Whitney U，不用把所有检验跑一遍；[scikit-learn 常见错误](https://scikit-learn.org/stable/common_pitfalls.html) 的数据泄漏。

**动手**：继续用 2026 C 或另选一份带时间戳的表格。先定义一行代表什么、主键和可用时点；列出缺失的业务含义和异常值处理理由。做三类能说明问题的图（缺失、分布、按组或按时汇总），再构造 2–3 个预测前可得的特征。例如要预测下一周，只用过去周次，滚动统计先滞后一格，不能用当周结果或最终名次。合并时写下预期基数，用 `merge(validate=...)` 校验，并核对合并前后的行数与未匹配键。

**验收**：产出一份字段字典及数据审计表；至少举出一个不应填补的值和一个不能做特征的字段。若做显著性检验，交代样本单位、效应大小、假设和局限；同一选手的多周观测不可直接当作独立样本。想看 O 奖写法，本周可用 [2026 C 的 COMAP 论文目录](https://www.comap.org/membership/member-resources/item/data-with-the-stars)（全文可能需要会员）；读不到就用官方题面反推报告要回答的三类证据，不耽误练习。**选修**：要做分群才上 PCA/K-Means，要做多指标排序才看熵权/TOPSIS；排序要交代权重和对权重的敏感性。

## 第 3 周 · 12.29–01.04：基线、切分、稳健性

**必读**：[DummyRegressor](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyRegressor.html)、[交叉验证用户指南](https://scikit-learn.org/stable/modules/cross_validation.html)、[GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html)。学习顺序：先定验证，再做简单基线，再尝试主模型。预测未来用按时间的切分；预测未见个体、比赛等按组留出；只有近似独立、同分布的行才用随机切分。

**动手**：回归先用训练集常数或上一期数值，再选 Ridge 或一类树模型比较；分类可先用多数类作对照，再跑逻辑回归。所有模型用相同验证样本。用 MAE 解释平均错多少，用 RMSE 观察大误差是否主导；目标含 0 时别把 MAPE 当主指标。插补、标准化、特征筛选只能从训练折学习；早停与调参用验证集，锁好的最终测试集不参与模型选择。

**验收**：一张对照表包含切分依据、基线和主模型误差、样本量与失败案例；再做一个「去掉一组特征」的消融，或改变一个有实际含义的假设重跑。区分输入变化下的敏感性与未来点预测的不确定性。本仓库 [示例模板](./templates/eda_and_baseline.py) 默认随机 K 折，末折模型也不是完整重训模型；不要原样用于时序和分组数据。**选修**：[LightGBM Python API](https://lightgbm.readthedocs.io/en/stable/Python-API.html)、[SHAP 蜂群图](https://shap.readthedocs.io/en/latest/generated/shap.plots.beeswarm.html)。SHAP 解释模型，不证明因果。只在需要时补时序模型，不强求 ARIMA、Prophet 和 SHAP 全上。

## 第 4 周 · 01.05–01.11：2024 C 封闭模考＋英文写作

开场才打开 [2024 官方题目与数据](https://www.contest.comap.com/undergraduate/contests/mcm/contests/2024/problems/)（网球）。计时仍用路线图的 60–72 小时。

- 前 4 小时：用「子问 → 交付 → 验证」表拆题，确认数据粒度和指标定义。
- 中段：完成最简能跑方案，让代码与写作并行；把图、指标、实验结论写进同一张结果表，避免论文数字与脚本脱节。
- 最后 8–12 小时：冻结功能，校对正文数字、图例、引用和题目要求的 memo；用 [Manchester Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/) 查表达，少套空话。
- **交卷后才做**：先自己列 5 个问题，再去 [COMAP 历年题目和结果](https://www.contest.comap.com/undergraduate/contests/matrix/index.html) 查对应题目的官方结果与论文入口。复盘时查：同场的点是否被随机分到训练与验证？滚动特征是否偷用了未来发球或比分？如果声称存在动量，有没有与不含动量的对照比较？

**验收**：英文 PDF、运行说明和复盘表。复盘表每行写「哪里失分 → 怎么发现 → 下一场怎么避免 → 谁验证」。不以达到指定页数为目标。

## 第 5 周 · 01.12–01.18：2025 C 封闭模考＋不确定性

开场才打开 [2025 官方题目与数据包](https://www.contest.comap.com/undergraduate/contests/mcm/contests/2025/problems/)（奥运奖牌）。继续用前 4 小时定方案、最后 12 小时冻结新增功能的节奏。把训练、验证和最终测试划分先写入实验记录；冻结测试以后，写一个足够简单的基线，再根据误差决定要不要升级。

<details>
<summary>交卷后再展开：2025 C 验证检查</summary>

按整届奥运划分，不能在国家×届次的行上随机洗牌。示例：用 2016 年及更早的数据拟合、用 2020 届调参、把 2024 届整届作为最后一次回测；年份按数据中届次标签。对 2028 正式预测时，可在固定方案后重新用截至 2024 的资料训练。逐个核对国家或代表团口径、新参赛样本和未来预测时可拿到的字段。以往届成绩作为基线；按训练期可得信息处理暂缺的参赛记录，不拿 2024 实际数据调参后又把同一届当未见测试。

</details>

**资料与验收**：[SciPy Bootstrap 参考](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)（不要把相关的国家×届次行全当独立，重抽样单位由数据依赖决定）。区分参数置信区间和未来观测预测区间；明确假设，尽量同时报告回测覆盖率与平均宽度；届数少、覆盖率不稳就直说。提交「基线 vs 主模型」表、至少一个不确定性说明、和一页英文 Summary。题目每问尽量给出带单位的数字与含义，不强制填满 22–24 页，也不强制用 SHAP。

## 第 6 周 · 01.19–01.25：一键复现和交接

1. 从两次模考各选一个可复用组件，记录输入列名、默认值、输出位置和依赖版本。换目录或另一台电脑，让队友从说明独立跑通。
2. 论文端演练一次：从空项目导入图、表和文献，导出一份 PDF；核对清晰度、引用、图表编号、控制号占位符和 PDF 大小。
3. 三人分主责但互备一项：建模手解释指标，编程手提供结果清单，写作手从一份结果表核对摘要与正文。备用保存点只给队内访问；不要把正式比赛的题目、思路或中间成果推到公开仓库。
4. 建立 AI 使用日志：工具及版本、用途、用了哪一部分、人工如何验证。按 [COMAP AI 政策](https://www.contest.comap.com/undergraduate/contests/mcm/flyer/Contest_AI_Policy.pdf) 与 [当年规则](https://www.contest.comap.com/undergraduate/contests/mcm/instructions.html) 准备正文标注、参考文献和独立的使用报告。

## 最后 3 天 · 01.26–01.28：报名前确认，赛前不折腾环境

以下为北京时间；以 [COMAP 2027 官方规则](https://www.contest.comap.com/undergraduate/contests/mcm/instructions.html) 和学校通知为准。

| 事项 | 北京时间 |
| --- | --- |
| 指导老师完成注册 | 1 月 29 日 04:00 前；学校可能更早截止 |
| 比赛开始 | 1 月 29 日 06:00 |
| 停笔，不再改稿 | 2 月 2 日 09:00 |
| 提交 PDF | 2 月 2 日 10:00 前 |

- [ ] 提前和指导老师确认报名及 team control number，检查队员名单；留好提交所需的 Advisor ID。无需在公开文档记录这些编号。
- [ ] 预留提前量，指定提交人和备份人；练习检查 PDF 文件名、匿名信息、每页控制号与页码。主报告英文、可读 12 pt 及以上、最多 25 页（摘要、参考文献、普通附录等计入），AI 使用报告另附，不占 25 页；按当年要求核对 PDF 小于 25 MB。
- [ ] 开赛后只在队内讨论，不向队外个人求助，不公开赛题或中间成果；用到的外部资料和 AI 按规则记录。
- [ ] 最后一天不升级关键依赖；提前检查电源、网络、编译与本地备份，按正式时点倒排。

## 可复制的周复盘模板

```text
本周交付（链接 / 运行命令）：
问题 → 输出 → 验证：
数据粒度、关键假设与切分：
一个带单位的结果 / 对照基线：
哪个假设改变会推翻建议：
没解决什么；下一步由谁验证：
```

英文摘要起手式：先交代题目问什么，再写每问的做法和可核对的量化结果，末尾给建议和适用范围。避免只报模型名字；宁可写清一个有基线的结果，也不要塞满没有证据的结论。
