# 2027 美赛 C 题（0 基础 → F 奖）6 周半逐周备赛路线图

> **时间跨度**：2026.12.15 – 2027.01.28（北京时间 1 月 29 日早上 6:00 开赛）  
> **核心策略**：前 3 周“补齐 0 基础工具链 + 吃透 O 奖套路”，第 4–5 周“两次全真模拟暴露并修复短板”，第 6 周“冲刺打磨与合规检查”。

> **开练入口**：[配套学习资料与练习册](./STUDY_GUIDE.md)。按周列了必读资料、真题入口、实操和验收；旧计划里列出的进阶模型是选修，不是奖项门槛。

---

## 第 1 周（12.15 – 12.21）：0 基础入门与环境基建

**本周目标**：配好所有软件环境，掌握 Python 基础数据处理与画图，能看懂 C 题在考什么。

### 1. 本周要干什么
* **Day 1–2（团队与环境）**：
  * 确定 3 人分工（建模手 / 编程手 / 论文手），约定每天固定同步时间。
  * 安装 Python（推荐 Miniconda / Anaconda）+ VS Code 或 JupyterLab。
  * 注册 **Overleaf**（[overleaf.com](https://www.overleaf.com)），导入 `mcmthesis` 模板并成功编译出第一份空白 PDF。
* **Day 3–5（Python 数据科学 0 基础速成）**：
  * 学习 `numpy` 数组与 `pandas` 表格操作：读取 CSV/Excel、筛选切片、缺失值填充（`fillna` / `dropna`）、分组聚合（`groupby`）、多表合并（`merge`）。
  * 学习 `matplotlib` 与 `seaborn` 基础绘图：折线图、柱状图、散点图、箱线图、热力图（Heatmap）。
* **Day 6–7（认识 C 题）**：
  * 用 2026 C 入门；2024、2025 的题面和 O 奖论文留到两场模考对应阶段再读，避免提前看到解法。
  * 通读 1 篇 O 奖论文，不求看懂所有数学公式，重点搞清楚：**一份 F/O 奖论文由哪几部分组成？Summary 长什么样？**

### 2. 本周学习资料
* **Python & Pandas 速成**：
  * Kaggle Learn（免费交互式，英文极友好）：[Python](https://www.kaggle.com/learn/python)、[Pandas](https://www.kaggle.com/learn/pandas)、[Data Visualization](https://www.kaggle.com/learn/data-visualization)
  * 中文视频补充：B 站搜索“莫烦 Python Pandas / Matplotlib”或“菜鸟教程 Pandas”。
* **LaTeX 排版入门**：
  * Overleaf 官方 30 分钟教程：[Learn LaTeX in 30 minutes](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes)
  * 美赛模板：在 Overleaf 模板库搜索 `MCM/ICM` 或在 GitHub 搜索 `mcmthesis`。
* **真题与 O 奖论文**：
  * COMAP 官方往年优秀论文展示页（可查看每年 O 奖名单与部分公开论文）：[COMAP MCM/ICM Past Problems](https://www.comap.com/contests/mcm-icm)

### 3. 本周验收标准
* [ ] 能独立用 `pandas` 读入一个陌生 `.csv` 文件，输出缺失率统计、描述性统计，并画出 3 张清晰的 EDA 图表（导出为 `.pdf`）。
* [ ] Overleaf 能正常编译 `mcmthesis` 并插入本地 `.pdf` 图片。

---

## 第 2 周（12.22 – 12.28）：探索性数据分析（EDA）、特征工程与经典统计模型

**本周目标**：学会从脏数据中“挖出规律”，掌握 C 题最常用的评价模型与统计检验。

### 1. 本周要干什么
* **Day 1–2（数据清洗与特征工程）**：
  * 掌握异常值检测（IQR 四分位距、Z-score、孤立森林 `IsolationForest`）与缺失值进阶插补（KNN / MICE 多重插补）。
  * 练习**特征构造**：比率特征、滑动窗口统计（移动平均/标准差）、滞后特征（Lag）、离散化分箱、One-Hot 与目标编码。
* **Day 3–4（统计检验与评价类模型）**：
  * 掌握描述性统计之外的“硬证据”：正态性检验、Spearman/Pearson 相关性、Mann-Whitney U 检验 / 卡方检验（用来证明“两组差异显著”）。
  * 掌握 **熵权法（EWM）+ TOPSIS**、**PCA 主成分分析**、**K-Means 聚类**（C 题常用来给对象评分、分级或分群）。
* **Day 5–7（O 奖论文精读 #1）**：
  * 优先精读 2026 C 的优秀论文（如能获取），看数据口径、EDA 和特征表；2024/2025 论文留到交卷后再读。
  * 在 `notes/` 中整理一份《C 题常用绘图风格与配色清单》。

### 2. 本周学习资料
* **特征工程与机器学习基础**：
  * Kaggle Learn：[Feature Engineering](https://www.kaggle.com/learn/feature-engineering)、[Data Cleaning](https://www.kaggle.com/learn/data-cleaning)
  * Scikit-learn 官方用户指南（预处理与聚类）：[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
* **数学建模经典教材（挑评价、聚类、统计章节看）**：
  * 司守奎《数学建模算法与应用》（重点看第 10 章多元分析、第 14 章综合评价方法）。
  * 姜启源《数学模型》（建立建模思维与假设意识）。

### 3. 本周验收标准
* [ ] 找一个 Kaggle 表格数据集（如泰坦尼克或房价数据），写出完整的清洗 + 5 个新特征构造 + 相关性热力图 + PCA/K-Means 分群分析脚本。

---

## 第 3 周（12.29 – 01.04）：核心预测算法、可解释性（SHAP）与灵敏度分析

**本周目标**：掌握 C 题主力预测模型（树模型 + 时序），学会用 SHAP 讲故事，掌握 F 奖必备的验证与灵敏度分析。

### 1. 本周要干什么
* **Day 1–3（表格预测主力模型）**：
  * 学习 **线性回归 / 岭回归 / Lasso**（作为 Baseline 基准模型）。
  * 重点攻克 **LightGBM / XGBoost / 随机森林**：理解训练集/验证集切分、K 折交叉验证（K-Fold CV）、常用评价指标（RMSE、MAE、MAPE、R²、AUC、F1-score）。
* **Day 4–5（时间序列与状态模型入门）**：
  * 学习时间序列基本概念：平稳性（ADF 检验）、趋势与季节性分解（STL）、**ARIMA / Prophet**，以及**防止时间序列数据泄漏**的滚动切分验证（`TimeSeriesSplit`）。
  * 了解 **马尔可夫链（Markov Chain）** 与 **逻辑回归/生存分析**（C 题常用于刻画状态转移或事件概率）。
* **Day 6–7（冲 F 核心：SHAP 可解释性 + 灵敏度分析）**：
  * 跑通 `shap` 库，学会画 **SHAP Summary Plot（蜂群图）** 和 **Dependence Plot（依赖图）**，并用英文写出“某个特征如何正向/负向影响结果”。
  * 跑通模板 `templates/eda_and_baseline.py`，学会做**噪声扰动实验**（给输入加 ±5%/±10% 噪声看误差变化）和**消融实验（Ablation Study）**。

### 2. 本周学习资料
* **机器学习与树模型**：
  * Kaggle Learn：[Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning)、[Intermediate Machine Learning](https://www.kaggle.com/learn/intermediate-machine-learning)
  * LightGBM 官方文档：[LightGBM Docs](https://lightgbm.readthedocs.io/)
* **可解释性（SHAP）**：
  * SHAP 官方教程与示例图：[SHAP Documentation](https://shap.readthedocs.io/en/latest/)
  * 理论参考（免费在线电子书）：Christoph Molnar《[Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/)》
* **时间序列**：
  * Kaggle Learn：[Time Series](https://www.kaggle.com/learn/time-series)

### 3. 本周验收标准
* [ ] 能独立跑通 `Baseline（线性/逻辑回归） → LightGBM → 与数据结构匹配的验证（时间、分组或独立样本切分） → 消融实验对比表 → SHAP 可解释性图 → 噪声灵敏度曲线` 全流程。

---

## 第 4 周（01.05 – 01.11）：第一场全真模拟（2024 年 C 题）+ 英文写作攻坚

**本周目标**：用一道真实赛题检验前 3 周所学，暴露所有短板；专项攻克英文学术写作与 Summary。

### 1. 本周要干什么
* **Day 1–3（全真模拟 #1：建议选 2024 MCM Problem C — Momentum in Tennis）**：
  * 严格不看解析，3 人分工在 60–72 小时内完成：破题 → 数据清洗 → 构造动量指标 → 建模预测与检验 → 写出一份完整的英文 PDF（哪怕只有 16–20 页）。
* **Day 4–5（模拟复盘与对照 O 奖论文）**：
  * 模拟结束后，立刻找 2024 年 C 题的 2–3 篇 O 奖论文对比：
    * 我们漏掉了哪些关键特征或数据细节？
    * 我们的图表和人家差距在哪里？（字号、配色、信息密度）
    * 我们的模型之间有没有形成“递进关系”？
* **Day 6–7（英文论文写作与流程图专项）**：
  * 论文手专项练习：用 **Draw.io / Visio / Excalidraw** 画一张清晰的“Model Framework（总技术路线图）”。
  * 总结美赛常用英文学术句式（假设论证、模型优缺点、灵敏度分析描述），并在 `notes/` 建好句型库。

### 2. 本周学习资料
* **英文学术写作**：
  * 曼彻斯特大学学术短语库（强烈推荐，写论文查句式神器）：[Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/)
  * 流程图工具：[draw.io (app.diagrams.net)](https://app.diagrams.net/)
* **科研配色与图表规范**：
  * Python `seaborn` 调色盘指南 / Scientific Color Maps（如 `viridis`, `RdBu_r`, `Set2`）。

### 3. 本周验收标准
* [ ] `simulations/sim1_2024C/` 中产出完整代码、高清图表和第一版完整英文 PDF。
* [ ] 团队列出一份不少于 5 条的《模拟 #1 问题清单与改进方案》。

---

## 第 5 周（01.12 – 01.18）：高阶耦合技巧 + 第二场全真模拟（2025 年 C 题）

**本周目标**：从“能做完”升级到“冲 F 奖水准”，把消融实验、多维度灵敏度分析和 Summary 打磨到极致。

### 1. 本周要干什么
* **Day 1–2（冲 F 高阶技巧补强）**：
  * 补充学习 **分位数回归 / Bootstrap 置信区间**（让预测不再只是一个孤零零的点，而是有上下界的区间）。
  * 补充学习 **多模型融合（Stacking / 加权融合）** 或 **因果/归因思路（Granger 因果 / DID）**，作为应对复杂 C 题的备用武器。
* **Day 3–5（全真模拟 #2：建议选 2025 MCM Problem C）**：
  * 这次严格卡时间：**前 4 小时必须定下全部问题拆解方案**，最后 **12 小时必须停止写新代码**，专心改图、写 Memo、打磨 Summary。
* **Day 6–7（Summary 专项精修）**：
  * 3 个人一起逐字逐句修改模拟 #2 的 **Summary Sheet（一页纸摘要）**，确保做到：
    1. 每一问都有明确的**方法名 + 具体量化数字结论**；
    2. 逻辑流畅、无语法错误、排版紧凑美观（刚好占满第 1 页）。

### 2. 本周学习资料
* **不确定性与统计进阶**：
  * `statsmodels` 官方文档（分位数回归、OLS 诊断、时间序列检验）：[statsmodels Docs](https://www.statsmodels.org/)
* **超参数调优（可选提分）**：
  * `optuna` 官方快速入门：[Optuna](https://optuna.org/)

### 3. 本周验收标准
* [ ] `simulations/sim2_2025C/` 产出可重跑的英文 PDF，包含基线对比、与题目相关的验证或灵敏度分析，以及一页有量化结果的 Summary；不硬凑页数或 SHAP 图。

---

## 第 6 周（01.19 – 01.25）：查漏补缺、代码封装与标准工作流固化

**本周目标**：把前 5 周踩过的坑全部固化成标准流程，确保赛场上“拿来即用、零失误”。

### 1. 本周要干什么
* **Day 1–3（资产库整理与代码重构）**：
  * 把两次模拟中最好用的代码（数据清洗、EDA 组图、熵权 TOPSIS、LightGBM+SHAP、灵敏度扰动、带置信区间的折线图）整理到 `templates/`，做到改个文件路径和列名就能跑。
  * 检查大数据集读取方案（若数据超过 50 万行，提前测试 `polars` 或 `pandas` 指定 `dtype` 读取）。
* **Day 4–5（LaTeX 模板与应急预案）**：
  * 在 Overleaf 提前建好 2027 正式比赛项目，把封面、Summary 框架、常用三线表代码、多图并排（`subfigure`）代码提前放好。
  * 整理常用权威数据源书签（World Bank、UN Data、Kaggle、Our World in Data、Google Dataset Search）。
* **Day 6–7（规则与 AI 合规确认）**：
  * 通读 COMAP 2027 官方 **Contest Rules & AI Use Policy**，核对主报告最多 25 页、控制号格式、AI 使用报告及提交要求；具体参见[练习册赛前清单](./STUDY_GUIDE.md)。

---

## 赛前最后 3 天（01.26 – 01.28）：状态调整与硬件检查

* **01.26**：停止高强度刷题，通读一遍自己的 `templates/` 和 `notes/` 句型库，做到心中有数。
* **01.27**：检查电脑电量、网络、Overleaf 账号、Python 环境（勿在赛前最后一天升级核心库导致依赖冲突！）。
* **01.28**：**提前休息！** 北京时间 **1 月 29 日早上 06:00** 放题，保持饱满精力迎接 4 天高强度作战。
