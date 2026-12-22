# 子代理提示词 · 13-D AI Skill 与 Plugin 开放市场 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [13 文档](../../13-problem-first-usecases.md) §7；5 个子代理并行之一 |
| 返回 | 59 次工具调用，约 15.6 分钟，宿主统计 2,413,668 token——8 个里工具调用最多的一个 |
| 主笔复核 | 12 个开源仓库的星数全部一致 ✔；13 个市场页面全部复测可达性 ✔；页面上的数字抽查 4 处：mcp.so、Glama 的读数与它相近（差几十，页面数字本身在变），dshmarket 对不上（它读 12,000+，主笔抓到 16,186，已在文档里并列并注明口径未确认），ClawHub 两边读的是不同指标 |
| 主笔改了什么 | 它把 awesome-mcp-servers 排在第 1（99,327 星），但那是只列链接的静态目录，不算市场——移到"另列"。它报的"1,397 条"来自被截断的读取，全文是 5,083 条 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题而不是按工具"的 AI use case 调研，需要真实、可复核的数据。用户在中国，调研要兼顾全球和中国的市场。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方代码。
2. 星数必须用 GitHub API 取精确整数：`gh api repos/OWNER/REPO --jq '[.stargazers_count,.full_name,.pushed_at[0:10],.archived,(.license.spdx_id // "none"),(.description // "")]|@tsv'`。发现候选：`gh search repos '关键词' --sort stars --limit 15 --json fullName,stargazersCount,description,pushedAt --jq '.[]|[.stargazersCount,.fullName,.pushedAt[0:10],(.description // "")]|@tsv'`。GitHub 搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒再继续。shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`。
3. 每个入榜网站必须亲自打开并读出它托管什么：优先 WebFetch；超时的可用 `curl -sL -m 25 -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36' URL | grep -o -i '<title[^>]*>[^<]*'` 确认存在。批量检查时把函数写成脚本文件再用 xargs 调用。
4. WebSearch 最多 8 次，可能限流（429）：遇到就等 30 秒再试一次，仍失败就靠已知候选逐个验证 URL 并注明未能搜索。不要调用 mcp__web_reader__webReader（返回体过大）。
5. 规模、是否遵循开放标准、是否可自托管：只在页面写明了才写，否则标 `?`。可达性只写验证到的（"App unavailable in region" = 国内直连被区域限制；403 = 拒绝脚本访问；超时 = 本机访问超时）。
6. 证据标注：`✔` = 你亲自通过 API 读到数据或亲自打开页面读到内容；`○` = 只来自搜索摘要或抓取工具转述；`?` = 未核实。不得编造星数、数字、URL。
7. 最终报告用中文，正文不超过 800 字（表格不计），只给结论和表格。

## 题目：AI Skill 与 Plugin 的开放式市场 Top 10，以及对应网站
范围：公开可浏览、可安装的市场 / 注册表 / 目录，托管或索引 Agent Skills（SKILL.md 开放标准，见 https://agentskills.io）、coding agent 插件（Claude Code plugins、Codex skills、Cursor skills、GitHub Copilot agents / skills 等）、MCP server。
- 既包括厂商官方的（如 Vercel 的 skills.sh、GitHub 的 MCP Registry、各 IDE / agent 的官方插件市场），也包括社区的；中国的也要找（如 TRAE、CodeBuddy、Qoder、Kimi、智谱、魔搭 ModelScope 的 MCP 广场等，由你验证后决定是否够格）。
- 排除：只做资讯的博客；无法确认能公开浏览的内置插件面板（标 ? 后放落榜）。

做法：
- GitHub 侧至少 12 组搜索：skills marketplace、skills registry、plugin marketplace、claude code marketplace、mcp registry、mcp marketplace、agent skills directory、clawhub、技能市场、插件市场、mcp 广场 等；对市场对应的开源仓库取精确星数。
- 排序依据写明（建议：对应开源仓库星数 × 是否公开可浏览 × 是否遵循开放标准；没有装机量数据就如实说是判断）。

## 报告格式
1. Top 10 表格：排名｜名称 + URL｜类型（Skills / Plugins / MCP / 混合）｜运营方｜开源仓库（全名 + 精确星数）｜规模（仅页面给出的数字）｜是否可自托管｜国内可达性｜标注
2. "落榜但值得知道"（≤6 个，同样的列）
3. "排序依据与口径"
4. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **"目录"和"市场"没分清，是我的口径漏洞。** 提示词写的是"市场 / 注册表 / 目录"，并且建议"按对应开源仓库星数"排序。两条合在一起，子代理把星数最高的静态目录排到第 1 是完全按规则办事——错在规则。主笔复核时补了一条口径：只列链接、不能安装的不算市场，把它移到"另列"。
- **"规模只写页面给出的数字"这一条很有效。** 它逼着子代理去 HTML 里找数字，并如实区分"页面写的"和"第三方说的"。主笔复核时才能抽查同一批数字：mcp.so（它读 21,261，主笔抓到 21,263）、Glama（147,188 对 147,205）是页面数字在变；dshmarket（12,000+ 对 16,186）是真的对不上——没有这条规则，这个差异根本不会浮出来。
- **它主动发现了两个行业变化。** Anthropic 的第三方插件仓库正在收缩成官方目录、Smithery 已被收购并关停代理服务。这两条不是提示词问的，是它读 README 和页面时读到的；主笔随后亲自读了 claude-plugins-official 的 README 确认了前一条。
- **它的"1,397 条"是错的，但情有可原。** 它用 raw 媒体类型读了 1.8MB 的 README，拿到的是被截断的前 512KB。主笔第一次数也是 1,397，后来取全文才确认是 5,083。这个坑现在已经写进 [lib.sh](../lib.sh) 的 `readme_full`。
