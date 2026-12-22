# data/xhs-twitter-fetch-tools：32 号文档的原始数据

调研日 2026-12-22。所有文件都是只读采集的原始结果，对应 [32 号文档](../../32-xhs-twitter-content-fetch-tools-top-10.md)。脚本在 [playbook](../../playbook/README.md)。没有克隆、安装或运行任何第三方仓库，全部通过 GitHub 接口读文件。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| GitHub 搜索 67 组（小红书 21、推特 25、多平台 8、只搜 README 6、文件名限定的代码搜索 4） | `12_repo_queries.sh` | `01_queries_input.tsv`（查询原文，三列：组别、类型、查询）、`02_queries_summary.tsv`（每组命中总数和本页条数） |
| 合成候选池 | `helpers/agg_queries.py` | `03_search_raw.tsv`（978 行）。**没有表头**，9 列依次是：仓库、星数、fork 数、最后推送、是否归档、许可证、命中的查询组（逗号分隔）、仓库描述（截到 110 字）、代码搜索命中的路径（分号分隔） |
| 入围清单 | 手工挑选，按组写 | `04_shortlist.tsv`（127 个仓库；`# ----` 开头是组名，共 9 组。最后一组"落选核对"的 9 个仓库只在 32 文档 §11 里引用了星数） |
| 仓库复核 | `02_verify_repos.sh -f`，另补查一批 | `05_verify_repos.txt`（127 行，全部取到）。每行：星数、fork 数、比例、仓名、最后推送、建仓日期、归档标记、许可证、描述 |
| 抓 README | `15_fetch_readmes.sh` | 118 份全部取到（取不到的清单 `_errors.txt` 是空的，没有存）。"落选核对"那 9 个没有抓 README |
| 读 README 开头并按关键词计数 | `helpers/readme_digest.py summary`，分三批跑 | `06_readme_digest.txt`（128 段：小红书一批、推特一批、下载与付费参照一批；多平台的仓库在前两批里各出现一次） |
| 摘关键行 | `helpers/readme_digest.py lines` | `07_key_lines.txt`（107 个仓库，各按一个正则摘行，最多 22 行；是 32 文档表格里"能取什么""怎么取""会不会写"几栏的依据） |
| 条款、价目、robots | `curl`、网页阅读工具；节选是临时脚本抽的 | `08_compliance/`（9 个文件：X 服务条款两版的节选、X API 价目和接入说明的节选、X 搜索接口说明的节选、两家 robots.txt 的原件、小红书社区公约的 JSON 原件、小红书用户服务协议的手抄节选） |
| 不带登录的实测 | `curl`，四项检查 | `09_live_check/`（3 个文件：记录一份、小红书搜索页返回的空壳原件、FxTwitter 镜像接口的一条返回原件） |
| 关键项目的 README 原文 | 从抓下来的 README 里挑 | `10_readmes_key/`（46 份：两个榜上的、第二梯队里的、已归档的、付费参照里的） |

## 读的时候要知道的

- `03_search_raw.tsv` 没有表头行，是 9 列；星数和 fork 数是搜索当天的近似值，文档里引用的数字一律以 `05_verify_repos.txt` 为准。
- 从 978 个仓库里挑出入围清单这一步，是会话里的临时命令（按仓名和描述的正则过滤，再按星数看了一遍前 45 名），没有整理成脚本。正则漏掉了 MediaCrawler（它的描述是英文，不含"小红书"），是看星数排行时补进来的；twint 连候选池都没进（推断是查询词和它的仓库描述对不上，没有细查），是主笔凭记忆直接查接口补的。
- `05_verify_repos.txt` 里 twscrape 那一行是补查的：第一次复核时它因为网络超时取不到，其余 126 个一次取到。许可证一栏是接口的识别结果：`NOASSERTION` 是没识别出来，不等于没有许可证（CreatorHub、Beav、ShilongLee/Crawler 都是自写的许可文本）；`none` 是仓库里没有许可证文件。Spider_XHS 是 `none`，但 README 的徽章写着 MIT。
- `06_readme_digest.txt` 里的计数只用来分档："评论 0"不等于没有这个功能，可能写在别的文档里。判断一个项目有没有某项功能，要看 `07_key_lines.txt` 或 `10_readmes_key/` 里的原文。
- `08_compliance/` 里，X 的两份条款节选、X API 的三份节选是从抓下来的页面文字里按关键词前后截的，所以同一段话可能出现两次；小红书用户服务协议那一页是脚本渲染的，`curl` 只拿到空壳，原文经网页阅读工具读到后，四段相关条款是主笔照抄的，不是抓下来的原件。抓到的当天，x.com 的条款页显示的是 2027-01-17 才生效的新版，当时生效的第 23 版在 `/tos/previous/version_23` 下面。
- `09_live_check/fxtwitter_status_sample.json` 是一条公开推文的镜像接口返回（作者是 @yaohui12138），存档只为核对字段；`xhs_search_anonymous.html` 是未登录时搜索页返回的空壳。两个文件都是第三方网页的原文，不要当脚本运行。
- 网页搜索用了 2 次（小红书用户协议里的抓取条款、小红书诉抓取数据的判例），搜索结果没有存档，线索记在 32 文档 §15。读 Bing RSS 的搜索脚本（playbook 的 `13`）这次没有用。

## 没有存下来的

- 搜索的原始 JSON（`/tmp/xt/data/gh`）读完已删；要看原始返回，用 `01` 里的查询重跑 `12_repo_queries.sh` 即可。
- 抓下来的 README 共 118 份，只存了 `10_readmes_key/` 里的 46 份；其余的要看，用 `04_shortlist.tsv` 重跑 `15_fetch_readmes.sh`。
- X 条款页、X API 三个文档页、小红书协议页的 HTML 都没有存，只存了节选和手抄。
- 会话里的临时脚本：过滤候选池的 `poolpick.py`、把网页转成文字的 `html2txt.py`、按关键词截节选的 `excerpt.py`。后两个和 `playbook` 里现有的 `03_read_readme.sh`、`helpers/readme_digest.py` 功能有重叠，但没有合并进去。

## 重跑

```bash
cd docs/research/playbook
export https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780
./02_verify_repos.sh -f ../data/xhs-twitter-fetch-tools/04_shortlist.tsv > /tmp/xt-verified.txt
./15_fetch_readmes.sh -f ../data/xhs-twitter-fetch-tools/04_shortlist.tsv -o /tmp/xt-readmes   # 组名行和空行自己会跳过
python3 -I helpers/readme_digest.py summary /tmp/xt-readmes --lines 3 --heads 8 --kw '搜索=搜索|search;评论=评论|comment;登录=登录|login|cookie|扫码|playwright' xpzouying/xiaohongshu-mcp cv-cat/Spider_XHS
python3 -I helpers/readme_digest.py lines /tmp/xt-readmes --pattern '登录|Cookie|只读|不发' --max 12 Panniantong/Agent-Reach
python3 -I helpers/check_doc_numbers.py ../32-xhs-twitter-content-fetch-tools-top-10.md ../data/xhs-twitter-fetch-tools/05_verify_repos.txt
```

`15` 的输出目录要给一个新的空目录（里面已有同名文件就不再请求）。`readme_digest.py` 读的目录必须是 `15` 生成的（文件名是把仓名里的 `/` 换成 `_`）。
