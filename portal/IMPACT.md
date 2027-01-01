# Who builds on our work?

[Impact](https://www.x-lab.info/en/impact/) · [中文](https://www.x-lab.info/impact/) · [Case register](data/impact.json) · [English JSON](https://www.x-lab.info/data/en/impact.json) · [Subscribe](https://www.x-lab.info/data/en/impact.atom)

We document an action taken by an identifiable person or team. Start with what they did and the record they left. A method someone questions, a teaching material on another university’s syllabus and a dependency that someone removes all tell us something useful. Separate the contribution of a lab member from the work of a wider community.

## Suggest a case or correction

Write to [wwang@dase.ecnu.edu.cn](mailto:wwang@dase.ecnu.edu.cn) with a date, an action, an original public source, the connection to X-lab and the preferred credit. Include the case URL when correcting a record. Please describe what we may publish. Omit confidential project details and personal correspondence. To propose a public edit, open a pull request against the [main branch](https://github.com/X-lab2017/X-lab2017.github.io/tree/main).

## Discover leads

At a monthly editorial review, generate a working sheet for the previous calendar month. Run the following from the repository root with Python 3.10 or newer. Store working notes outside the published site.

```sh
python portal/review_impact.py > ../impact-review.md
python portal/review_impact.py --github --since 2026-12-01 --until 2026-12-31 > ../impact-2026-12.md
```

The first command generates search links and cases due for review, entirely offline. The second also queries public GitHub commit search for four terms, once per term, without credentials. To use saved GitHub REST commit search results, replace the flag `--github` with `--input first.json second.json`. Each response must contain the original public repository metadata and commit identifiers. The script prints a review sheet to standard output. It does not schedule future runs, create issues, send messages or edit the register.

- **Code and data.** Look for project names, exact data domains, issue threads, changes of default, reversals and release notes. One commit may appear in multiple repositories. Group by SHA and check who originated the work. The script marks previously cited versions and known repositories separately. Check name collisions, especially OpenRank and ModelRank.
- **Scholarship.** Follow citations to the methods, dataset and acknowledgements. Match preprint, publication and replication package before counting a study. Search for the paper title and DOI as well as project names. Include criticism and failed replication.
- **Industry and public policy.** Check the actual report page, standard, decision or public implementation. A proposal remains a proposal until the recipient documents a decision. Disclose collaborators and organisations reporting on their own results.
- **People and education.** Check original community records, course catalogues and teaching materials. Ask alumni for public evidence of later mentoring and leadership. Confirm names and permission before adding personal material. Keep the host community’s reach separate from the lab’s contribution.

The online helper samples at most 100 commits per term. It returns exit status 2 if a request fails, a result is partial or a window is too wide. Split the interval and retry. Correct an incomplete review before interpreting a zero. Current code matches and annual academic searches still need dates checked in the source.

## Review a lead

| Question | Record |
| --- | --- |
| Who acted, and when? | The author, project or team, the scope of its action and the relevant date or edition |
| How is X-lab connected? | The work, person, collaboration or course and a stable lab link |
| What evidence survives? | An external original, with a permanent commit, DOI, page or section when available |
| What remains uncertain? | A sentence that prevents the most likely overstatement |
| Is this new? | A new case, another source for an existing case, a change, a correction or a lead to hold privately |

Keep unverified leads out of the register. Have another reader check the attribution, evidence, English and Chinese before publishing. Revisit infrastructure examples after 90 days and other cases after 365 days. The sheet flags them at those intervals. Check incoming corrections promptly. Revisit cross-year use, exits and changes of responsibility in an annual review.

## Publish from one source

1. Edit [data/impact.json](data/impact.json). Copy an entry of the same type. Each case has a unique permanent `id` and one `category` from `infrastructure`, `research`, `practice` or `people`. English is the default public edition. In the source files the site convention is `中文~English`. Use a single string for names, URLs and dates common to both editions.
2. Write a precise `observation` that stands on its own. Put background in `context` and limits in `limit`. Give a time span or unambiguous edition in `period`, a work or person in `work`, an existing internal route in `related`, and the nature of the record in `evidence`. Place the strongest direct source first in `sources`. The first URL becomes `source_url`.
3. Set `reviewed` to the date the evidence was checked and `updated` to the public revision date, both in YYYY-MM-DD. A routine check can change `reviewed` alone. For material changes keep the ID, change `status` from its default `documented` to `changed`, `ended` or `corrected`, and add a dated bilingual `revision`. Retain the original evidence and add the later source. Update the visible summary if it no longer holds. Keep sensitive withdrawals out of public history where possible.
4. The order in the file determines the register order. The three impact areas in [strategy.json](data/strategy.json) each point to one lead case and optional supporting records. Keep the lead record’s bilingual `feature` label equal to the corresponding area name. The home page and both hub pages use this map, while the register keeps its separate evidence categories. To refresh the social images after changing a title or the layout, run `python portal/previews.py --impact-only` and `python portal/previews.py --home-only` after a build. Then build again.
5. Run the checks below. Check an English and a Chinese deep link, switch languages on an open case and verify the original sources manually. If a topic is especially relevant, add a reading link in [data/connections.psv](data/connections.psv).

```sh
mkdocs build --strict
python portal/check.py
```

The generator publishes the two pages, search entries, Markdown, JSON-LD, JSON, the reading guides for agents and Atom feeds from the same records. Atom entries use the case URL as a stable ID and the revision date at midnight China time. Feed readers decide when to refresh. The website sends no subscriber data to third parties.

## First review · 2017–2026

The public selection was drawn from the lab’s ten-year evidence review, checked on 1 January 2027. The square plot describes that fixed sample only. Each square is a candidate repository, including possible coursework, copied history and trial configurations. The gallery counts editorial cases. Neither count is an estimate of independent users.

| Discovery route | Scope | Repository matches outside X-lab2017 |
| --- | --- | ---: |
| Commit messages | OpenDigger, public commits, grouped by committer date | 71 |
| Files | Exact domains, grouped by owner and repository | 44 |
| Shared by both searches | Same repository matched both criteria | 24 |
| Union | 47 commit only, 24 shared, 20 domain only | 91 |

The commit windows covered 2017–2022 together, each year from 2023 through 2025, then January–August, September–October, November and December 2026. See a [commit search](https://github.com/search?q=OpenDigger+is%3Apublic+committer-date%3A2026-12-01..2026-12-31&type=commits). File searches used `oss.open-digger.cn` in Python, JavaScript and TypeScript, and both `gharchive.open-digger.cn` and `gharchive.open-digger.net` in all languages. Searches today may return different results. If a later baseline is added, date it and retain the original scope and counts.

## 中文维护要点

每月可按需生成检索清单，关注代码与数据、学术论文、行业与政策、教学与社区四类来源。对照原件，核实谁在什么时间用过什么、做了什么，哪些结论仍没有证据。维护者可在本地记录待核查线索。只有确认可公开的案例才进入双语数据文件。

沿用原有编号来补充后续采用、退出、异议或更正。实际事件时间、最近核查日期、网站修订日期分别填写。对基础设施案例建议每季度复核，其余案例每年复核。每年重看两件事，哪些团队再次使用了我们的工作，哪些批评改变了我们的研究和实践。
