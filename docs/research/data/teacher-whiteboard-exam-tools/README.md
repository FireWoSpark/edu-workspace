# data/teacher-whiteboard-exam-tools：31 号文档的原始数据

调研日 2026-12-21 至 12-22。所有文件都是只读采集的原始结果，对应 [31 号文档](../../31-weduboard-similar-projects-top-10.md)。脚本在 [playbook](../../playbook/README.md)。没有克隆、安装或运行任何第三方仓库，全部通过 GitHub 接口读文件。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| GitHub 搜索，第一轮 88 组（白板加 AI 9、教学白板 12、通用白板 8、出题 16、组卷 10、备课教研 12、手写投屏 5、题库考试 6、只搜 README 6、文件名限定的代码搜索 4） | `12_repo_queries.sh` | `01_queries_input.tsv`（查询原文，三列：组别、类型、查询）、`02_queries_summary.tsv`（每组命中总数和本页条数） |
| GitHub 搜索，第二轮 64 组（讲题变式 9、组卷 8、课堂 12、白板 5、AI 出题 8、备课 7、按仓名 6、只搜 README 5、代码搜索 4） | `12_repo_queries.sh` | `01b_queries_round2.tsv`、`02b_queries_summary_round2.tsv` |
| 合成候选池 | `helpers/agg_queries.py` | `03_search_raw.tsv`（1,251 行）、`03b_search_raw_round2.tsv`（996 行；两份去重后共 2,093 个仓库）。**没有表头**，9 列依次是：仓库、星数、fork 数、最后推送、是否归档、许可证、命中的查询组（逗号分隔）、仓库描述（截到 110 字）、代码搜索命中的路径（分号分隔） |
| 入围清单 | 手工挑选，按组写 | `04_shortlist.tsv`（129 个仓库；`# ----` 开头是组名，共 12 组） |
| 仓库复核 | `02_verify_repos.sh -f`，后来补的几批单独跑再追加 | `05_verify_repos.txt`（128 行加 1 行取不到：`segf4ultk1nger-universe/InkCanvasForClass` 已 404）。每行：星数、fork 数、比例、仓名、最后推送、建仓日期、归档标记、许可证、描述 |
| 抓 README | `15_fetch_readmes.sh` | 会话里是临时循环抓的，存档前用 `15` 补抓了缺的 4 份；取不到的记在 `06b_readme_errors.txt`（1 个：SECTL/ShowWrite 没有 README） |
| 读 README 开头并按关键词计数 | `helpers/readme_digest.py summary` | `06_readme_digest.txt`（129 段；每段是字节数、标题、正文前 4 行、七组关键词的计数、各级标题） |
| 摘关键行 | `helpers/readme_digest.py lines` | `07_key_lines.txt`（28 个项目：主榜 10 个、白板批注 11 个、AI 白板老师 7 个，各按一个正则摘行，是 31 文档表格里"是什么"一栏的依据） |
| 网页搜索的线索 | 网页搜索工具 5 次 | `08_web_leads.md`（每次的线索和逐条处理） |
| WeduBoard 自己的文档 | `gh api … contents/路径`、`curl` 官网 | `09_weduboard_source/`（13 份：README、规划文档 PLAN.md、三份设计文档、安全说明、商业许可说明、`server/src/figure/expr.ts`、文件树、官网首页文字；另有 tldraw 的 LICENSE.md、awesome-iwb 清单的节选、kgabc 介绍页的摘录） |
| 关键项目的 README 原文 | 从抓下来的 README 里挑 | `10_readmes_key/`（32 份：`07` 里的 28 个加 awesome-iwb 清单、quickdraw、drawnix、Lorien） |

## 读的时候要知道的

- `03`、`03b` 两份候选池都没有表头行，是 9 列；星数和 fork 数是搜索当天的近似值，文档里引用的数字一律以 `05_verify_repos.txt` 为准（两者会差几个星，例如 Excalidraw 搜索时 137,777、复核时 137,778）。
- 第一轮的中文宽泛词（备课、教研、手写、课堂）搜出来大量无关的大仓库（资源合集、面试题库），候选池里星数最高的那些多数不对题；第二轮换了更具体的词。按描述的正则过滤候选池这一步是会话里的临时命令（`poolpick.py`），没有整理成脚本。
- `05_verify_repos.txt` 里同一个仓库可能出现两次（后补的批次和第一批有重名，例如 Ink-Canvas-Plus、awesome-iwb 清单里写的旧仓名 `clover-yan` 会解析到 `clover-tree`），数字相同，取一行即可。许可证一栏是接口的识别结果：`NOASSERTION` 是没识别出来，不等于没有许可证（教师班主任工作台、tldraw、EduForge 都是自写的许可文本）；`none` 是仓库里没有许可证文件。
- `06_readme_digest.txt` 里的计数只用来分档："出题 0"不等于没有这个功能，可能写在别的文档里。判断一个项目有没有某项功能，要看 `07_key_lines.txt` 或 `10_readmes_key/` 里的原文。
- WeduBoard 的几项数字是另外调接口查的，没有单独存文件：默认分支提交数 17、目录树 322 个文件（未截断）、未关闭的 issue 1 个和 PR 2 个、9 个版本（v0.2.0 到 v0.2.8 都发布于 2026-12-17）、贡献者列表为空。
- `09_weduboard_source/weduboard-server-figure-expr.ts` 是第三方仓库里的源码，存档只为核对 README 的说法，不要运行。

## 没有存下来的

- 搜索的原始 JSON（`/tmp/wb/data/gh`、`/tmp/wb/data/gh2`）读完已删；要看原始返回，用 `01`、`01b` 里的查询重跑 `12_repo_queries.sh` 即可。
- 抓下来的 README 共 128 份，只存了 `10_readmes_key/` 里的 32 份；其余的要看，用 `04_shortlist.tsv` 重跑 `15_fetch_readmes.sh`。
- 读 Bing RSS 的搜索脚本（`13_web_search.sh`）这次 6 组查询全部不对题，结果没有存。
- 会话里的临时命令：按正则过滤候选池、把复核结果按入围清单的分组打印、把 awesome-iwb 清单的"屏幕批注与白板软件"一节抽成文本（节选已存，脚本没有存）。

## 重跑

```bash
cd docs/research/playbook
export https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780
./02_verify_repos.sh -f ../data/teacher-whiteboard-exam-tools/04_shortlist.tsv > /tmp/wb-verified.txt
./15_fetch_readmes.sh -f ../data/teacher-whiteboard-exam-tools/04_shortlist.tsv -o /tmp/wb-readmes   # 组名行和空行自己会跳过
python3 -I helpers/readme_digest.py summary /tmp/wb-readmes --kw '出题=出题|变式|命题;组卷=组卷|试卷' oostart/ZhiTi robbinpanda/TeacherDB
python3 -I helpers/readme_digest.py lines /tmp/wb-readmes --pattern '导出|打印' --max 6 seven0x16/chalklee
python3 -I helpers/check_doc_numbers.py ../31-weduboard-similar-projects-top-10.md ../data/teacher-whiteboard-exam-tools/05_verify_repos.txt
```

`15` 的输出目录要给一个新的空目录（里面已有同名文件就不再请求）。`readme_digest.py` 读的目录必须是 `15` 生成的（文件名是把仓名里的 `/` 换成 `_`）。
