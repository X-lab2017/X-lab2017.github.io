# 谁在我们的工作上继续创新？

引用地址 · <https://www.x-lab.info/impact/>

社会影响


一项成果开放之后，后来者能独立做成什么？我们从使用者的记录中，看研究如何进入决策、影响规则，帮助学生成长为社区骨干。

[案例库](https://www.x-lab.info/impact/#cases) [合作与标准](https://www.x-lab.info/impact/#engagement) [课程](https://www.x-lab.info/learn/)

<https://www.x-lab.info/impact/#foresight>

## 科技研判

### 数据怎样帮助机构作出判断？

项目由哪家机构发起，贡献者分布在哪里，是两种不同的观察。我们通过 OpenDigger、OpenRank 和年度报告公开指标与方法，让研究者、产业和公共机构可以重算、比较，也可以质疑结论。

[中欧数字公地观察站 2026 · 独立复算与方法审查 一个独立研究项目取得 3,409 份文件，又回到 OpenDigger 源码，追问开发者和项目分别属于哪个地区。](https://www.x-lab.info/impact/#digital-commons) [开放原子国际开源基金会 2026 · 研究报告引用 开放原子国际开源基金会引用全球开源发展报告，分别解读 OpenHarmony 和基金会自己的榜单结果。](https://www.x-lab.info/impact/#openatom)

[全球与中国开源发展报告](https://www.x-lab.info/insights/) [OpenDigger 2.0 · 研究规划](https://www.x-lab.info/opendigger-2/)

相关研究 [开放协作与技术扩散](https://www.x-lab.info/research/#diffusion) [创新测度与演化](https://www.x-lab.info/research/#accumulation)

<https://www.x-lab.info/impact/#governance>

## 开源治理

### 谁把研究方法写进了规则？

评价指标一旦写进规则，就会影响哪些贡献受到认可。研究开放模型时，我们追问发布者公开了哪些材料、怎样约定许可条件，以及后来者能否追溯来源和依赖。

[OpenSODA 2024 · 公开评奖规则 第二届开放原子大赛的 OpenSODA 赛项将 OpenRank 写入开源贡献奖评审规则。](https://www.x-lab.info/impact/#opensoda)

[开源治理标准](https://www.x-lab.info/impact/#standards) [产业合作](https://www.x-lab.info/impact/#industry) [OpenGauge](https://www.x-lab.info/projects/#item-gauge)

相关研究 [开放协作与技术扩散](https://www.x-lab.info/research/#diffusion)

<https://www.x-lab.info/impact/#education>

## 人才培养

### 谁从参与项目走向带领社区？

从通识课、本科专业课到研究生课程，学生在真实项目中学习。一次提交之后，我们更关心谁能评审别人的工作、接手维护，或把经验教给下一个人。

[CHAOSS 2020–2022 · 社区角色变化 CHAOSS 的公开记录展示了 X-lab 学生如何从开放文档写作走向亚太社群的共同领导。](https://www.x-lab.info/impact/#chaoss) [同济大学计算机开放实验室 2023–2024 · 课程仓库中的推荐 同济大学计算机开放实验室的两个课程仓库先后列出了 X-lab 的 OSS101 开源软件通识课程。](https://www.x-lab.info/impact/#tongji)

[课程与实践](https://www.x-lab.info/learn/) [师生与校友](https://www.x-lab.info/people/#paths)

相关研究 [人机协同创新](https://www.x-lab.info/research/#creation) [创新测度与演化](https://www.x-lab.info/research/#accumulation)

<https://www.x-lab.info/impact/#cases>

## 案例库

<https://www.x-lab.info/impact/#clickhouse>

基础设施 · 2026

### ClickHouse

ClickHouse 的 GitHub 事件数据集在回填历史数据时，优先读取覆盖时段内可用的 OpenDigger 文件。

代码与维护记录

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenDigger](https://www.x-lab.info/atlas/#hours) 核查日期 2027-01-01

10 月 22 日，维护者尝试合并两个来源。第二天，下载太慢，他们撤下了这条路径。OpenDigger 改善分发后，维护者在 11 月复测。12 月 23 日的脚本写明了选择归档的规则。
这条规则仅适用于该数据集的历史回填。实时采集另有路径。

- [12 月的选择逻辑](https://github.com/ClickHouse/datasets/blob/8ca56ef60b4e6c2ee78498271e804ceb1156c836/github_events/lib.sh#L347-L358)

- [首次接入](https://github.com/ClickHouse/datasets/commit/23be4ae6c2b5f4707e68a65b051b8a1881b3446a)

- [撤下原因](https://github.com/ClickHouse/datasets/commit/3e96af2ff581da03850391776c1e09cfd0176f80)

- [分发改进](https://github.com/igrigorik/gharchive.org/issues/323#issuecomment-6385273255)

<https://www.x-lab.info/impact/#calgary>

学术研究 · 2024–2025

### 卡尔加里大学

卡尔加里大学的研究者用 OpenDigger 的 17 项指标，分析 Maven 软件生态中的 175 个仓库。

独立研究

[数据](https://www.x-lab.info/themes/data/)
[OpenDigger](https://www.x-lab.info/publications/#opendigger) 核查日期 2027-01-01

Corey Yang-Smith 和 Ahmad Abdellatif 想知道项目特征与依赖关系有何联系。论文列出了筛选过程。他们从 204 个仓库中剔除 29 个资料不全的仓库，再从 27 项候选指标中选出可用于这项研究的 17 项。
这一筛选只反映论文样本。论文、会议记录和复现仓库共同记录一次研究。

- [论文方法，第 2 页](https://aabdllatif.github.io/assets/pdf/corey_MSR2025.pdf#page=2)

- [研究材料](https://github.com/coreyyangsmith/msr2025/commit/e63ffd63008c4185c9d18102024986c118d22748)

- [MSR 2025 会议记录](https://2025.msrconf.org/details/msr-2025-mining-challenge/7/Tracing-Vulnerabilities-in-Maven-A-Study-of-CVE-lifecycles-and-Dependency-Networks)

<https://www.x-lab.info/impact/#chaoss>

教育与社区 · 2020–2022

### CHAOSS

CHAOSS 的公开记录展示了 X-lab 学生如何从开放文档写作走向亚太社群的共同领导。

社区角色变化

[开源](https://www.x-lab.info/themes/open-source/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[师生与校友 · 社区参与](https://www.x-lab.info/people/#xia-xiaoya) 核查日期 2027-01-01

2020 年，X-lab 学生通过 Google Season of Docs 参与 CHAOSS 多元与包容徽章项目，为申请人和评审者撰写指南。2022 年的社区回顾确认了其在亚太社群的组织职责，并记录了区域团队在度量模型与企业开源办公室方面的工作。
这里记录的是学生在社区中的职责变化。社群工作由多位组织者和贡献者共同完成。

- [CHAOSS 2022 年回顾](https://www.chaoss.community/chaoss-community-in-review-2022/)

- [2020 年社区周报](https://www.chaoss.community/chaoss-weekly-aug-17-21/)

- [参与者自述](https://alc-beijing.github.io/alc-site/post/chaoss_meetup_sharing/)

<https://www.x-lab.info/impact/#opensoda>

产业与政策 · 2024

### OpenSODA

第二届开放原子大赛的 OpenSODA 赛项将 OpenRank 写入开源贡献奖评审规则。

公开评奖规则

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenRank](https://www.x-lab.info/atlas/#rank) 核查日期 2027-01-01

开放原子开源基金会发布的规则规定，按参赛期间的协作记录计算贡献度，排名前 30 的参赛者获得该奖。华东师范大学是联合承办高校之一。
这条记录说明一项合作赛事如何设计奖项。其他奖项另有规则，排名本身也不能证明选手的长期能力。

- [开放原子大赛公告与评审规则](https://www.openatom.org/journalism/detail/qNEFvZuQbln7)

<https://www.x-lab.info/impact/#tongji>

教育与社区 · 2023–2024

### 同济大学计算机开放实验室

同济大学计算机开放实验室的两个课程仓库先后列出了 X-lab 的 OSS101 开源软件通识课程。

课程仓库中的推荐

[开源](https://www.x-lab.info/themes/open-source/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[OSS101](https://www.x-lab.info/learn/#oss101) 核查日期 2027-01-01

2023 年 7 月，一篇面向计算机系学生介绍开源的帖子附上了 OSS101 的课程链接。2024 年 7 月，《汇编语言程序设计》课程仓库中再次出现这条推荐。
两份记录证明课程资源被推荐，无法据此判断课程采用范围、选修人数或学习效果。

- [2023 年课程讨论](https://gitee.com/tjopenlab/computer_tech/issues/I7N5KR)

- [2024 年课程讨论](https://gitee.com/tjopenlab/computer_tech_2023-2024/issues/IADA59?skip_mobile=true)

- [OSS101 课程资料](https://github.com/X-lab2017/oss101)

<https://www.x-lab.info/impact/#digital-commons>

学术研究 · 2026

### 中欧数字公地观察站

一个独立研究项目取得 3,409 份文件，又回到 OpenDigger 源码，追问开发者和项目分别属于哪个地区。

独立复算与方法审查

[数据](https://www.x-lab.info/themes/data/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[OpenDigger · OpenShare](https://www.x-lab.info/atlas/#tags) 核查日期 2027-01-01

开发者可能在个人主页填写城市，项目的归属则可能取决于发起组织的标签。两者在不同地方时，一笔贡献该算在哪里？这个团队公开了获取清单、比较结果和对归属方法的质疑。
清单有 3,445 行，其中 36 个当月路径在取数时尚不可用。3,409 指取得的文件路径数。观察站独立于欧盟机构。

- [方法核查，第 5.1 节](https://github.com/fpietrosanti/eu-china-commons/blob/f1df665d609cd7f570eb01386b28cb8fca4eba10/docs/CONTRIBUTION-FLOWS.md#L58-L74)

- [获取清单](https://github.com/fpietrosanti/eu-china-commons/blob/63ccf3e01d15e0bdc59a9d5ea8331de26d327723/data/external/kaiyuanshe/openshare-manifest.tsv)

- [比较结果](https://github.com/fpietrosanti/eu-china-commons/blob/63ccf3e01d15e0bdc59a9d5ea8331de26d327723/data/external/kaiyuanshe/derived/SUMMARY.md)

- [项目说明](https://github.com/fpietrosanti/eu-china-commons/blob/fac7bd9d6dfbdd02e20e82edb27e16e001071ae4/README.md)

<https://www.x-lab.info/impact/#devstats>

基础设施 · 2026

### CNCF DevStats

在两个归档都覆盖的时段，DevStats 默认合并 GH Archive 和 OpenDigger 中的事件。

默认配置

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenDigger](https://www.x-lab.info/atlas/#hours) 核查日期 2027-01-01

在社区讨论中，维护者描述了数据缺口如何影响项目统计。12 月的导入程序增加了第二个来源。晚到的事件还可能触发对已有统计结果的重算。
部署者可关闭第二个来源。这里只记录代码和文档中的默认行为。

- [导入说明](https://github.com/cncf/devstats/blob/43efe7cb5c16065015520086e9febf837e3d90a7/USAGE.md#L140-L141)

- [代码变更](https://github.com/cncf/devstatscode/commit/1df57a782b9947d5457b67568d78db967488346d)

- [维护者讨论](https://github.com/igrigorik/gharchive.org/issues/326#issuecomment-6522921118)

<https://www.x-lab.info/impact/#ant>

产业与政策 · 2025–2026

### 蚂蚁开源与 InclusionAI

蚂蚁开源用 OpenRank 分析大模型生态。随后，Agentic AI Landscape 使用 OpenDigger 数据更新榜单。

数据复用与社区提案

[数据](https://www.x-lab.info/themes/data/) [人工智能](https://www.x-lab.info/themes/ai/)
[OpenRank · OpenDigger](https://www.x-lab.info/atlas/#rank) 核查日期 2027-01-01

2026 年 5 月的英文报告列出了 GitHub、OpenDigger 等数据来源。12 月，维护者向 Agentic AI Foundation 的分类与全景工作组提议，把这份图谱作为共同建设的起点。
工作组公开记录了这项提议。是否采纳需要另查决定。

- [英文报告](https://github.com/antgroup/agentic-ai-landscape/blob/main/insights/260527-agentic_landscape/260527_agentic_ai_en.md)

- [2025 年分析](https://segmentfault.com/a/1190000047325412)

- [工作组提案](https://github.com/aaif/ws-taxonomy-landscape/issues/117)

<https://www.x-lab.info/impact/#education-research>

学术研究 · 2024–2025

### 美国与巴西的开源教育研究

研究学生参与开源的两篇论文，先后讨论了 X-lab 与合作者在阿里巴巴七个开源项目中研究的贡献榜。

学术引用

[开源](https://www.x-lab.info/themes/open-source/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[OpenRank](https://www.x-lab.info/publications/#leaderboard) 核查日期 2027-01-01

研究团队先调查了 115 名学生对不同激励方式的偏好，随后在 OSSDoorway 学习环境研究中再次讨论了这项工作。产业社区如何认可贡献，成了教育研究者关心的问题。
两篇论文有共同作者。可以确认学术引用，尚未证实教学系统部署了 OpenRank。

- [2024 年论文](https://arxiv.org/pdf/2407.04674)

- [OSSDoorway 论文](https://arxiv.org/pdf/2502.07986)

- [产业现场研究](https://oulurepo.oulu.fi/bitstream/handle/10024/52061/nbnfioulu-202409266076.pdf?isAllowed=y&sequence=1)

<https://www.x-lab.info/impact/#ecosystems>

基础设施 · 2026

### ecosyste.ms

ecosyste.ms 在五个仓库中引入小时归档，用来更新议题、合并请求、资源清单和待同步的仓库。

下游代码

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenDigger](https://www.x-lab.info/atlas/#hours) 核查日期 2027-01-01

同一条推送事件会引出不同的动作。commits 服务据此安排优先同步，awesome 服务在默认分支有改动时刷新资源清单。另三处代码分别处理仓库导入、议题快照和自动依赖更新。
这五处改动属于同一个项目群。repos 的小时导入需要显式启用。

- [repos](https://github.com/ecosyste-ms/repos/commit/04ec2f15a378246f5af87bc71ae2d0b9783150e0)

- [issues](https://github.com/ecosyste-ms/issues/commit/36488a1d518c3446c9b831f01c6f7c688b823b06)

- [commits](https://github.com/ecosyste-ms/commits/commit/c1ef0f3e77fe39b86b788717a7f1ca10f6a3d475)

- [awesome](https://github.com/ecosyste-ms/awesome/commit/6c03f3337fbdfb4eb9f1257d1bd50a77686de9d4)

- [dependabot](https://github.com/ecosyste-ms/dependabot/commit/13f2ddea82afb8dab87c3f1e7ec02b3a972d370e)

<https://www.x-lab.info/impact/#academy>

产业与政策 · 2025

### 《中国科学院院刊》

研究中国企业参与开源创新的学者，在讨论产业政策时引用全球企业 OpenRank 排名，比较了四家企业。

政策研究引用

[数据](https://www.x-lab.info/themes/data/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[OpenRank](https://www.x-lab.info/atlas/#rank) 核查日期 2027-01-01

研究团队在 2025 年第 3 期介绍了华为、阿里巴巴、蚂蚁和百度在 2024 年榜单中的位置，并讨论企业参与开源的挑战。
这一记录能确认方法进入政策研究，无法据此判断政府是否采用了该指标。

- [文章全文（中文转载）](https://www.peopleapp.com/rmharticle/30048986532)

<https://www.x-lab.info/impact/#wuhan2020>

教育与社区 · 2020

### Wuhan2020

X-lab 学生参与组织 Wuhan2020 信息组。志愿者协作收集、核实和更新供需信息。

志愿协作

[开源](https://www.x-lab.info/themes/open-source/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[Wuhan2020](https://www.x-lab.info/stories/#wuhan) 核查日期 2027-01-01

华东师大记录了学生的具体分工。与此同时，Hack for Wuhan 组织者记录了这项活动收到的 902 份报名，报名者来自 33 个国家。《斯坦福社会创新评论》也记录了社区核实信息的做法。
报名数属于多方共同组织的活动，不能用来计算实验室的直接服务人数。

- [校方记录](https://dase.ecnu.edu.cn/2d/57/c41464a535895/page.htm)

- [活动组织者回顾](https://medium.com/non-disclosure/hacking-for-wuhan-and-others-bc2d1f7d7feb)

- [Stanford Social Innovation Review](https://ssir.org/articles/entry/covid_19_and_chinese_civil_societys_response)

<https://www.x-lab.info/impact/#alibaba>

产业与政策 · 2022–2023

### 阿里巴巴集团

阿里巴巴连续两年在 ESG 报告中介绍开源工作。2022 年引用十年洞察报告，次年直接使用 OpenRank。

企业公开披露

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenRank](https://www.x-lab.info/publications/#leaderboard) 核查日期 2027-01-01

阿里巴巴参与发布了《中国十年开源洞察报告》。集团的 2023 年报告在技术普惠章节中，用 OpenRank 与活跃度说明上一年的开源表现。
这是合作方的公开披露。公开报告未说明这些指标是否影响内部预算。

- [2023 年 ESG 报告（英文）](https://data.alibabagroup.com/ecms-files/1509739361/6df96118-fe2b-4061-94f3-ac7bc57d55c5/2023%20Alibaba%20ESG%20Report.pdf#page=17)

- [2022 年 ESG 报告](https://data.alibabagroup.com/ecms-files/1452422558/8fea5ffb-19e0-415b-9a46-24f10ea18c03.pdf#page=57)

- [十年洞察报告发布记录](https://developer.aliyun.com/article/795363)

<https://www.x-lab.info/impact/#oss-discovery>

基础设施 · 2026

### oss-discovery

同一小时的两个归档有 127,195 个共同事件。使用者还在两边分别找到了另一份文件没有的事件。

使用者独立对照

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[OpenDigger](https://www.x-lab.info/atlas/#hours) 核查日期 2027-01-01

在标为 2026 年 9 月 14 日 03 时 UTC 的文件中，13,767 个事件只在 GH Archive 出现，426,154 个只在 OpenDigger 出现。这个对照说明保留两个来源的价值。
两个来源可能在不同时间看到同一事件。单个小时不能代表全年覆盖率。

- [对照方法与数据](https://github.com/shoei03/oss-discovery/blob/fc85538392c2c452bb5d8530f8f93b1721d5e604/docs/github-trend-data.md#L47-L59)

- [归档说明](https://open-digger.cn/en/blog/2026-12-04-github-hourly-archive)

<https://www.x-lab.info/impact/#hypercrx>

学术研究 · 2025

### 北京大学

北京大学研究者介绍 Package Dashboard 时，把 HyperCRX 列为理解 GitHub 社区活动的已有工具。

工具比较

[数据](https://www.x-lab.info/themes/data/) [开源](https://www.x-lab.info/themes/open-source/)
[HyperCRX](https://www.x-lab.info/publications/#hypercrx) 核查日期 2027-01-01

实验室在 2024 年的 ICPC 会议上展示了这款浏览器扩展。后续论文在提出自己的软件包分析问题时，引导读者回看这一工作。
这里能核实论文中的比较，未核实工具的实际安装量。

- [Package Dashboard，文献 11](https://arxiv.org/pdf/2512.01630)

- [ICPC 2024 展示](https://conf.researchr.org/details/icpc-2024/icpc-2024-tool-demonstration/4/Hypercrx-A-browser-extension-for-insights-into-GitHub-projects-and-developers)

<https://www.x-lab.info/impact/#openatom>

产业与政策 · 2026

### 开放原子国际开源基金会

开放原子国际开源基金会引用全球开源发展报告，分别解读 OpenHarmony 和基金会自己的榜单结果。

研究报告引用

[数据](https://www.x-lab.info/themes/data/) [公共知识](https://www.x-lab.info/themes/public-knowledge/)
[全球开源发展报告](https://www.x-lab.info/atlas/#gosd) 核查日期 2027-01-01

基金会在 2026 年 12 月的文章中，分别说明项目和基金会两个榜单，并区分了活跃开发者人数和通过协作网络衡量的影响力。
被评价的组织引用了榜单。该文章没有独立验证排名。

- [基金会文章（中文）](https://www.openatom.org/journalism/detail/t1I1Dg5wQpJP)

<https://www.x-lab.info/impact/#ucas>

教育与社区 · 2018 年版

### 中国科学院大学

中国科学院大学的《云计算》课程将《云计算原理与实践》列为参考书。

课程书目

[公共知识](https://www.x-lab.info/themes/public-knowledge/)
[《云计算原理与实践》](https://www.x-lab.info/decade/#y2018) 核查日期 2027-01-01

2018 年，X-lab 把章节资料与实验材料放在公开仓库里。另一所大学留下的课程大纲，让我们看到这本书怎样走出了原来的课堂。
2018 是教材版本年份。课程网页未标首次列入书目的学年，也没有学生实际选读人数。

- [国科大课程大纲](https://jwba.ucas.ac.cn/sc/course/courseplan/235541)

- [教材配套资料](https://github.com/X-lab2017/ppcloudcomputing/blob/master/README.md)

<https://www.x-lab.info/impact/#methods>

调查方法

## 一条线索如何成为案例？

我们先确认一项工作和 X-lab 的关系，再查使用者留下的记录。代码可以说明默认设置，论文能说明研究者用了哪些数据，社区档案可以记录一个人承担的责任。每个案例都标明从中能得出什么结论。
我们保留使用方式的变化、退出和异议。案例按实际工作归并，同一团队的多份材料可以互相印证。

[核查与更新流程](https://github.com/X-lab2017/X-lab2017.github.io/blob/main/portal/IMPACT.md) [案例数据 · JSON](https://www.x-lab.info/data/zh/impact.json)

OpenDigger GitHub · 2017–2026

- 47 仅提交说明

- 24 两路均有

- 20 仅文件域名

首轮调查中，项目名检索和文件域名检索共找到 X-lab2017 账号外的 91 个仓库。每格代表一个候选仓库，包含试验与共享历史，不能推算独立用户数。

<https://www.x-lab.info/impact/#share>

共同记录

## 你的工作走到了哪一步？

如果你在研究、开发或教学中用过我们的成果，或发现这里有需要更正的记录，请写信告诉我们。附上时间、具体做法和公开出处，并注明可以公开的内容与署名。我们会核查后再刊出。

[提交使用记录](mailto:wwang@dase.ecnu.edu.cn?subject=X-lab%20%E5%BD%B1%E5%93%8D%E5%8A%9B%E6%A1%88%E4%BE%8B%E6%8A%95%E7%A8%BF%E6%88%96%E6%9B%B4%E6%AD%A3&body=%E6%B6%89%E5%8F%8A%E7%9A%84%E5%B7%A5%E4%BD%9C%E6%88%96%E6%A1%88%E4%BE%8B%E9%93%BE%E6%8E%A5%0A%0A%E8%B0%81%E5%9C%A8%E4%BD%95%E6%97%B6%E5%81%9A%E4%BA%86%E4%BB%80%E4%B9%88%0A%0A%E5%85%AC%E5%BC%80%E6%9D%A5%E6%BA%90%E4%B8%8E%E7%89%88%E6%9C%AC%0A%0A%E5%B8%8C%E6%9C%9B%E6%80%8E%E6%A0%B7%E7%BD%B2%E5%90%8D%E3%80%81%E5%93%AA%E4%BA%9B%E5%86%85%E5%AE%B9%E5%8F%AF%E5%85%AC%E5%BC%80%0A) [订阅案例更新 · Atom](https://www.x-lab.info/data/zh/impact.atom)

社会服务、产业合作与标准

[公共事务](https://www.x-lab.info/impact/#public) [产业合作](https://www.x-lab.info/impact/#industry) [研究课题](https://www.x-lab.info/impact/#programmes) [治理标准](https://www.x-lab.info/impact/#standards) [学术与行业任职](https://www.x-lab.info/people/#service)

<https://www.x-lab.info/impact/#public>

## 把国家战略中的问题带进研究

建设数字中国，需要更多人能理解和使用数字技术。发展开源生态，需要看清哪些工作维持着共同依赖的项目。围绕这两类问题，我们把教育研究、软件工程和公共治理联系起来。

01 / 人才培养

### 数字素养怎样普及？

华东师大的水杉在线和全民数字素养与技能培训基地，让大学的课程资源和教学方法走向更多学习者。
[平台与公共课程](https://www.x-lab.info/learn/#platform)

02 / 开源治理

### 如何识别共同贡献？

把企业、社区、项目和个人分开考察，让评估者先说明要解决的问题，再选择指标与证据。
[开源治理系列标准](https://www.x-lab.info/impact/#standards)

03 / 国际交流

### 如何比较不同生态？

2026 年 7 月，全球开源发展报告预览版在日内瓦人工智能向善全球峰会边会上发布。会议还围绕开源与 AI 可持续发展开展圆桌讨论。
[日内瓦现场记录](https://www.castscs.org.cn/lm22/art/2026/art_3f2fa8afbfb27d08a56a20492b39073d.html)

<https://www.x-lab.info/impact/#industry>

## 企业带来了哪些研究问题？

[一个现场研究](https://www.x-lab.info/stories/#impact)

## 企业如何认识自己的开源社区？

项目负责人想知道，新人第一次提交修改后，有没有人回应？哪些贡献者长期帮助别人解决问题？一张活跃度曲线很难把这些人和事说清楚。研究者把讨论、评审和提交连成网络，再让社区参与者检验解释。
在阿里巴巴发起的七个开源项目中，团队研究了贡献榜与协作行为的关系。相近的方法回到课堂，又要面对学习目标、任务分工和同伴互助的问题。

[企业案例](https://www.x-lab.info/publications/#leaderboard) [课堂案例](https://www.x-lab.info/publications/#course) [OpenRank 关联图](https://www.x-lab.info/atlas/#rank)

## 产业合作课题

以下选录实验室成员参与的合作研究，时间为课题周期。

2025–2028 奇点智能研究院 开源创新与变革联合实验室，研究大模型如何改变研发组织与协作。

2025–2026 华为 昇腾 CANN 开源生态与开发者体验研究。

2023–2024 阿里巴巴创新研究计划 开源社区可视化观察与智能问答。

2022–2024 中软国际 教育数字化变革联合实验室，自适应学习系统研究。

2022–2023 蚂蚁开源办公室 用图数据挖掘研究企业开源治理。

## 科研与教育课题

选录实验室成员参与的科研课题。项目层级与年份按课题记录列示。

2023–2026 国家重点研发计划重点专项 教育大数据驱动的个性化学习关键技术研究与示范应用

2022–2026 国家自然科学基金重大项目 面向教育的数据驱动学习行为建模与可解释性分析

2023–2025 卓越团队预研基金 数据驱动的大规模个性化在线教育平台关键技术研究

2023–2024 上海市教委数字化专项 数字化智能教材与应用示范

2017–2020 国家自然科学基金面上项目 网络可信态的功能性能统一验证方法研究

<https://www.x-lab.info/impact/#standards>

## 五项开源治理团体标准

## 评价对象决定了要看的证据

《信息技术 开源治理》系列团体标准，分为五个部分。

1270.1
总体框架 谁来治理，参与各方各负什么责任？

1270.2
企业治理评估模型 企业怎样管理引入、使用和贡献开源软件的过程？

1270.3
社区治理框架 社区如何决策，成员如何参与？

1270.4
项目评估模型 怎样区分项目的健康度、影响力和成熟度？

1270.5
开源贡献者评估模型 怎样分别识别技术贡献和治理贡献？

[第三部分](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTAxNjk5) [第五部分](https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTAxNzA0) [OpenRank 方法说明](https://open-digger.cn/blog/2025-08-09-openrank-introduction)

## 从开源软件到开放模型

一个团队能否接手开放模型，取决于它拿到哪些材料、获准做什么、能否追溯来源。开放度分级、模型许可证和 AI 物料清单（AIBOM）分别回答这三个问题。模型的传播范围还要另查派生记录。
以 ModelGo 为例，2026 年 9 月的 OSI 评审邮件记录了署名版许可文本的一次修改。下方链接可直接对照评审意见与提交者的回复。正式审批状态以 OSI 的决定为准。

[评审意见](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-September/006250.html) [修订回复](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-September/006280.html) [OpenGauge](https://www.x-lab.info/projects/#item-gauge) [开放模型派生网络](https://www.x-lab.info/lineage/)
