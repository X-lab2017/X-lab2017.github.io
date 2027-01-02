# Agent 访问指南

引用地址 · <https://www.x-lab.info/agents/>

无需运行 JavaScript 或登录。可按页读取 Markdown，按主题获取 JSON，并回到原始资料核对。

## 从哪里开始

[研究与影响索引](https://www.x-lab.info/data/zh/strategy.json) /data/zh/strategy.json 按 agenda 关联研究问题，按 cases 查影响案例。愿景为长期目标。

[双语阅读目录](https://www.x-lab.info/llms.txt) /llms.txt 按研究问题查找正文和资料。

[机器可读目录](https://www.x-lab.info/data/index.json) /data/index.json 各页的语言、摘要、引用地址、内容指纹和专题数据地址。

[十周年宣言](https://www.x-lab.info/neo-lab/index.md) /neo-lab/index.md 整篇正文及文中出处。

[本站正文合集](https://www.x-lab.info/zh/llms-full.txt) /zh/llms-full.txt 当前语言的正文。按需读取单页可减少上下文用量。

[站点地图](https://www.x-lab.info/sitemap.xml) /sitemap.xml 本站中英文网页的规范地址。

## 专题数据

同一条记录在两个语种中使用相同的 id。cite_url 指向网站中的具体位置，source_url 指向原始资料。
themes.json 按研究主题列出各集合的记录编号。同一条记录可有多个主题，请在集合内按 id 去重。Impact 的 category 单独说明证据类型。OpenDigger 2.0 是研究规划。

- [News · Atom 按发布日期订阅新闻与活动](https://www.x-lab.info/data/zh/news.atom)
- [Numbers · JSON 项目、课程、开源数据和活动统计，分项标明口径。](https://www.x-lab.info/data/zh/numbers.json)
研究主题与跨栏目索引 [themes.json · 中文](https://www.x-lab.info/data/zh/themes.json) [themes.json · English](https://www.x-lab.info/data/en/themes.json)

论文、著作与报告 [publications.json · 中文](https://www.x-lab.info/data/zh/publications.json) [publications.json · English](https://www.x-lab.info/data/en/publications.json)

研究问题与设想 [research.json · 中文](https://www.x-lab.info/data/zh/research.json) [research.json · English](https://www.x-lab.info/data/en/research.json)

项目与历史档案 [projects.json · 中文](https://www.x-lab.info/data/zh/projects.json) [projects.json · English](https://www.x-lab.info/data/en/projects.json)

本科与研究生课程 [courses.json · 中文](https://www.x-lab.info/data/zh/courses.json) [courses.json · English](https://www.x-lab.info/data/en/courses.json)

全球影响力案例 [impact.json · 中文](https://www.x-lab.info/data/zh/impact.json) [impact.json · English](https://www.x-lab.info/data/en/impact.json)

新闻与活动 [news.json · 中文](https://www.x-lab.info/data/zh/news.json) [news.json · English](https://www.x-lab.info/data/en/news.json)

## 查证与引用

[社会影响](https://www.x-lab.info/impact/) 请将案例中的观察、结论边界和证据一起引用。period 表示事件或版本时间，reviewed 是最近一次核查日期，updated 是公开内容的修订日期。条目数不能当作使用机构数。 [订阅案例更新 · Atom](https://www.x-lab.info/data/zh/impact.atom)
[论文引用合集 · BibTeX](https://www.x-lab.info/data/zh/papers.bib) 仅收录论文。单篇引用可从成果记录的 bibtex_url 获取。
例如，在[成果记录](https://www.x-lab.info/data/zh/publications.json) 中找到 modelrank ，沿 [DOI](https://doi.org/10.1145/3873126) 查阅原文。论文用 20 个月的快照追踪了 721,364 个模型。本站[示例图](https://www.x-lab.info/lineage/#scope) 选用 2026 年 10 月 16 日的另一个样本，含 5,777 个模型版本。两组数据分别记在 study 和 illustration 字段中。引用方法时请看原论文，引用图中数量时请注明采样范围。
研究议程和宣言记述目标与设想。评审稿和工作本请注明版本。课程资料不代表当期课表，历史名录不代表当前成员。项目目录收录合作伙伴的工作，署名与许可请以原始来源为准。
每个主要页面的页脚都提供 Markdown。网页、文本与 JSON 在同一次构建中生成，覆盖本实验室主站的公开内容，各独立项目另行维护。
