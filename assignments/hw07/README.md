# HW07：机器学习基础与朴素贝叶斯

## 本次要完成什么

给定六项症状，怎样从数据学到疾病预测模型，又怎样判断预测得好不好？本次完成学生工作单的七项核心任务，保留自己的计算和实验输出，并为未学过机器学习的同学写一页综合说明或画带解释的流程图。

不要求从零编程。第一次课堂约 45 分钟完成任务 1–3，课间约 60–90 分钟完成手算和开发实验，第二次课堂约 45 分钟讨论评价、测试及综合说明。截止时间以课程群通知为准，往次作业可继续单独补交。

## 材料入口

- [新版学生工作单](resources/student-worksheet.md)：完整题目、手算表与记录要求；
- [实验 Notebook](resources/notebooks/naive-bayes-lab.ipynb)：默认关闭测试，配合辅助函数运行；
- [数据说明](resources/data/README.md)：字段、固定划分、来源和许可；
- [新版实验导入 PPT](resources/slides/naive-bayes-experiment-intro.pptx)：本次配套课件；
- [报告模板](TEMPLATE.md)：个人 README 模板，避免漏掉关键内容；
- [环境依赖](resources/requirements.txt) / [辅助函数](resources/scripts/lab_utils.py)。

只使用本目录提供的新版材料。旧版 DOCX/PPT、教师参考、原始 ZIP、划分清单和测试标签不随本次公开发布。

## 七项核心任务

| 任务 | 要做的事情 | 对应实验 |
|---|---|---|
| 1 数据模型 | 先提出一种预测办法，说明 sample、feature、label，区分概率 p 与类别 ŷ | A |
| 2 训练、预测和泛化 | 用工作单的 8 条教学记录估计频率，加入一条记录后重算，说明参数何时变化 | 手算 |
| 3 数据划分 | 区分 train 估参、validation 作选择、test 最终评价；检查 ID 与输入组合 | A |
| 4 Bayes 与 NB | 单症状 Bayes、六症状手算，解释先验/似然/后验、补概率、平滑与条件独立；比较复制症状 | A2、C |
| 5 损失函数 | 手算 log loss，解释“自信地犯错”，比较 NB 和 prior-only 的训练/验证结果 | B |
| 6 分类评价 | 手算混淆矩阵和指标，改变阈值，按预定规则在 validation 选阈值 | B |
| 7 accuracy 的局限 | 不平衡例子、可靠性表、固定方案后的留出评价、一页综合说明 | C、释放后 D |

初始预测允许答错，请保留原想法并解释观察后的修正。手算教学数据与实际 UCI 数据分开，不能合并训练。ROC-AUC/AP、详细依赖统计、Wilson 区间、输入翻转压力实验以及 nephritis 换标签为选做，不做不影响核心满分。

## 数据与固定模型

本课使用 UCI Acute Inflammations 的 120 条**专家构造记录**，不是独立临床患者队列。主标签为 `bladder_inflammation`（膀胱炎 0/1）。

- 六个输入依次是 `fever_ge_38`、`nausea`、`lumbar_pain`、`urine_pushing`、`micturition_pain`、`burning_urethra`；体温 ≥38°C 编码为发热。
- 不能输入 `sample_id`、原始 `temperature_c` 或任一疾病标签；`nephritis` 只是选做任务的另一标签。
- 固定划分 train / validation / test = 72 / 24 / 24，两步分层、`random_state=7`，不能自行重划分。
- 主模型 `BernoulliNB(alpha=1, binarize=None)`，始终只用原 72 条 train 估参，不合并 validation 重训。
- 固定手算输入为 `(0,0,0,1,1,1)`；为 0 的特征也需使用补概率。
- 验证阈值网格为 `0.05/0.1/0.2/0.3/0.5/0.7/0.8/0.9/0.95`；先满足 sensitivity≥0.90，再最大化 specificity，并列取最接近 0.5 者，仍并列取较小者。无可行值则停止并报告。这是教学规则，不是临床标准。

不同 ID 不代表新的症状模式，更不等于跨医院泛化。不要把内部测试的成绩解释为临床有效性。

## 两阶段提交：先固定方案，再评价测试

**阶段一（现在可完成）**

1. 完成任务 1–6，以及任务 7.1、7.2 和综合说明初稿。运行 A、A2、B、C，测试开关保持 False。
2. 运行“冻结记录”单元格，在报告任务 7.3 写明目标、六输入、α、训练 ID 文件、验证选择规则和最终阈值；Notebook 会生成 `frozen-protocol.json`，其中包含时间与训练 ID。
3. 把该文件原样复制到个人提交目录，连同工作单和开发输出创建 PR。该次 Commit 是教师核对固定方案的依据；不能看完 test 再改称“预先固定”。

