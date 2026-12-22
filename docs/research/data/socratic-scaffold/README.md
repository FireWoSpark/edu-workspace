# data/socratic-scaffold：30 号文档的原始数据

调研日 2026-12-21。所有文件都是只读采集的原始结果，对应 [30 号文档](../../30-socratic-scaffold-skills-open-source-top-20.md)。脚本在 [playbook](../../playbook/README.md)。没有克隆、安装或运行任何第三方仓库，全部通过 GitHub 接口读文件；论文只读了摘要（来文引用的三篇读了全文）。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| GitHub 搜索，第一轮 106 组（命名 53：搜仓库 39、搜代码 14；来源 29：搜仓库 25、搜 README 4；中文 15；相邻 9） | `12_repo_queries.sh` | `01_queries_input.tsv`（查询原文，三列：组别、类型、查询）、`02_queries_summary.tsv`（每组命中数） |
| GitHub 搜索，第二轮 42 组（补命名 21：搜仓库 16、搜代码 5；科研 12：9、3；阅读 5：3、2；学习科学 4） | `12_repo_queries.sh` | `01b_queries_round2.tsv`、`02b_queries_summary_round2.tsv` |
| 合成候选池 | `helpers/agg_queries.py` | `05_search_raw.tsv`（1,391 行）、`05b_search_raw_round2.tsv`（606 行；两份去重后共 1,901 个仓库）。**没有表头**，9 列依次是：仓库、星数、fork 数、最后推送、是否归档、许可证、命中的查询组（逗号分隔）、仓库描述（截到 110 字）、代码搜索命中的路径（分号分隔）。没有星 / fork 比和建仓日期，这两个数在 `0X_verify_repos.txt` 的复核结果里 |
| 找论文，29 组（OpenAlex 20、arXiv 搜索页 9） | `14_paper_search.sh` | `03_paper_queries.tsv`（三列：组别、引擎、查询）、`04_paper_rows.tsv`（1,004 行，一行一篇，其中 1 行是"0 条命中"的记录） |
| 找论文，补查 4 组（Tutor CoPilot、CodeHelp、Khanmigo、study mode，用来核对被引数） | `14_paper_search.sh` | `03b_paper_queries_extra.tsv`、`04b_paper_rows_extra.tsv`（46 行） |
| 大合集的目录树，数 SKILL.md | `07_list_skills.sh` | `06_skills_tree_collections.txt`（9 个仓库：Jane Street 1 个、GarethManning 503 个、human-skill-tree 68 个、bevibing/tutor-skills 2 个、claude-code-templates 934 个、awesome-codex-plugins 5,119 个、TerminalSkills 1,159 个、claude-skills-collection 0 个、DeepTutor 94 个） |
| 入围清单 | 手工挑选，按组写 | `07_shortlist.tsv`（106 个仓库；`# ----` 开头是组名：开源产品、合集子技能、独立 Skill、研究原型、落选待核、补查） |
| 仓库复核 | `02_verify_repos.sh -f`，撞名的 3 个单独跑 | `08_verify_repos.txt`（109 行 = 入围 106 + 撞名 3，没有 404）。每行：星数、fork 数、比例、仓名、最后推送、建仓日期、归档标记、许可证、描述 |
| 入围仓库的目录树 | `07_list_skills.sh -f` | `09_skills_tree.txt`（99 个仓库的汇总行；"补查"组里的 7 个是列完目录树之后加进清单的，这里没有，它们的子技能路径写在 `10_manual_paths.tsv` 里或只读了 README） |
| 定出要读的 SKILL.md | `helpers/skill_paths.py` | `10_manual_paths.tsv`（35 行，多技能仓库手动指定的子技能路径）、`10_skill_paths.tsv`（80 行"仓库 + 路径"） |
| 读 SKILL.md 开头 | `gh api … contents/路径` 加 `helpers/skill_profile.py` | `11_skill_heads.txt`（80 份的字节数、front matter、标题、关键词行） |
| 读 arXiv 摘要 | 抓 `arxiv.org/abs/编号` 页面的摘要块 | `12_key_abstracts.txt`（16 篇；每篇的标题行以 `=== arXiv:编号` 开头，后面依次是提交日期和标题，用竖线隔开，下一行起是摘要） |
| 文档大量引用的原文 | 论文和产品页：`curl` 抓页面后去掉标签；README 和协议文件：`gh api … contents/路径` 原样存 | `13_cited_sources/`（13 份：来文引用的三篇论文的全文（Critical Inker、SocraticAI 两篇 arXiv，医学写作导师的 PMC 版）和两个产品页（socrat.ai、hisocra.com）的纯文本；DeepTutor 的 README、Academic Research Skills 的 README 和三份苏格拉底协议文件、Lynote 的 README、Jane Street `socratic-tutor/SKILL.md`。只用来核对文档里的引语和数字，不代表最新版本） |
| 正文数字对账 | `helpers/check_doc_numbers.py` | 没有单独文件：文档里带 github 链接的表格行，逐格对 `08_verify_repos.txt`，结果是对上 55 个仓库、0 格不一致 |

