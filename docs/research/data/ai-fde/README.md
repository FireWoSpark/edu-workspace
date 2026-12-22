# data/ai-fde：28 号文档的原始数据

调研日 2026-12-21。所有文件都是只读采集的原始结果，对应 [28 号文档](../../28-ai-fde-sites-and-github.md)。脚本在 [playbook](../../playbook/README.md)。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| 网页搜索（WebSearch 工具，10 次） | 工具本身 | 没有落盘；查询原文记在 28 文档 §12 |
| 网页搜索（搜索引擎结果页，87 组查询） | `13_web_search.sh` | `queries-web.txt`（52 组查询原文）；`raw-web-round1.txt`（Brave，前 5 组有结果，之后 429）；`raw-web-bing-rss.txt`（Bing RSS，52 组，15 组对题） |
| Hacker News | Algolia 接口 `hn.algolia.com/api/v1/search`（临时命令，没整理成脚本） | `hn-queries.txt`（8 组）；`hn-1.json` … `hn-8.json`（原始返回）；`hn-on-topic.tsv`（去掉全盘加密等噪音后的 107 条，带得分、评论数、日期） |
| GitHub 搜索 | `gh api search/repositories`（16 组） | `github-queries.txt` |
| 网站逐个打开 | `05_check_urls.sh` | 候选：`urls-candidates.txt`（107 个）、`urls-candidates-2.txt`（37 个）、`urls-candidates-3.txt`（9 个）、`urls-candidates-press.txt`（11 个，维基百科词条引用的报道）；结果：`urls-check-round1.txt`、`urls-check-round2.txt`、`urls-check-round3.txt`、`urls-check-press.txt`。状态码、标题、页面描述各一栏，读法见 `05` 的注释 |
| 页面轮廓 | `helpers/page_profile.py` | `page-profiles/001.txt` … `116.txt`（96 个页面；缺的编号是没取到正文的页面）加 `page-profiles/index.tsv`（编号与网址）。每份 6 行信息加正文前 10–14 段。编号对应哪个网址见 `page-profiles/index.tsv` |
| 仓库复核 | `02_verify_repos.sh` | `repos-final.txt`（49 个仓名）、`repos-final-out.txt`（星数、fork 数、星 / fork 比、最后推送、建仓日期、是否归档、许可证、描述） |

## 怎么读状态码

同 playbook 里 `05` 的注释：200 正常；000 是本机连不上，不等于网站不存在；403 多为反爬（标题是 "Just a moment…" 的内容其实没读到）；401、429 同理；404 才是真的没有这个页面。测海外站点要先带代理。

## 没有存下来的

- 下载的网页原件只放临时目录，读完已删（约 100 个页面的 HTML）。
- 会话里的临时命令：调 Hacker News 接口、从维基百科页面里抽参考文献、从页面里抽署名和发布日期。做法记在 28 文档 §12 和 playbook 的 README 里。
