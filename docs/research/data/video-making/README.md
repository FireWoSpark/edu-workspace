# data/video-making：27 文档的检索与复核原始数据

调研日 2026-12-21。全部由 `gh api` 取得，没有改动。过一段时间重跑同样的查询，和这里的结果对比，就知道哪些工具涨了、停了、改名了。

| 文件 | 是什么 | 行数 |
|---|---|---|
| [01_queries_input.tsv](./01_queries_input.tsv) | 73 组查询的清单：组别（A 通用工具、B 技能、C AI 工作室）、类型（repo 搜仓库、code 搜代码）、查询。可以直接交给 [12 号脚本](../../playbook/12_repo_queries.sh) 重跑 | 73 |
| [02_queries_summary.tsv](./02_queries_summary.tsv) | 每组查询接口给的命中总数，和实际取到的条数 | 73 |
| [03_search_raw.tsv](./03_search_raw.tsv) | 每一条命中：序号、组别、类型、仓库、星数、许可、最后推送、是否归档、描述（截到 95 字符）、命中的文件（代码搜索才有）、查询 | 1,473 |
| [04_shortlist.tsv](./04_shortlist.tsv) | 入围的 106 个仓库，分四组（工具 33、AI 工作室 42、底座模型 7、技能 24）。是 [02 号脚本](../../playbook/02_verify_repos.sh)的输入 | 110 |
| [05_verify_repos.txt](./05_verify_repos.txt) | 106 个仓库的精确复核：星数、fork、星和 fork 的比例、最后推送、建仓日期、归档、许可、描述。文档里的数字都以它为准 | 106 |
| [06_skills_tree.txt](./06_skills_tree.txt) | 31 个仓库里全部 SKILL.md 的路径，以及每个仓库有几个 | 1,158 |
| [07_skill_heads.txt](./07_skill_heads.txt) | 17 个技能的 SKILL.md 开头：name、description 等（description 截到 330 字符） | 65 |
| [08_readme_heads.txt](./08_readme_heads.txt) | 40 个入围仓库的 README 开头：去掉徽章和空行，每个至多 8 行，每行截到 300 字符 | 352 |

73 份检索的原始 JSON（约 22 MB）没有保留，`03_search_raw.tsv` 是由它们合成的，每个命中一行。

## 重跑

```bash
cd docs/research/playbook
./12_repo_queries.sh ../data/video-making/01_queries_input.tsv /tmp/vm-data        # 约 4 分钟；中断后原样重跑会接着做
diff <(cut -f1-5 /tmp/vm-data/summary.tsv) <(cut -f1-5 ../data/video-making/02_queries_summary.tsv)   # 各组命中总数变了多少
python3 -I helpers/agg_queries.py /tmp/vm-data /tmp/vm-pool.tsv 45                   # 合成候选池，去重后按星数排
./02_verify_repos.sh -f ../data/video-making/04_shortlist.tsv > /tmp/vm-verified.txt
python3 -I helpers/show_verified.py /tmp/vm-verified.txt ../data/video-making/04_shortlist.tsv
./07_list_skills.sh heygen-com/hyperframes OpenMontageInc/OpenMontage                # 数某个仓库有几个 SKILL.md
```

## 怎么读

- 星数有两次取值：搜索那一刻（`03`）和复核那一刻（`05`），相差一两个。文档里一律用 `05` 的值。
- 仓库搜索每组只取按星数排的前 20 个，代码搜索每组只取前 50 个文件。命中的仓库超过这些数时，榜外的没有看到。
- 代码搜索的命中总数是文件数，不是仓库数。`filename:SKILL.md video` 命中 435,200 个文件。
- 许可一栏写 `NOASSERTION`，是接口没有认出标准许可，要读许可证原文。27 文档读了五个的原文：Remotion（公司许可）、Cap（AGPLv3，采集模块 MIT）、Hypit（修改版 Apache-2.0）、lemo-opuscar（混合许可）、FFmpeg（LGPL-2.1+）。其余的没有读。
- `none` 是仓库里没有许可证文件。
- 加星时间的接口返回 404（和 12-18 的记录一样），星数真假只能看星和 fork 的比例。
