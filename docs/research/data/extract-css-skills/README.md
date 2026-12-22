# data/extract-css-skills：29 号文档的原始数据

调研日 2026-12-21。所有文件都是只读采集的原始结果，对应 [29 号文档](../../29-extract-css-skills-top-10.md)。脚本在 [playbook](../../playbook/README.md)。没有克隆、安装或运行任何第三方仓库，全部通过 GitHub 接口读文件。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| GitHub 搜索，第一轮 67 组（命名 16 / 来源 18 / 中文 9 / 相邻 8 / README 4 / 代码 12） | `12_repo_queries.sh` | `01_queries_input.tsv`（查询原文）、`02_queries_summary.tsv`（每组命中数） |
| GitHub 搜索，第二轮同义词 28 组 | `12_repo_queries.sh` | `01b_queries_input_round2.tsv`、`02b_queries_summary_round2.tsv` |
| 合成候选池 | `helpers/agg_queries.py` | `03_search_raw.tsv`（888 行）、`03b_search_raw_round2.tsv`（305 行，去重后合计 1,112 个仓库）。**没有表头**，9 列依次是：仓库、星数、fork 数、最后推送、是否归档、许可证、命中的查询组（逗号分隔）、仓库描述（截到 110 字）、代码搜索命中的路径（分号分隔）。没有星 / fork 比和建仓日期，这两个数在 `0X_verify_repos.txt` 的复核结果里 |
| 入围清单 | 手工挑选，按组写 | `04_shortlist.tsv`（89 个仓库；`# ----` 开头是组名） |
| 仓库复核 | `02_verify_repos.sh -f` | `05_verify_repos.txt`（入围的 89 个）、`05b_verify_extra.txt`（追查大合集时补的 23 行，其中 1 行是 404）。每行：星数、fork 数、比例、仓名、最后推送、建仓日期、归档标记、许可证、描述 |
| 列目录树、数 SKILL.md | `07_list_skills.sh -f` | `06_skills_tree.txt`（入围的 89 个）、`06b_skills_tree_extra.txt`（7 个大合集加 awesome-design-md）、`06c_trees_design_giants.txt`（impeccable、Leonxlnx/taste-skill、hallmark 三个仓库里带 style / skills / commands 字样的路径） |
| 定出要读的 SKILL.md | `helpers/skill_paths.py` | `07a_manual_paths.tsv`（多技能仓库手动指定的子技能路径）、`07_skill_paths.tsv`（91 行"仓库 + 路径"：前 79 行是脚本按入围清单生成的，后 12 行是追查时补的） |
| 读 SKILL.md 开头 | `gh api … contents/路径` 加 `helpers/skill_profile.py` | `07_skill_heads.txt`（91 份的字节数、front matter、标题、关键词行） |
| 读 README 开头 | `03_read_readme.sh head` | `08_readme_heads.txt`（15 个没有 SKILL.md 的仓库） |
| 读 impeccable 的 extract 流程 | `gh api` | `09_impeccable_extract.txt`（SKILL.md 命令表里相关两行、`reference/extract.md` 前 60 行、`reference/distill.md` 前 25 行） |

## 读的时候要知道的

- `03_search_raw.tsv` 两份都没有表头行，用脚本读之前先自己定义列名（29 文档那轮第一次解析时把它当有表头，结果命中数是 0）。
- `06_skills_tree.txt` 的写法是**先列路径、后写汇总行**（"某仓库（main 分支）SKILL.md N 个"）。把路径归到仓名下时，要等读到汇总行再认领前面攒下的路径；反过来做会整体错一位。`helpers/skill_paths.py` 就是为此写的。
- `07_skill_heads.txt` 里每份以 `=== 仓库 :: 路径` 开头；`bytes 127` 表示没取到（接口返回的是 404 的报错 JSON）。这份文件里没有 127 字节的条目。
- 目录树里的 SKILL.md 个数不等于技能数：Manavarya09/design-extract 的 25 个里有 24 个是它自己生成的示例（`website/public/gallery/*/.claude/skills/designlang/SKILL.md`）；TerminalSkills/skills 有 1,159 个，hashgraph-online/awesome-codex-plugins 有 5,119 个，都只按关键词筛过。

## 没有存下来的

- 搜索的原始 JSON（`/tmp/cssx-data`、`/tmp/cssx-data2`，各几十 MB）读完已删；要看原始返回，用 `01`、`01b` 里的查询重跑 `12_repo_queries.sh` 即可。
- 网页搜索（WebSearch 工具）没有落盘。
- 会话里的临时命令：把候选池里星数高却没入围的仓库列出来、按描述正则粗筛长尾数量、交叉核对文档表格里的数字与 `05` 的复核结果。做法写在 29 文档 §2 和 playbook 的 README 里。

## 重跑

```bash
cd docs/research/playbook
export https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780
./02_verify_repos.sh -f ../data/extract-css-skills/04_shortlist.tsv
./07_list_skills.sh -f ../data/extract-css-skills/04_shortlist.tsv
python3 -I helpers/skill_paths.py ../data/extract-css-skills/04_shortlist.tsv ../data/extract-css-skills/07a_manual_paths.tsv ../data/extract-css-skills/06_skills_tree.txt
```

第三条按入围清单的顺序打印"仓库 + 路径"，与 `07_skill_paths.tsv` 的前 79 行一致。要读 SKILL.md 的开头，把输出喂给循环：

```bash
while IFS=$'\t' read -r repo sp; do
  printf '=== %s :: %s\n' "$repo" "$sp"
  gh api -H "Accept: application/vnd.github.raw" "repos/$repo/contents/$sp" | python3 -I helpers/skill_profile.py
done < ../data/extract-css-skills/07_skill_paths.tsv
```

循环里的变量不要叫 `path`：在 zsh 里 `path` 和 `PATH` 是绑定的，赋值之后 `sleep`、`wc` 都找不到（`07_list_skills.sh` 的注释里也记了这一点）。
