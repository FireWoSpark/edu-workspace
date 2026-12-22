# 子代理提示词 · 14-M2 AI 音乐创作仓库 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [14 文档](../../14-music-practice-guitar-ai-creation.md) §4；3 个子代理并行之一 |
| 返回 | 24 次工具调用，约 8.4 分钟，宿主统计 1,119,077 token；29 组搜索，没用 WebSearch |
| 主笔复核 | Top 10 与另列共 18 个仓库的星数、fork 数全部一致 ✔；另查 11 个候选 |
| 主笔改了什么 | 漏了 suno-ai/bark（39,412 星）：它的 README 写明能生成音乐，按口径应入榜——补入第 2，DiffSinger 顺延出榜 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题看"的 AI use case 调研，需要真实、可复核的数据。本轮题目是音乐。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方仓库的代码。
2. 星数必须用 GitHub API 取精确整数，并同时取 fork 数：`gh api repos/OWNER/REPO --jq '[.stargazers_count,.forks_count,.full_name,.pushed_at[0:10],.created_at[0:10],.archived,(.license.spdx_id // "none"),(.description // "")]|@tsv'`。发现候选：`gh search repos '关键词' --sort stars --limit 15 --json fullName,stargazersCount,description,pushedAt --jq '.[]|[.stargazersCount,.fullName,.pushedAt[0:10],(.description // "")]|@tsv'`。搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒（`gh api repos/X` 是核心 API，不受限制）。
3. shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`。
4. 读 README：`gh api -H "Accept: application/vnd.github.raw" repos/OWNER/REPO/readme | head -60`。注意：超过 512KB 的 README 用这条命令会被截断，需要时改用 `gh api repos/OWNER/REPO/readme --jq .sha` 取 sha，再 `gh api repos/OWNER/REPO/git/blobs/<sha> --jq .content | base64 -d`。
5. 本任务以 GitHub 为主，WebSearch 最多 2 次（可能限流 429，遇到就等 30 秒再试一次，仍失败就注明）。不要调用 mcp__web_reader__webReader。
6. 证据标注：`✔` = 你亲自通过 API 读到数据或 README；`○` = 只来自搜索摘要；`?` = 未核实。不得编造星数、日期、URL。
7. 最终报告用中文，正文不超过 700 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目："用 AI 创作音乐"相关开源仓库 Top 10（按星数）
范围四类：
(1) 歌曲 / 音乐生成模型与工具（文本生成音乐、文本生成整首歌、带人声的歌曲）
(2) 歌声合成与 AI 翻唱（singing voice synthesis、singing voice conversion、翻唱）
(3) 让普通人能用的 AI 音乐创作应用或界面（WebUI、ComfyUI 节点、开源的类 Suno 工具）
(4) 歌词生成、伴奏 / 背景音乐生成、做beat
- 排除：只做语音朗读的 TTS（除非明确支持唱歌）、面向开发者的通用音频库、纯数据集。被排在"另列"的要写明原因。
- 做法：至少 15 组搜索，中英文都要。例如：text to music、music generation、song generation、AI music、musicgen、text-to-song、singing voice synthesis、singing voice conversion、AI cover、歌声合成、AI 翻唱、AI 音乐、音乐生成、写歌、歌词生成、伴奏、composer AI。也试 topic：music-generation、text-to-audio、audio-generation、music-ai、singing-voice-conversion。
- 注意甄别：有些仓库只是调用商业 API 的封装（如调用 Suno 的网页工具），要单独标注"封装"还是"模型 / 工具"；星数很高但 fork 极低（星 / fork 比大于 50）的要在标注里写出"比例异常"。
- 每个入榜仓库读 README 前 40 行，确认它做什么、能否本地运行（README 写了才写）。

## 报告格式
1. Top 10 表格：排名｜仓库全名｜Stars｜forks｜最后推送｜类别（1 / 2 / 3 / 4，并写"模型 / 工具 / 封装"）｜许可证｜一句话功能｜能否本地运行｜标注
2. "落榜但值得知道 / 另列"（≤8 个，同样的列，并写明为什么另列）
3. "口径与排除"（3–5 条）
4. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **"注意甄别"这一条是专门为这个题目加的。** AI 音乐方向有两类容易混淆的东西：套着商业 API 的封装（星数可以很高，但模型不在本地），和星数虚高的仓库。提示词要求把"封装 / 模型 / 工具"写进类别列，并规定"星 / fork 比大于 50 要写出比例异常"。它照做了：suno-api 标成封装，NaSuno-SongHumanizer（5,926 星对 8 个 fork）标成比例异常。后者和 13 文档里的 SoulMatrix 是同一个账号。
- **它按规则把 Bark 排除了，但规则本身有缝。** 规则是"只做语音朗读的 TTS 不入，除非明确支持唱歌"。Bark 的 README 说自己是 text-to-speech+，同时写明"能生成音乐""不区分语音和音乐"。子代理把它当成 TTS 排除；主笔复核时读了 README 的 Music 一节，认为它符合"明确支持生成音乐"，于是补入——并在榜上注明它只能生成短片段、2024-08 后没更新。这说明：口径的边界情况，最后还得由主笔一个个看。
- **报告里有一处自相矛盾。** 结论说"第 4 类（歌词 / 伴奏 / beat）无千星级仓库"，同一段又写"musegan 2,048"。主笔按后者写进了文档。小错误，但如果不复核就会照抄进结论。
