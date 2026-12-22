# data/skill-creation-ui：25、26 文档的搜索与复核原始数据

调研日 2026-12-20。全部由 `gh api` 取得，没有改动。过一段时间重跑同样的查询，和这里的结果对比，就知道哪些工具涨了、停了、改名了。

| 文件 | 是什么 | 行数 |
|---|---|---|
| [01_search_raw.tsv](./01_search_raw.tsv) | 第一组 16 个查询的搜索结果：仓库、星数、许可、最后推送、描述（截到 95 字符）、命中的查询词 | 192 |
| [02_search_raw.tsv](./02_search_raw.tsv) | 第二组 27 个只搜仓库名的查询，列同上 | 206 |
| [03_readme_features_a.txt](./03_readme_features_a.txt)、[03_readme_features_b.txt](./03_readme_features_b.txt) | [11 号脚本](../../playbook/11_read_readme_features.sh)的输出：20 个仓库各"开头 3 行 + 命中功能词的至多 7 行" | — |
| [04_verify_repos.tsv](./04_verify_repos.tsv) | 22 个仓库经仓库接口的精确复核：星数、fork 数、许可、建仓日期、最后推送、是否归档、描述（入榜的 21 个加 OpenPackage） | 22 |
| [05_search_raw.tsv](./05_search_raw.tsv) | 第三组 15 个查询（向导、表单、schema、genui 等词），列同 01（26 文档用的） | 116 |
| [06_verify_repos.tsv](./06_verify_repos.tsv) | 13 个仓库的精确复核：表单库、生成式界面协议、SkillForge 等（26 文档用的），列同 04 | 13 |

## 重跑

搜索：把 25 文档 §9 列出的查询词逐个交给仓库搜索接口，按星数排。

```bash
gh api -X GET search/repositories -f q='skills-manager in:name' -f sort=stars -f per_page=8 \
  --jq '.items[] | [.full_name, (.stargazers_count|tostring), (.license.spdx_id//"NONE"), .pushed_at[0:10], ((.description//"")[0:95])] | @tsv'
```

读 README：

```bash
cd docs/research/playbook
HEAD=3 LINES=7 WIDTH=170 ./11_read_readme_features.sh xingkongliang/skills-manager refly-ai/refly
```

## 怎么读

- 搜索接口的星数和仓库接口的星数偶尔差几十（同一天里 anthropics/skills 就从 209,996 涨到 210,048）。文档里的数字以 `04_verify_repos.tsv` 为准。
- 搜索只用来发现。名字里带 skill 的结果前 30 名几乎都是技能素材库，界面类工具排在 1,000 到 8,000 星这一段，所以第二组改成只搜仓库名。
- `NONE` 是仓库没有 LICENSE 文件；`NOASSERTION` 是 GitHub 没能把许可证识别成标准许可，要读文件本身（例如 Refly 是 Apache-2.0 加附加条件，cc-haha 是自定许可）。
- `03_` 的输出里，"头"是 README 去掉空行、徽章和 HTML 标签后的开头几行，"命"是命中功能词的行，前面的数字是它在 README 里的行号。
