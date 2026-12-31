# X-lab AI · 开放实验室

[中文首页](https://www.x-lab.info/) · [English](https://www.x-lab.info/en/) · [创新星图](https://www.x-lab.info/atlas/) · [十年历程](https://www.x-lab.info/decade/) · [参与共建](https://www.x-lab.info/join/)

这里维护 X-lab 的双语官网。内容和模板在 [main 分支](https://github.com/X-lab2017/X-lab2017.github.io/tree/main)。GitHub Pages 从 `gh-pages` 发布静态文件，域名为 `www.x-lab.info`。各独立项目继续使用自己的仓库和 Pages 路径。

## 参与编辑

向 `main` 提交 PR，附原始记录、日期和中英文简介。对涉及个人的信息，请先取得本人同意。未正式发布的报告与书稿请标注实际版本。新增项目时请注明实验室、社区或合作伙伴的角色。

| 想更新的内容 | 文件 | 做法 |
| --- | --- | --- |
| 项目、论文、课程 | [catalog.psv](portal/data/catalog.psv) | 用稳定的英文 ID 串联目录、搜索和星图。分组 0 至 5 依次是开放数据、科学研究、工具与平台、报告与标准、教育与知识、社会与未来 |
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

## 更新协作数据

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
