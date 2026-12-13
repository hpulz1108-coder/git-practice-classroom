# HW07：机器学习基础与朴素贝叶斯

- 姓名：郑瑶
- 学号：24520222202960
- GitHub 用户名：zy7395
- 完成日期：2026 年 12 月 13 日（北京时间，阶段一材料整理；测试评价待释放后补充）
- 提交阶段：开发与固定方案

## 文件索引

- 七项工作单回答位置：[工作单.md](工作单.md)，任务 1—7；7.3 测试结果标注待释放。
- 个人 Notebook 或含代码和输出的分析报告：[分析.ipynb](分析.ipynb)，已保留 A、A2、B、C 和冻结记录的实际代码与输出；D、选做 E 未运行。
- 一页综合说明或流程图位置：[综合说明.md](综合说明.md)，采用文字说明形式，包含七个知识点、计算与观察、学习反思。
- 固定方案：`frozen-protocol.json`（[查看正式文件](frozen-protocol.json)）
- 额外引用图或选做内容（如有）：无另行提交的附件；正式图表保存在个人 Notebook 输出中，选做拓展未完成。

可以在本文件继续回答工作单，无需重复写一份。题目与手算表见公共学生工作单；请保留计算过程，不仅填写下列简表。

## 核心学习记录

| 任务 | 我的计算/输出位置 | 我能用自己的话解释的内容 |
|---|---|---|
| 1 数据模型：输入、参数、概率、类别 | 工作单 1.1—1.2；Notebook A | 六项输入、膀胱炎标签；方法与数据估计参数的区别；p、threshold、ŷ 与真实 y 的区别 |
| 2 训练、固定预测、泛化 | 工作单 2.1—2.2 | 单症状概率 1/3、4/5；加入带标签记录重估后为 4/6；预测和评价不自动改变参数 |
| 3 train/validation/test 分工、ID/模式 | 工作单 3.1—3.2；Notebook A | train 估参、validation 选择、test 最终评价；新 ID 不等于未见组合或跨医院泛化 |
| 4 Bayes 手算、平滑、补概率、复制症状 | 工作单 4.1—4.4；Notebook A2、C | 单症状与六症状 Bayes、prior 和归一化、平滑与补概率；条件独立及复制症状的影响 |
| 5 log loss 手算、NB 与 baseline 比较 | 工作单 5.1—5.2；Notebook B | 单条与平均 log loss、自信错误；Accuracy 相同而损失不同；本次 NB 用计数估参 |
| 6 混淆矩阵、指标分母、验证阈值选择 | 工作单 6.1—6.3；Notebook B | TP/FN/FP/TN、各指标分母、F1、改变 threshold 的取舍与预定选择规则 |
| 7 不平衡、概率可靠性、留出评价 | 工作单 7.1—7.4；Notebook C、冻结记录 | 99% Accuracy 可漏掉全部 positive；可靠性表比较平均概率与观察比例；固定方案后的测试流程及限制 |

## 关键实际结果索引

