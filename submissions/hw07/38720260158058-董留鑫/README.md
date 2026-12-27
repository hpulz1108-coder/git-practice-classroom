# HW07：机器学习基础与朴素贝叶斯

- 姓名：董留鑫
- 学号：38720260158058
- GitHub 用户名：dongliuxin0209
- 完成日期：2026-12-27
- 提交阶段：**阶段一，开发实验与固定方案**。测试标签待教师释放，阶段二评价未执行。

## 文件索引

| 文件 | 内容 |
|---|---|
| [工作单.md](工作单.md) | 七项核心题、教学手算、六症状后验、实际验证表、冻结说明与待释放测试表 |
| [分析.ipynb](分析.ipynb) | 已执行的个人Notebook，保留代码、实际输出和图；测试开关为False |
| [综合说明.md](综合说明.md) | 面向初学者的一页说明，串联七项知识与本次结果 |
| [frozen-protocol.json](frozen-protocol.json) | 固定方案原样副本，含72个训练ID及UTC时间 |

## 核心学习与结果索引

| 任务 | 证据位置 | 主要内容 |
|---|---|---|
| 1 输入、参数、概率与类别 | 工作单1、Notebook A | 六输入，π/θ，p与ŷ的区别 |
| 2 训练、固定预测和泛化 | 工作单2、Notebook手算单元 | 1/3、4/5与新增记录后的4/6 |
| 3 三份数据与模式重叠 | 工作单3、Notebook A | train72、validation24；ID不重叠；24/24验证输入模式曾见于train |
| 4 Bayes、平滑与条件独立 | 工作单4、Notebook A2/C | 后验0.986575906260174；复制腰痛后的概率对照 |
| 5 损失函数 | 工作单5、Notebook手算/B | 教学loss计算；NB与prior-only比较 |
| 6 混淆矩阵和阈值 | 工作单6、Notebook B | 八条手算；完整阈值网格；选中0.5 |
| 7 不平衡、可靠性和留出 | 工作单7、Notebook C/D | 99%例子、可靠性表、D关闭提示及综合说明 |

## 关键实际结果

| 实际开发结果 | 数值 |
|---|---|
| train阴性/阳性 | 37 / 35 |
| validation阴性/阳性 | 12 / 12 |
| 固定输入后验，手算/程序 | 0.986575906260174 / 0.986575906260175 |
| NB train accuracy / log loss | 1.000000 / 0.098840 |
| NB validation accuracy / log loss | 1.000000 / 0.087214 |
| Prior-only validation accuracy / log loss | 0.500000 / 0.693533 |
| NB validation，t=0.5 | TN=12，FP=0，FN=0，TP=12 |
| 额外复制五次腰痛的accuracy / log loss | 0.750000 / 0.385377 |

## 固定方案与测试状态

主目标`bladder_inflammation`。六输入：`fever_ge_38, nausea, lumbar_pain, urine_pushing, micturition_pain, burning_urethra`。模型`BernoulliNB(alpha=1,binarize=None)`，发热为体温≥38°C。训练ID来自课程`train.csv`，完整列表见JSON。只用72条train估参，不合并validation重训。

验证网格为0.05/0.1/0.2/0.3/0.5/0.7/0.8/0.9/0.95；先满足sensitivity≥0.90，再最大化specificity，并列先取最接近0.5、再取较小者。选中0.5，验证sensitivity=specificity=1。生成时间`2026-12-27T08:06:44.250074+00:00`，副本未经修改。

阶段一Commit/PR：尚未创建。当前是本地完成的提交材料；**尚不能说固定方案已提交教师**。下一步按作业流程在本作业分支提交个人目录并建立PR，等待教师释放。方案变更：无。

本次未访问测试标签或进行测试评价，`FREEZE_CONFIRMED=False`、`OPEN_LOCKED_TEST=False`；既往是否接触测试信息，本人回答“不确定／记不清”。教师释放时间、test混淆矩阵、指标、log loss及模式重叠都填“待教师释放标签”，不推测标签或编造分数。释放后保持原模型与阈值，在同一分支与PR补充。

## 运行与AI使用记录

- Python 3.11.17，NumPy 2.2.3，pandas 2.2.3，scikit-learn 1.8.0。使用现有hw03环境，未修改依赖。
- 个人Notebook复制课程A/A2/B/C、冻结和D单元；添加独立精确分数手算、教学题运算与本地摘要导出，省略选做E。主模型、平滑、输入、划分及选择规则均未改动。C中的复制模型仅用于比较，未替换主模型。
- 本地运行摘要、图和阈值明细位于`.tmp/naive-bayes/student-results/`；驱动脚本在`.tmp/hw07-work/`。图以课程本次生成的PNG嵌入Notebook；绘图显示改为读取同一PNG，便于后台执行后直接查看，数值与绘图内容未变。缓存不整包提交。再次运行时请在VS Code选择已安装依赖的hw03 Python环境。
- 数据署名：Jacek Czerniak，UCI *Acute Inflammations*，CC BY 4.0；依据[课程数据说明](../../../assignments/hw07/resources/data/README.md)，本课程作了二元编码、ID添加与固定划分。数据是专家构造的120条记录，共9种六输入模式，不视为独立临床患者队列。
- train原始字节SHA-256：`6105ca8752f374028bf6d0c94eb006c187616d125af27e46d1096eb9bc5c1935`。
- validation原始字节SHA-256：`d29091f04a8a2230b8b2fd75b3e2eb25a33db0b5071e148028973526b2b820e1`。
- 公共Notebook原始SHA-256：`ac1409b4bccb2a972b712ca3034f3b79311fb14ac83c67ff49431bb686859f37`；辅助函数SHA-256：`e8e35a498d4028dce6809832cf6d0a05812bdf4b338d57fc5fd0b777ad4a62f9`。本次未修改公共文件。
- AI帮助阅读要求、执行代码、独立手算核对、整理工作单和综合说明。π/θ的计数与补概率、log loss及混淆矩阵分母已由AI程序交叉检查；这不等同于本人已手工核验或理解全部内容。运行前预设与反思明确标为AI辅助分析稿，提交前需本人阅读确认，不能冒称为课堂历史回答。

## 提交自查

- [x] 核心题已回答，教学数据与UCI数据分开。
- [x] 保留代码、实际输出、完整阈值比较和综合说明。
- [x] 本次未用test选择输入或阈值，已生成固定方案。
- [x] 未释放测试结果明确待定，未伪造数值。
- [ ] 阶段一Commit/PR及教师核对：尚未进行。
- [ ] 阶段二：待教师释放后仅补评价，不用test调参或合并validation重训。
- [x] 仅新增个人目录，未上传标签、数据副本或批量缓存。
