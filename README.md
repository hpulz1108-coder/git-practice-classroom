# Git 练习课堂

这是全班共用的课程作业仓库。学生作为仓库协作者，通过各自的分支提交每次作业。每次提交都需要完成一次标准的团队协作流程：

> 接受协作邀请 → Clone 仓库 → 创建分支 → 修改文件 → Commit → Push → 发起 Pull Request

请不要直接修改其他同学的文件，也不要在仓库中上传密码、令牌、身份证号、手机号等敏感信息。

## 当前作业

- [HW08：线性模型、LDA 与 Logistic 回归](assignments/hw08/README.md)
- [HW07：机器学习基础与朴素贝叶斯](assignments/hw07/README.md)
- [HW06：多重检验校正——从显著到值得验证](assignments/hw06/README.md)
- [HW05：统计检验与假设设计](assignments/hw05/README.md)
- [HW04：降维、PCA 与 UMAP](assignments/hw04/README.md)
- [HW03：高维数据与维度灾难](assignments/hw03/README.md)
- [HW02：理解数据——UCI 四中心心脏病数据审查](assignments/hw02/README.md)
- HW02–HW07 补交通道保持开放；HW08 截止时间以课程群内通知为准。

开始作业前请先阅读任务说明和 [学生提交流程](STUDENT_GUIDE.md)。第一次 Git 练习保留在 [`submissions/hw01`](submissions/hw01)。

## 提交规则

1. 每位同学只修改自己在对应作业目录下的文件。
2. 分支名使用 `作业编号/学号-姓名`，例如 `hw01/20260001-张三`。
3. Commit 信息应说明做了什么，例如 `提交张三的 Git 练习`。
4. Pull Request 标题按当次作业说明填写。
5. 每次新作业都从最新的 `main` 分支创建一个新分支，不要重复使用旧分支。
6. Pull Request 成功创建即视为提交；教师审核后统一合并。
7. 不要把账号密码、访问令牌或其他敏感信息提交到仓库。

## 补交与新作业

未完成上一份作业不会阻止开始新作业。补交仍使用原作业分支和原Pull Request；新作业必须从最新`main`建立新的分支和Pull Request。不要把两次作业放在同一个分支或Pull Request中。

## 教师批改

教师通过 Pull Requests 页面检查：

- 文件是否放在正确目录；
- 文件名和内容是否符合要求；
- 是否使用了独立分支；
- Commit 信息是否清晰；
- 是否正确发起 Pull Request。
