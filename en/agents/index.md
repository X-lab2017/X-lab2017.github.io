# Agent guide

Canonical page · <https://www.x-lab.info/en/agents/>

No JavaScript or sign-in required. Fetch Markdown by page or JSON by subject, then follow links to the underlying evidence.

## Where to start

[Research and impact map](https://www.x-lab.info/data/en/strategy.json) /data/en/strategy.json Resolve agenda IDs in research.json and cases in impact.json. The mission is a long-term goal.

[Bilingual reading guide](https://www.x-lab.info/llms.txt) /llms.txt Find the relevant text and evidence.

[Machine-readable catalogue](https://www.x-lab.info/data/index.json) /data/index.json Languages, abstracts, citation URLs, content digests and dataset links.

[Anniversary declaration](https://www.x-lab.info/en/neo-lab/index.md) /en/neo-lab/index.md The complete text and sources.

[Collected text](https://www.x-lab.info/en/llms-full.txt) /en/llms-full.txt All pages in this language. Use individual pages for smaller requests.

[Sitemap](https://www.x-lab.info/sitemap.xml) /sitemap.xml Canonical addresses of Chinese and English pages.

## Data by subject

Record IDs match across languages. The cite_url field identifies the relevant page or section. The source_url field identifies the primary source when available.
Use record_ids in themes.json to follow a theme across collections. A record may have several themes. Deduplicate by id within a collection. Impact category identifies the type of evidence separately. OpenDigger 2.0 is a research proposal.

- [News · Atom News and events by publication date](https://www.x-lab.info/data/en/news.atom)
- [Numbers · JSON Project, course, open source and activity figures with coverage dates.](https://www.x-lab.info/data/en/numbers.json)
Research themes and related records [themes.json · English](https://www.x-lab.info/data/en/themes.json) [themes.json · 中文](https://www.x-lab.info/data/zh/themes.json)

Papers, books and reports [publications.json · English](https://www.x-lab.info/data/en/publications.json) [publications.json · 中文](https://www.x-lab.info/data/zh/publications.json)

Questions and proposed studies [research.json · English](https://www.x-lab.info/data/en/research.json) [research.json · 中文](https://www.x-lab.info/data/zh/research.json)

Projects and archives [projects.json · English](https://www.x-lab.info/data/en/projects.json) [projects.json · 中文](https://www.x-lab.info/data/zh/projects.json)

University courses [courses.json · English](https://www.x-lab.info/data/en/courses.json) [courses.json · 中文](https://www.x-lab.info/data/zh/courses.json)

Impact case notes [impact.json · English](https://www.x-lab.info/data/en/impact.json) [impact.json · 中文](https://www.x-lab.info/data/zh/impact.json)

News & Events [news.json · English](https://www.x-lab.info/data/en/news.json) [news.json · 中文](https://www.x-lab.info/data/zh/news.json)

## Verification and citation

[Impact](https://www.x-lab.info/en/impact/) Cite each observation with its limit and original sources. The period describes the event or edition. The reviewed field dates the evidence check and updated dates the public revision. Case counts do not measure independent users. [Subscribe to case updates · Atom](https://www.x-lab.info/data/en/impact.atom)
[Bibliography of papers · BibTeX](https://www.x-lab.info/data/en/papers.bib) For individual papers, follow bibtex_url in the publication record.
For example, look up modelrank in [the publication records](https://www.x-lab.info/data/en/publications.json) . Follow the [DOI](https://doi.org/10.1145/3873126) to the paper. The paper tracks 721,364 models over 20 months. The [illustration](https://www.x-lab.info/en/lineage/#scope) uses a different sample of 5,777 model versions from 16 October 2026. The two scopes are recorded separately under study and illustration . Cite the primary work for the method and the sample note for the illustration.
The agenda and declaration describe goals and proposals. Cite draft versions explicitly. Course materials and historical lists are not current schedules or membership rolls. The directory includes partners’ projects. Consult original sources for attribution and licences.
Every main page links to Markdown in its footer. HTML, Markdown and JSON are built together from the public laboratory site. Project websites are maintained separately.
