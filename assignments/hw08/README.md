# HW08：线性模型、LDA 与 Logistic 回归

## 本次任务

LDA 和 Logistic 回归都能输出概率并形成线性分类边界。它们的建模对象、概率来源、假设、参数数量和估计目标有什么不同？请用同一份心脏病教学数据完成比较，依据模型假设、概率质量和错误代价说明选择理由。

第一次课堂约 45 分钟理解模型，课后约 60–90 分钟运行开发实验，第二次课堂约 45 分钟讨论固定方案、最终测试与结论。截止时间以课程群通知为准；往次作业继续单独补交。

## 学习材料

- [学生工作单](resources/student-worksheet.md)：九项任务与五道概念短答；
- [实验 Notebook](resources/notebooks/linear-models-lab.ipynb)：学生版无输出，测试默认关闭；
- [报告模板](TEMPLATE.md)：身份、结果索引、参数表、结论与退出卡；
- [课堂 PPT](resources/slides/linear-models-pbl-intro.pptx)：模型原理和问题引入；
- [数据说明](resources/data/README.md) / [heart.csv](resources/data/heart.csv)；
- [环境依赖](resources/requirements.txt) / [实验辅助函数](resources/scripts/lab_utils.py)。

以本次作业说明和数据实际审计为准。上游个别文字将数据称为“Statlog、无缺失”，与文件不符：本文件是四中心来源的 270 条教学记录，存在缺失，不能据行数相同就称为原版 Statlog。公开材料不包含教师参考和预填答案。

## 需要完成的内容

1. **对象—参数—目标对照**：说明 Logistic 直接建模 P(Y|X)，LDA 建模 P(X|Y) 与先验后经 Bayes 得到 posterior；画出两条概率来源流程。
2. **线性评分与边界**：解释 z=β₀+xᵀβ、sigmoid、logit，以及 LDA 共享协方差为何使二次项抵消；说明只改阈值时哪些量改变、哪些不变。
3. **参数量与估计目标**：记录实际 one-hot 后维度 q、参照水平，计算 Logistic 的 q+1 和二类 LDA 的 2q+q(q+1)/2+1；说明协方差参数随维度平方增长。Logistic 理论基础是条件似然/交叉熵，本实现还加 L2 惩罚，参数个数不等于有效自由度。
4. **数据与无泄漏流程（A）**：记录缺失、变量类型、结局与划分，排除 ID、site、num 和目标等审计字段；所有预处理在训练折内拟合。
5. **开发比较与代价阈值（B）**：对比 prevalence baseline、Gaussian NB、LDA、Logistic 的 ROC-AUC、AP、Brier、log loss、混淆矩阵及 5×FN+FP；比较校准表/图，说明模型选择理由，再按预定规则选阈值。
6. **解释稳定性与假设压力（C）**：解释至少一个 OR 的单位、参照和“其他变量固定”条件；比较近重复年龄变量前后的预测及系数 bootstrap；查看 LDA 的连续变量偏态、协方差差异与年龄非线性变换后的预测证据。
7. **固定方案和内部测试（D）**：先提交模型、预处理、参数、CV、阈值、代价与指标，再打开测试；报告测试结果与固定模型的条件 bootstrap 区间，不根据 test 修改选择。
8. **CERB、短答与退出卡**：用“主张—证据—推理—边界”写 4–6 段，并完成工作单末尾五道概念题。退出卡写“我原先如何选择模型、现在依据哪项证据修正、还缺什么关键证据”。

可以直接在工作单、README 或同一报告回答，不重复写两份。不要求从零编程，辅助函数与所需实验均已提供。不要仅用最高 AUC 或最低代价代替假设和研究目标的讨论，也不要求证明某模型在所有条件下更好。

## 本次固定协议

| 项目 | 规则 |
|---|---|
| 数据 | 270 条，阳性 120、阴性 150；13 个混合类型输入 |
| 开发/测试 | 分层 80%/20%，random_state=2026，216/54；不自行重划分 |
| 数值变量 | age、trestbps、chol、thalach、oldpeak；训练折内中位数插补、标准化 |
| 分类变量 | 其余 8 项；训练折内众数插补、drop=first 参照编码；未知水平忽略 |
| 开发评价 | 5 折、种子 2026/2027/2028 共三次；各行的三次 OOF 概率取平均 |
| 模型 | Logistic：L2、C=1、max_iter=3000；LDA：svd；Gaussian NB；每折训练比例 baseline |
| 阈值 | 在所选模型的 development OOF 概率上，从 0.1–0.9（步长0.1）最小化 5×FN+FP，并列取较小值 |
| 系数稳定性 | development 按类 bootstrap 100 次，固定预处理单位，重拟合 Logistic 系数 |
| 测试区间 | 固定模型和阈值，按测试类别分层重采样 1,000 次，种子2026，2.5%–97.5%分位 |