- train / validation 样本数、类别数及模式重叠：见工作单 3.2、Notebook A。train 72 条（negative 37、positive 35），validation 24 条（两类各 12）；ID 不重叠，各有 9 种六输入组合，validation 全部 24 条记录的组合曾在 train 出现。
- 六输入手算的先验、类内计数、似然、类别权重与后验：见工作单 4.3、Notebook A2。输入依次为 (0,0,0,1,1,1)，π₀=37/72、π₁=35/72；按六输入顺序，类内 count_one 分别为 (25,5,30,13,5,13)、(13,13,13,35,28,17)。α=1 平滑并对输入 0 取补概率后，两类 likelihood 分别为 (13/39)×(33/39)×(8/39)×(14/39)×(6/39)×(14/39)、(23/37)×(23/37)×(23/37)×(36/37)×(29/37)×(18/37)；乘 prior 得 w₀≈0.0005894353612、w₁≈0.0433193284405，p=w₁/(w₀+w₁)≈0.9865759062618。
- 手算后验与程序结果的差异及核查：手算约 0.9865759062618，A2 辅助函数为 0.9865759062601743，scikit-learn 为 0.9865759062601746；手算与模型差约 1.6×10⁻¹²，属于舍入和浮点差异，threshold 0.5 时均预测 positive。
- 原输入与额外复制五次腰痛的同一记录概率对照：见工作单 4.4、Notebook C。A094 的真实标签为 1，原 p=0.874262，额外复制五次腰痛后 p=0.145263；threshold 0.5 时由正确 positive 变为错误 negative。副本未增加新信息，却重复计入了腰痛的类内 likelihood。
- 工作单教学例子的 log loss 计算：见工作单 5.1。模型 A、B 均分类正确，平均 log loss 分别为 −ln(0.6)≈0.5108、−ln(0.9)≈0.1054；真实 negative 时，p=0.6、0.99 的损失分别为 −ln(0.4)≈0.9163、−ln(0.01)≈4.6052，自信错误受更大惩罚。
- NB train / NB validation / prior-only validation 的 accuracy、log loss：见工作单 5.2、Notebook B，依次为 (1.0, 0.098840)、(1.0, 0.087214)、(0.5, 0.693533)，accuracy 使用 threshold 0.5；两部分 NB 评价使用同一 train 模型，未用 validation 重训。
- validation 的 NB 与 prior-only 混淆矩阵及指标：见工作单 6.3、Notebook B。按 [[TN,FP],[FN,TP]]，NB 为 [[12,0],[0,12]]，Accuracy、Sensitivity、Specificity、Precision、F1 均为 1；prior-only 为 [[12,0],[12,0]]，五项指标依次为 0.5、0、1、未定义、0。prior-only 未预测任何 positive，Precision 分母为 0。
- 0.1 / 0.5 / 0.9 阈值的漏诊、误报变化：见工作单 6.3、Notebook B。validation 的 (FN,FP) 依次为 (0,5)、(0,0)、(2,0)；Sensitivity 依次为 1、1、10/12，Specificity 依次为 7/12、1、1；提高 threshold 不改变概率，但可能增加 FN、减少 FP。
- 可靠性表任选非空箱的 n、平均概率与观察比例：见工作单 7.2、Notebook C。(0.6,0.8] 组 n=1，平均预测阳性概率为 0.685429，观察阳性比例为 1；观察比例依据真实标签，不是 Accuracy，单条记录不足以保证未来同区间全部为阳性。
- accuracy=99% 的不平衡例子，阳性检出情况与解释：见工作单 7.1。990 条 negative、10 条 positive 全判 negative，TP=0、FN=10、FP=0、TN=990；Accuracy=0.99、Sensitivity=0、Specificity=1、Precision 未定义，检出的 positive 为 0，高 Accuracy 掩盖了全部漏诊。

## 固定方案（先提交，再打开测试）