**阶段二（教师释放标签后）**

教师审核固定方案后另行提供标签及使用通知。将收到的 `locked-test-labels.csv` 仅保存在本地 `assignments/hw07/resources/data/teacher/`，不要提交到共享仓库。然后在自己的 Notebook 中将 `FREEZE_CONFIRMED` 和 `OPEN_LOCKED_TEST` 设为 True，从头运行至 D，保留原模型与阈值，完成任务 7.3 并更新综合说明，在原分支和同一 PR 继续提交。

当前测试标签尚未随材料释放。任务 7.3 测试结果填“待教师释放标签”，先提交阶段一即可；不要为补齐表格猜测结果，也不要从公开原始数据反查标签。若已提前接触测试标签或相关结果，请如实说明其用途和评价限制。开关是学习流程提示，不是技术访问控制。

选做 nephritis 迁移保持原 ID 划分，仍需单独固定方案并获准后打开迁移测试开关，换标签不等于外部验证。

## 运行方法

建议 Python 3.11–3.13。从仓库根目录执行：

```bash
python3 -m venv .venv-hw07
source .venv-hw07/bin/activate
python -m pip install -r assignments/hw07/resources/requirements.txt
```

Windows PowerShell 前两步改为 `python -m venv .venv-hw07` 和 `.venv-hw07\Scripts\Activate.ps1`。

在 VS Code 的 Python/Jupyter 界面选择该环境作为内核。将公共 Notebook 复制到自己的提交目录，例如 `submissions/hw07/学号-姓名/分析.ipynb`，在个人副本运行并保存核心输出；公共 Notebook 不修改。路径已适配本仓库，从仓库内部启动内核即可找到数据和辅助函数。数据已提供，无需联网下载或运行教师脚本。

运行明细写入仓库根目录 `.tmp/naive-bayes/student-results/`，不整包上传。重复运行冻结单元格会保留相同方案；如果本地已有不同方案则停止。若确需在看 test 前修订，保留旧方案和首次提交记录，在报告说明理由并重新提交教师审核，不以覆盖旧文件掩盖变更。

## 提交格式

```text
submissions/hw07/学号-姓名/
├── README.md                 # 身份、文件索引、阶段及运行/AI记录
├── 工作单.md                  # 完整七项回答，也接受 Word/PDF
├── 分析.ipynb                 # 个人副本，保留核心实际输出
├── 综合说明.md                # 一页说明或带解释的流程图
└── frozen-protocol.json       # 查看测试前固定方案的原样副本
```

可将工作单和综合说明整合到 README 或同一报告，避免重复写；Notebook 可由保留代码、实际输出的 HTML/PDF 分析报告替代。阶段一的 D 关闭提示是正常现象，阶段二再补评价结果。复制症状、阈值和概率输出要能核查，不只贴最终分数。

正式报告、个人 Notebook、固定方案和引用图正常提交；缓存、批量模拟明细、原始数据副本、环境、压缩包和教师标签不提交。记录 Python/NumPy/pandas/scikit-learn 版本、参数改动与 AI 使用及亲自核查的内容。

## Git 提交流程

先妥善保存现有工作，从最新 main 建立新分支：

```bash
git switch main
git pull origin main
git switch -c hw07/学号-姓名
```

只提交自己的目录：

```bash
git add submissions/hw07/学号-姓名/
git commit -m "提交姓名的 HW07 工作单与固定方案"
git push -u origin hw07/学号-姓名
```

PR 的 base 为 `main`，标题为 `HW07 朴素贝叶斯 - 学号 - 姓名`。创建 PR 即记录本次提交；释放标签后在同一 PR 更新，不重复新建。往次作业继续在各自分支和 PR 补交；已合并的旧 PR 需补充时，从最新 main 建立对应作业的补充分支和 PR。

## 评价要点（100 分）

| 维度 | 分值 | 关键证据 |
|---|---:|---|
| 模型与训练/预测/泛化 | 20 | 输入输出、频率估参、参数更新与固定预测的区别 |
| 数据划分 | 15 | 估参、选择、最终评价职责正确，方案在测试前固定 |
| Bayes 计算与假设 | 25 | 单症状和六输入计算、补概率、先验、归一化、条件独立和平滑 |
| 损失函数 | 15 | log loss 手算、平均损失、自信错误与类别正确的区别 |
| 分类评价与 accuracy 局限 | 25 | 混淆矩阵、指标分母、阈值、不平衡、概率质量及综合说明 |

看计算、解释及知识之间的联系，不以准确率高低或选做数量排名。初始预想答错不扣分；只抄数值而不能解释，不能得到相应项满分。测试未释放阶段不因 D 尚未运行扣分，释放后的补充安排以群通知为准。