每行的 OOF 预测只来自未训练该行的模型；插补、编码和缩放随训练折拟合。三次重复不等于新增样本，开发选择后的分数存在选择乐观性。AP 指 average precision，不是梯形积分 PR-AUC；Brier/log loss 和校准表共同描述概率表现，单个分数不能证明临床校准良好。

系数区间用于描述稳定性，固定了 development 预处理和类数，未覆盖预处理及模型选择的不确定性；测试区间也只是在固定模型、固定类数条件下的内部范围。不能把它们解释为跨医院性能保证。参照编码避免全套 dummy 与截距的冗余，但仍需关注数据降秩和小样本估计。

## 运行方式

建议 Python 3.11–3.13。从仓库根目录运行：

```bash
python3 -m venv .venv-hw08
source .venv-hw08/bin/activate
python -m pip install -r assignments/hw08/resources/requirements.txt
```

Windows PowerShell 前两步改为 `python -m venv .venv-hw08` 和 `.venv-hw08\Scripts\Activate.ps1`。

在 VS Code 安装 Python/Jupyter 扩展，选择对应环境作为内核。将公共 Notebook 复制到个人提交目录，在个人副本运行，保留代码与实际输出。路径已适配仓库内任意子目录；辅助函数保持公共路径，不必复制数据或脚本。

运行文件位于根目录 `.tmp/linear-models/student-results/session-01/`，不整包提交。重复运行保留相同固定方案；方案改变会停止。如果确需在查看测试前修订，保留旧记录，在报告和 PR 说明原因并提交新版本；不要看完 test 再另开 RUN_ID 挑选结果。

## 测试前固定与 Git 提交

HW08 的 CSV 自带标签，测试是程序性的留出，不是技术隔离或教师另行释放。请先完成 A–C 和固定单元格，把生成的 `frozen-protocol.json` 原样复制到个人目录，创建 PR 提交，然后再把个人 Notebook 顶部 `OPEN_LOCKED_TEST` 改为 True、从头运行 D。最终模型必须跟随固定的模型名称，不以解释系数用的 Logistic 模型替换其他候选。

首次 Commit/PR 是核对固定时间的依据；测试后只补充评价和结论，在同一 PR 更新，不修改阈值、特征或模型。若提前接触测试结果，如实记录，不能再称为未参与选择的首次评价。

```text
submissions/hw08/学号-姓名/
├── README.md                 # 身份、报告/工作单及文件索引
├── 分析.ipynb                 # 个人副本，保留实际代码输出
├── frozen-protocol.json       # 首次打开 test 前导出的正式方案
└── figures/                   # 正文引用的图，可选独立存图
```

报告可整合进 README，也接受 Word/PDF；个人 Notebook 可由包含代码、输出和图的 HTML/PDF 分析报告替代。正式方案、个人报告和引用图正常提交，缓存、批量明细、数据副本、环境、压缩包和教师材料不提交。记录环境版本、修改、AI 使用与亲自核查的内容。

先妥善保存当前工作，再从最新 main 建立新分支：

```bash
git switch main
git pull origin main
git switch -c hw08/学号-姓名
git add submissions/hw08/学号-姓名/
git commit -m "提交姓名的 HW08 开发分析与固定方案"
git push -u origin hw08/学号-姓名
```

PR 标题：`HW08 线性模型 - 学号 - 姓名`；base：`main`。首次 PR 后继续在同一分支补充 D 输出和最终报告。往次作业分别补交；已合并的旧 PR 需补充时，从最新 main 建对应作业的补充分支和 PR。

## 评价要点（100 分）

| 维度 | 分值 | 重点 |
|---|---:|---|
| 建模对象、假设与目标 | 30 | 两种概率来源、目标函数、模型选择条件 |
| 参数量与边界推理 | 20 | 编码维度、均值/协方差/系数计数、线性边界 |
| 无泄漏实验 | 15 | 折内预处理、正确 baseline、固定方案和测试流程 |
| 概率与阈值评价 | 15 | 区分、概率误差/校准、FN/FP 与代价 |
| 系数稳定与 CERB 边界 | 20 | OR 条件、近重复/假设压力、内部区间与因果边界 |

初始预想可以修正，不按模型排名或分数高低评分；看方法、计算与解释是否对应，结论有没有超出证据。