- 主目标：bladder_inflammation，膀胱炎 0/1。
- 六输入清单：按顺序为 fever_ge_38、nausea、lumbar_pain、urine_pushing、micturition_pain、burning_urethra；不使用 sample_id、原始 temperature_c 或任一疾病标签。
- 平滑 α、发热定义：BernoulliNB(alpha=1, binarize=None)，α=1；temperature_c≥38℃ 时 fever_ge_38=1。
- 训练 ID 来源（正式 JSON 内包含完整列表）：[train.csv](../../../assignments/hw07/resources/data/student/train.csv) 的原 72 条 train；[frozen-protocol.json](frozen-protocol.json) 的 training_ids 保存 72 个唯一 ID，与 train 对应。
- 验证阈值网格与选择规则：0.05、0.1、0.2、0.3、0.5、0.7、0.8、0.9、0.95；先满足 validation Sensitivity≥0.90，再最大化 Specificity；并列取最接近 0.5，仍并列取较小值，无可行值则停止并报告。
- 选中阈值及 validation 证据：0.5；0.2、0.3、0.5、0.7、0.8 均满足 Sensitivity 要求且 Specificity=1，按并列规则选 0.5。
- 是否合并 train 与 validation 重训：否，refit_train_plus_validation=false，保留原 72 条 train 模型；复制腰痛实验不替代主模型。
- 固定方案生成时间（含时区）：2026-12-11T17:08:10.223508+00:00（UTC），即北京时间 2026 年 12 月 12 日 01:08:10.223508（UTC+8）；个人 JSON 与生成源文件原样一致，生成时间不等于提交时间。
- 阶段一 Commit / PR：于2026-12-13提交；固定方案首次提交 commit：`2812828`；[阶段一 PR #77](https://github.com/hpulz1108-coder/git-practice-classroom/pull/77)；当前分支为 hw07/24520222202960-郑瑶。
- 是否在固定前接触过测试标签或结果；如有请说明：本次已记录的学习和实验未使用 test 标签或结果；个人 Notebook 的 D 未运行，FREEZE_CONFIRMED、OPEN_LOCKED_TEST 均为 False。
- 如有方案变更：改动、原因、时间与是否接触过 test：当前材料与固定方案一致，本次整理未修改模型或阈值，未依据 test 改动方案。

## 测试评价（教师释放前写“待释放”，不编造数值）

- 教师释放及本人获得标签的时间：待释放。
- 是否维持原训练模型与固定阈值：待释放后核对；计划保持原 72 条 train 模型及 threshold 0.5。
- TN / FP / FN / TP，总 n：待释放；test 预设 24 条，实际总 n 待运行 D 核对，不用 validation 数值代填。
- accuracy、sensitivity、specificity 及各自分母：待释放；Accuracy 分母为 test 总 n，Sensitivity 分母为真实 positive 数 TP+FN，Specificity 分母为真实 negative 数 TN+FP。
- test 平均 log loss：待释放；以实际参与损失求平均的记录数为分母。
- 与 validation 相同和不同的结果：待释放，运行 D 后比较。
- test 中输入模式曾在 train 出现的条数：待释放，按流程运行 D 后记录。
- 此次内部评价能支持什么，不能推出什么：实际结果待释放后补充；该评价用于检验固定方案在未参与训练和选择的留出记录上的表现，模式是否未见须结合重叠检查，不能据此证明跨医院泛化、临床有效性或未来永不犯错。

## 一页综合说明或流程图

可写在此处或链接个人目录的正式附件。为初学者串起：输入 → train 统计 π/θ → Bayes 后验 p → 阈值类别 → loss 与分类指标 → validation 选择 → 固定后 test 评价。七项知识各结合一次自己的计算或观察。 正式附件见[综合说明.md](综合说明.md)。

- 我原以为：可以寻找相同或相似症状记录，参考其疾病标签预测新记录。
- 通过哪次计算/实验，现在理解为：通过频率重算、Bayes 手算、log loss 比较及复制腰痛实验说明，现在理解为这只是利用数据的一种方法；参数由训练数据估计，预测使用固定参数，概率、类别和评价指标应分别理解，数据划分与模型假设也会影响结果。
- 一个仍未理解的问题：如果模型用于另一家医院，应怎样收集数据并设计评价，才能可靠检验泛化能力？

## 运行与 AI 使用记录

- Python / NumPy / pandas / scikit-learn 版本：依个人 Notebook 初始化输出，分别为 3.14.7 / 2.5.5 / 2.3.3 / 1.9.1。
- 核心模型或参数是否修改及原因：核心代码沿用公共 Notebook 的六输入 BernoulliNB(alpha=1, binarize=None)，validation 按预定规则选 threshold 0.5；C 的复制模型仅作假设比较。学习中临时增加的辅助单元格已删除，核心代码及 A、A2、B、C、冻结记录输出保留；D、E 未运行。
- 数据来源、专家构造及重复模式的限制如何在报告中说明：见工作单 3.2、7.3 及综合说明。数据来自 Jacek Czerniak 的 UCI Acute Inflammations（DOI 10.24432/C5V59S，CC BY 4.0），课程完成编码和固定划分；120 条为专家构造记录，不是独立临床患者队列，六输入仅 9 种实际组合且跨集合重复，ID 不交叉不代表未见组合或跨医院泛化。
- AI 是否使用、帮助环节：使用 AI 解释概念、核对本人答案和手算、读取并解释已保存实验输出，并整理工作单、综合说明和 README；未将文字整理视为本人从零编写全部程序。
- 亲自核验的一次 Bayes 手算、一次损失和一次分类指标：Bayes 逐项计算平滑、补概率和权重，得 posterior≈0.9865759062618 并与 A2 核对；log loss 计算 0.5108、0.1054 及自信错误的 0.9163、4.6052；教学预测 TP=2、FN=2、FP=1、TN=3，Sensitivity=1/2、Precision=2/3、F1=4/7，并在 threshold 0.3 下重新计数。

## 提交自查

- [x] 已回答工作单核心题，教学手算数据与 UCI 数据没有混用；
- [x] 保留核心代码、实际输出及综合说明，能解释指标分母；
- [x] test 未参与阈值或特征选择，固定方案在测试前提交；
- [x] 测试未释放时已注明等待，未编造结果；
- [ ] 阶段二只补评价，不用 test 调参或合并 validation 重训；
- [x] 只修改个人目录，未上传教师标签和批量缓存。
