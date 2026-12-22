# 子代理提示词 · 13-A 算命 / 占卜仓库 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [13 文档](../../13-problem-first-usecases.md) §3；5 个子代理并行之一 |
| 返回 | 22 次工具调用，约 12.5 分钟，宿主统计 1,036,873 token |
| 主笔复核 | Top 10 星数全部一致 ✔。发现 SoulMatrix 4,681 星对 1 个 fork，比例异常，移出榜单；补入 taibu |
| 监管部分 | 子代理读到网信办原文；主笔随后亲自打开 cac.gov.cn 核对了"借助AI算命、AI占卜等误导欺骗网民，传播迷信思想"一句 ✔ |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题而不是按工具"的 AI use case 调研，需要真实、可复核的数据。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方仓库的代码。
2. 星数必须用 GitHub API 取精确整数：`gh api repos/OWNER/REPO --jq '[.stargazers_count,.full_name,.pushed_at[0:10],.archived,(.license.spdx_id // "none"),.language,(.description // "")]|@tsv'`。发现候选：`gh search repos '关键词' --sort stars --limit 15 --json fullName,stargazersCount,description,pushedAt --jq '.[]|[.stargazersCount,.fullName,.pushedAt[0:10],(.description // "")]|@tsv'`。GitHub 搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒再继续（`gh api repos/X` 是核心 API，不受这个限制）。
3. shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`；按作者筛选用 `--owner NAME`。
4. 读 README：`gh api repos/OWNER/REPO/readme --jq .content | base64 -d | head -60`。
5. 网页：WebSearch 可能限流（429），本任务最多 5 次，遇到 429 等 30 秒再试一次，仍失败就用 WebFetch 直接打开候选 URL，或注明未能搜索。不要调用 mcp__web_reader__webReader（返回体过大）。可用 `curl -sL -m 20 -A 'Mozilla/5.0' URL | grep -o -i '<title[^>]*>[^<]*'` 确认页面存在。
6. 证据标注：`✔` = 你亲自通过 API 读到数据或亲自打开页面读到内容；`○` = 只来自搜索摘要或抓取工具的转述；`?` = 未核实。不得编造星数、日期、URL。
7. 最终报告用中文，正文不超过 700 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目：算命 / 八卦 / 占卜类开源仓库 Top 10（按星数）
要覆盖的子领域：八字、紫微斗数、易经 / 六爻 / 梅花易数、塔罗、占星 / 星盘、起名、风水、面相手相、抽签，以及用 LLM 做的 AI 算命（含 Agent Skill 形态）。

做法：
- 至少 15 组搜索，中英文都要。例如：八字、紫微斗数、算命、占卜、易经、六爻、塔罗、占星、星盘、起名、bazi、ziwei、astrology、tarot、I Ching、divination、fortune telling、natal chart、LLM fortune、AI 算命。也试 topic：astrology、tarot、divination、i-ching、bazi。
- 口径：仓库核心功能是算命 / 占卜 / 命理之一，含为此服务的排盘库、星历绑定库；不含通用天文库、游戏抽卡。
- 每个入榜仓库读 README 前 40 行，确认它做什么、是否用 LLM。
- 另查中国对"AI 算命"的监管口径（例如网信办"清朗"专项行动是否点名 AI 算命、应用商店或微信小程序是否禁止算命类目），最多 3 次搜索，给出处 URL 和标注。

## 报告格式
1. Top 10 表格：排名｜仓库全名｜Stars（精确整数）｜最后推送日期｜子领域｜是否用 LLM｜许可证｜一句话功能｜标注
2. "落榜但值得知道"（≤6 个，同样的列）
3. "口径与排除"（3–5 条）
4. "中国监管"（有出处的条目 + 标注）
5. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **"硬性规则"放最前面，共 7 条。** 子代理拿到的是一个独立、空白的上下文，主笔踩过的坑它一个都不知道——所以把"星数用哪个接口取""shell 是 zsh""不要用 export -f""WebSearch 会限流"直接写进去。后来在 14 文档那轮，又加上了"超过 512KB 的 README 会被截断"。
- **先写规则再写题目。** 规则是所有调研通用的，题目每次不同；这个顺序方便把规则抽成模板复用。
- **口径写得非常具体。** "算命"的边界很模糊：算命排盘库算不算？评测集算不算？天文库算不算？提示词里逐个给了答案，子代理就不会按自己的理解发挥。事后看，评测集 MingLi-Bench 被它正确地放到了落榜。
- **要求同时报"未能核实"。** 这一条让它主动写出了"ziwei-doushu 星数远超同类，不排除刷星"——这句话是主笔后来去查 fork 比例的触发点之一。
- **这一版没有要求报 fork 数。** 所以子代理的表里没有 fork，星数异常是主笔复核时才发现的。第二轮（14 文档）的提示词里改成了"必须同时取 fork 数"。