## 读的时候要知道的

- `05_search_raw.tsv` 两份、`04_paper_rows.tsv` 两份都没有表头行，用脚本读之前先自己定义列名。
- `04_paper_rows.tsv` 的列依次是：序号、组别、引擎、命中总数、被引数、年份、标题、来源、机构、标识、开放获取。序号就是查询在 `03` 里的行号（01–20 是 OpenAlex，21–29 是 arXiv）；`04b` 的序号对应 `03b`。arXiv 行没有被引数（写 `-`），标识是"编号 加 提交日期"。标题是"（0 条命中）"的行表示这组查询在接口里一条都没命中（`argument mining` 那组）；标题以"读不了这份返回"开头的行是解析失败，这份文件里没有。OpenAlex 只取了 2022 年以后发表的、按被引数排的前 50 篇，所以长尾主题不全。
- `06`、`09` 的写法都是**先列路径、后写汇总行**（"某仓库（main 分支）SKILL.md N 个"）。把路径归到仓名下时，要等读到汇总行再认领前面攒下的路径，反过来做会整体错一位；`helpers/skill_paths.py` 就是为此写的。
- `11_skill_heads.txt` 里每份以 `=== 仓库 :: 路径` 开头；`bytes 127` 表示没取到（接口返回的是 404 的报错 JSON）。这份文件里没有 127 字节的条目。
- `08_verify_repos.txt` 的许可证一栏是 GitHub 接口的识别结果：`NOASSERTION` 是接口没认出来，不等于没有许可证；`none` 是仓库里没有许可证文件。30 文档里把 `none` 写成"无"。
- 目录树里的 SKILL.md 个数不等于技能数：awesome-codex-plugins 的 5,119 个、TerminalSkills 的 1,159 个、claude-code-templates 的 934 个都只按关键词筛过子技能，没有逐个读。

## 没有存下来的

- 搜索的原始 JSON（`/tmp/soc/gh`、`/tmp/soc/gh2`）和论文的原始返回（`/tmp/soc/papers`，JSON 和 HTML）读完已删；要看原始返回，用 `01`、`01b`、`03`、`03b` 里的查询重跑 `12_repo_queries.sh`、`14_paper_search.sh` 即可。
- 其余读过的 SKILL.md 和 README 没有落盘，`11_skill_heads.txt` 里只有开头，例如 `paper-tutor-skills`、`craft-of-research`、`socrates-skill` 的正文。要核对就用 `03_read_readme.sh` 或 `gh api repos/<仓名>/contents/<路径>`。
- 知乎文章是当场读的全文，没有存副本。来文引用的三篇论文和两个产品页的纯文本在 `13_cited_sources/`。
- 网页搜索（WebSearch 工具）没有落盘。
- 会话里的临时命令：把候选池里星数高却没入围的仓库列出来、按描述正则粗筛长尾数量、给 80 份 SKILL.md 的开头出摘要（`11` 就是它的输出）。对账那一步已经整理成 `helpers/check_doc_numbers.py`。

## 重跑

```bash
cd docs/research/playbook
export https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780
./02_verify_repos.sh -f ../data/socratic-scaffold/07_shortlist.tsv
./07_list_skills.sh -f ../data/socratic-scaffold/07_shortlist.tsv
python3 -I helpers/skill_paths.py ../data/socratic-scaffold/07_shortlist.tsv ../data/socratic-scaffold/10_manual_paths.tsv ../data/socratic-scaffold/09_skills_tree.txt
YEAR=2022 PER=50 ./14_paper_search.sh -f ../data/socratic-scaffold/03_paper_queries.tsv -o /tmp/soc-papers   # 29 组，十来分钟，放后台跑
python3 -I helpers/check_doc_numbers.py ../30-socratic-scaffold-skills-open-source-top-20.md ../data/socratic-scaffold/08_verify_repos.txt
```

星数和被引数每天都在变，重跑得到的数会和文档里的不一样；`14` 的输出目录要给一个新的空目录（已存在的序号文件不会再请求）。要读 SKILL.md 的开头，把 `skill_paths.py` 的输出喂给循环：

```bash
while IFS=$'\t' read -r repo sp; do
  printf '=== %s :: %s\n' "$repo" "$sp"
  gh api -H "Accept: application/vnd.github.raw" "repos/$repo/contents/$sp" | python3 -I helpers/skill_profile.py
done < ../data/socratic-scaffold/10_skill_paths.tsv
```

循环里的变量不要叫 `path`：在 zsh 里 `path` 和 `PATH` 是绑定的，赋值之后 `sleep`、`wc` 都找不到（`07_list_skills.sh` 的注释里也记了这一点）。
