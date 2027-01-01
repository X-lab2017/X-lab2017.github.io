# X-lab AI · 开放实验室

[中文首页](https://www.x-lab.info/) · [English](https://www.x-lab.info/en/) · [创新星图](https://www.x-lab.info/atlas/) · [十年历程](https://www.x-lab.info/decade/) · [参与共建](https://www.x-lab.info/join/)

这里维护 X-lab 的中英文学术网站。从 2017 年到 2027 年，开源把不同专业的师生、工程师和社区伙伴连接在一起。首页从国家战略、产业需求、高等教育、开源社区进入，沿着人物、课程、论文、标准和项目理解协作。建设跨学科的前沿实验室（Neo Lab）是下一个十年的目标。内容和模板在 [main 分支](https://github.com/X-lab2017/X-lab2017.github.io/tree/main)。GitHub Pages 从 `gh-pages` 发布静态文件，域名为 `www.x-lab.info`。各独立项目继续使用自己的仓库和 Pages 路径。

[前沿研究](https://www.x-lab.info/research/) · [学术成果](https://www.x-lab.info/publications/) · [人才培养](https://www.x-lab.info/learn/) · [社会服务](https://www.x-lab.info/impact/) · [师生与校友](https://www.x-lab.info/people/) · [王伟](https://www.x-lab.info/will/) · [研究档案](https://www.x-lab.info/archive/) · [迈向 Neo Lab](https://www.x-lab.info/about/#neo)

## 网站内容

- [关于我们](https://www.x-lab.info/about/#neo) 介绍研究目标、跨学科协作和人在 AI 辅助研究中的责任。[十年历程](https://www.x-lab.info/decade/) 按年记事，[实验室故事](https://www.x-lab.info/stories/) 从具体问题出发追溯原始记录。
- [首屏 X 图形](web/assets/threads.js) 是四类参与者和议题的概念图。线条和粒子仅作视觉表达，节点通向相应页面。研究数据图另见下方方法说明。
- [师生与校友](https://www.x-lab.info/people/#paths) 选录同学在不同培养阶段的项目和研究经历。材料来自《开源点亮未来》、同学成长记录、论文与公开组会。按入学年级列示，独立保留原站历史分组。毕业合影只配场景说明，不据照片判断人物、年份或身份。
- 课程、教材、项目及个人服务按 2026 年学术简历与公开材料整理。页面区分个人经历、学校平台、实验室项目、合作研究及社区活动。简历与演讲材料原件不入库。编辑者可参考[校方介绍](https://www.ecnu.edu.cn/info/1094/70562.htm)、[水杉在线案例](https://www.ecnu.edu.cn/info/1094/66080.htm)、[中国科协记录](https://www.cast.org.cn/xw/qgxh/ZHXX/art/2025/art_d75616fd4acd4a63b89fe265e1b4f728.html)和[组会与论文档案](https://github.com/X-lab2017/open-research)。
- 新内容采用中英双语、稳定锚点和站内搜索。更新模板后检查对应英文版、手机菜单、图注切换和筛选链接。两张合影用于本网站的实验室历史与团队展示，转载前请联系实验室确认授权。

## 编辑原则

- 首页聚焦当前研究。用公开论文、可复算数据和公开课程支撑学术主张。愿景、研究设想、已实现的功能和已经发表的结论分别标明。
- 论文署名、专著合作者、往届分享者和在册成员是不同身份。新增人物时核对大学主页、原作或本人授权资料。
- 项目是否放在当前目录，结合研究相关性、近期实质更新与实际用途判断。只更新 README 或自动推送不能说明有新的研究进展。仍持续使用的长期基础设施可以保留。旧项目改为 `archive` 后继续保留 ID 与原始出处。

## 参与编辑

向 `main` 提交 PR，附原始记录、日期和中英文简介。对涉及个人的信息，请先取得本人同意。未正式发布的报告与书稿请标注实际版本。新增项目时请注明实验室、社区或合作伙伴的角色。

| 想更新的内容 | 文件 | 做法 |
| --- | --- | --- |
| 课程与阅读 | [courses.psv](portal/data/courses.psv) · [readings.psv](portal/data/readings.psv) | 课程区分本科和研究生，注明往期材料或延伸阅读。译著保留译者归属 |
| 学生成长 | [paths.psv](portal/data/paths.psv) | 使用稳定 ID、入学年级、培养层次和可公开的经历。使用页面或成果链接补充背景 |
| 课题与社会服务 | [projects.psv](portal/data/projects.psv) · [service.psv](portal/data/service.psv) | 注明所属单位、个人角色、年份和可公开的研究问题。避免披露未公开的合作细节 |
| 人物与项目关联 | [connections.psv](portal/data/connections.psv) | 为星图主题添加相关人物、合作案例或课程入口，使用站内锚点 |
| 研究问题和方法 | [agenda.psv](portal/data/agenda.psv) | 每个方向写清问题、依据、方法、下一步验证和公开资料 |
| 论文、专著与报告 | [publications.psv](portal/data/publications.psv) | 记录类型、年份、期刊或版本、作者、摘要、原文及可选的复现实验。期刊文章按卷期或在线发表年份收录 |
| 项目、方法、课程 | [catalog.psv](portal/data/catalog.psv) | 用稳定的英文 ID 串联目录、搜索和星图。分组 0 至 5 依次是开放数据、科学研究、工具与平台、报告与标准、教育与知识、社会与未来 |
| 星图连线 | [links.psv](portal/data/links.psv) | 写入两个已有 ID 和一条可解释的关系。每对只写一次，页面可双向探索 |
| 动态 | [news.psv](portal/data/news.psv) | 最新在前，填写事件日期、标题和对应项目 ID |
| 十年历程与故事 | [history.psv](portal/data/history.psv) · [stories.psv](portal/data/stories.psv) | 每条附一手出处。保留旧锚点，区分历史事实与未来邀请 |
| 组会与人员 | [activities.psv](portal/data/activities.psv) · [roster.txt](portal/data/roster.txt) | 组会链接到公开记录。2024 年历史名录按原分组保留，新增名录请单独标明日期 |
| Ask X-lab | [answers.psv](portal/data/answers.psv) | 问题、简短回答、站内目标、关键词。搜索索引在构建时生成，查询在浏览器内完成 |

`.psv` 使用 UTF-8，每行一条记录，列之间用 `|`，同一列的中文和英文用 `~` 隔开。相同的内容只写一遍。行首 `#` 是注释。编辑时参考相邻记录。

## 本地预览和检查

使用 Python 3.10 或更新版本，在仓库根目录执行下列命令。

```sh
python3 -m pip install "mkdocs==1.6.1"
python3 -m mkdocs build --strict
python3 portal/check.py
python3 -m http.server 8000 --directory site
```

从 [本地首页](http://localhost:8000/) 和 [English](http://localhost:8000/en/) 开始预览。构建后检查栏目、旧地址、资源引用、搜索结果、页面锚点、星图关系、站点地图和自定义域名。提交前请试用移动端菜单、语言切换、键盘搜索和深浅色模式。

- [portal/build.py](portal/build.py) 是 MkDocs 的构建钩子，读取双语内容并输出静态 HTML、索引、旧地址跳转和站点地图。
- [portal/theme](portal/theme) 维护页面和共用组件。[web/assets](web/assets) 存放本地样式、脚本、插图和 [X-lab AI 品牌资源](https://github.com/X-lab2017/xlab-ai-brand)。
- [web/CNAME](web/CNAME) 保留现有域名。站内路径以域名根目录为起点。

## 首页研究图与数据来源

[开放模型派生网络](https://www.x-lab.info/lineage/) 依据 [COSD 2026 评审稿第 90 页](https://github.com/X-lab2017/2026-COSD-Report/blob/main/report/v1.0/reading/05.md#p-90) 和[固定版数据表](https://github.com/X-lab2017/2026-COSD-Report/tree/3dde766fa1e74dec1fff56aef6a995b7e5f14b5a/data/editions/v1.0/chapters/05)重绘。原始模型卡声明来自 Hugging Face 的 [hub-stats](https://huggingface.co/datasets/cfahlgren1/hub-stats)，[上游采样记录](https://github.com/X-lab2017/2026-Global-Open-Source-Development-Report/blob/03a9314d8cb5d03913f16fb9e1af345818e63924/preview/content/gosm/lineage-live-provenance.json)说明筛选条件。未复制上游可视化代码。

取上述固定版本的 `network-nodes.csv` 和 `network-edges.csv` 至同一临时目录，运行 `python3 portal/lineage.py <目录>`。只需 Python 标准库。脚本核对方向、节点与版本 ID，按弱连通分量排布，输出几何坐标、边和六个注释点至 `web/assets/lineage-data.js`。页面对有向图计算下游高亮，不把样本计数解释为 ModelRank 分值。修改样本时同时修订图注、锚点、检查条件与范围说明。

[ModelRank 论文与复现实验](https://github.com/zhingoll/ModelRank) 采用独立的 20 个月面板。首页派生图仅解释声明与关系。论文样本、分值、部署情况和能力评测各有不同的含义。

## 更新协作数据

[当前研究快照](portal/data/repos.json) 与下面的历史参与统计分别维护。当前快照截至 2026-12-31，以组织名检索可见性为 public 的仓库，包含分叉与归档仓库。逐项核对仓库元数据的 created_at、pushed_at、fork 和 archived。对当年新建且未归档、非分叉的仓库以及 OpenDigger 两个持续维护的仓库，另存当前默认分支 head SHA 用于查阅工作内容。快照不含用户账户列表。更新时同步检查 [近期数据模板](portal/theme/recent.html) 中的观察时间、样本描述和比较窗口。

[数说 X-lab](https://www.x-lab.info/numbers/) 使用 [可审阅的汇总快照](portal/activity.json)。需要更新时，在可以访问 GitHub API 的环境中运行下列命令，将截止时间替换为实际采用的 UTC 时间。

```sh
python3 portal/refresh.py --until 2026-12-31T14:30:00Z
python3 -m mkdocs build --strict
python3 portal/check.py
```

脚本支持从环境读取 `GITHUB_TOKEN`。按创建时间读取 12 个公开仓库的 Issue 和 PR，按 GitHub User 账号去重，只保存分年、分仓库和跨仓库的汇总数。评论、评审、直接提交等未计入。历史记录的编辑、迁移和账号变化可能导致重算结果不同。提交前复核范围与截止时间，勿提交访问令牌、账户清单或原始响应。

## 发布与历史

[现有构建流程](.github/workflows/ci.yml) 在 `main` 推送后运行 MkDocs，输出到 `gh-pages`。发布后核对 [Actions](https://github.com/X-lab2017/X-lab2017.github.io/actions)、中英文首页、原有子站和旧站地址。需要回退时，可在 `main` 上还原相关提交并重新构建。

旧网站的 [docs](docs) 与 [overrides](overrides) 保留供查考。[2024 年原始站点源码](https://github.com/X-lab2017/X-lab2017.github.io/tree/6ff125ccb46a24c362a98dfb87e54b0c2c65a587) 记录了当时的导航与名录。
