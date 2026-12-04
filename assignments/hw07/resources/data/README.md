# HW07 数据说明：Acute Inflammations

本作业沿用上游课程提供的固定 CSV，不需要联网下载、解压原始文件或重新划分数据。

## 来源、署名与许可

Jacek Czerniak，UCI Machine Learning Repository，*Acute Inflammations*，DOI：[10.24432/C5V59S](https://doi.org/10.24432/C5V59S)，许可 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。上游材料记录于 2026-10-18 下载核验。本课程进行了 yes/no 的 0/1 编码、体温二元化、教学 ID 添加和固定数据划分，未去重或补造记录。

数据为专家创建用于专家系统测试的 120 条记录，不是临床抽样队列，不能将每条记录视为独立真实患者。全部记录的六二元输入仅有 9 种组合；重复模式可以跨集合出现，ID 不重叠不能自动证明跨模式或跨医院泛化。数据无缺失，保留其原有重复与局限供课堂讨论。

## 本次公开文件

| 文件 | 行数 | 用途 |
|---|---:|---|
| [student/train.csv](student/train.csv) | 72 | 只用此数据估计模型参数 |
| [student/validation.csv](student/validation.csv) | 24 | 选择阈值、比较预测误差与概率质量 |
| [student/locked-test-features.csv](student/locked-test-features.csv) | 24 | 留出输入，不含任一疾病标签 |

主标签分层划分，先留 20% test，再从剩余数据留 25% validation，两步 `random_state=7`。不重新划分、不合并 validation 重训。

教师标签、原始 ZIP 和含测试标签的划分清单未公开。教师在固定方案提交后另行释放 `locked-test-labels.csv`，学生仅放在本地 `assignments/hw07/resources/data/teacher/`；该目录已被 Git 忽略，不能把标签复制到个人作业目录上传。测试数据公开来源可被反查，阶段流程不是技术保密；如提前接触请如实说明。

## 字段

| 字段 | 含义 | 模型用途 |
|---|---|---|
| sample_id | A001–A120 的教学记录 ID | 关联、审计，不作输入 |
| temperature_c | 原摄氏温度 | 审计，不作六输入之一 |
| fever_ge_38 | 温度 ≥38°C 为 1 | 输入 1 |
| nausea | 恶心，yes→1、no→0 | 输入 2 |
| lumbar_pain | 腰痛 | 输入 3 |
| urine_pushing | 尿急 | 输入 4 |
| micturition_pain | 排尿痛 | 输入 5 |
| burning_urethra | 尿道灼痛 | 输入 6 |
| bladder_inflammation | 膀胱炎，yes→1、no→0 | 主标签，绝不能作输入 |
| nephritis | 肾盂肾炎，yes→1、no→0 | 选做迁移标签，绝不能作输入 |

主模型为 `BernoulliNB(alpha=1, binarize=None)`，类别先验由 train 频率估计。输入顺序固定为发热、恶心、腰痛、尿急、排尿痛、尿道灼痛。迁移到另一标签仍使用相同 ID 划分并另行固定方案，不能称为外部验证。

## 读取示例

在本仓库根目录运行：

```python
import pandas as pd

features = ["fever_ge_38", "nausea", "lumbar_pain", "urine_pushing",
            "micturition_pain", "burning_urethra"]
train = pd.read_csv("assignments/hw07/resources/data/student/train.csv")
X = train[features]
y = train["bladder_inflammation"]
```

本作业不分发糖尿病问卷选做数据，也不将另一疾病任务作为主模型的外部测试。
