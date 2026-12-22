# 子代理提示词 · 13-B "万能下载"仓库 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [13 文档](../../13-problem-first-usecases.md) §4；5 个子代理并行之一 |
| 返回 | 26 次工具调用，约 5.6 分钟，宿主统计 458,809 token；18 组搜索，没用 WebSearch |
| 主笔复核 | Top 10 星数、许可证、归档状态全部一致（偏差不超过 1 星）✔。MediaCrawler 归档删码属实 ✔ |
| 补核 | 子代理只写了"TikTokDownloader 18,138 星"没写组织名；主笔确认现名是 JoeanAmier/TikTokDownloader ✔ |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题而不是按工具"的 AI use case 调研，需要真实、可复核的数据。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方仓库的代码。
2. 星数必须用 GitHub API 取精确整数：`gh api repos/OWNER/REPO --jq '[.stargazers_count,.full_name,.pushed_at[0:10],.archived,(.license.spdx_id // "none"),.language,(.description // "")]|@tsv'`。发现候选：`gh search repos '关键词' --sort stars --limit 15 --json fullName,stargazersCount,description,pushedAt --jq '.[]|[.stargazersCount,.fullName,.pushedAt[0:10],(.description // "")]|@tsv'`。GitHub 搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒再继续（`gh api repos/X` 是核心 API，不受这个限制）。
3. shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`；按作者筛选用 `--owner NAME`。
4. 读 README：`gh api repos/OWNER/REPO/readme --jq .content | base64 -d | head -60`。
5. 网页：本任务以 GitHub 为主，WebSearch 最多 3 次；遇到 429 等 30 秒再试一次，仍失败就注明。不要调用 mcp__web_reader__webReader。
6. 证据标注：`✔` = 你亲自通过 API 读到数据；`○` = 只来自搜索摘要；`?` = 未核实。不得编造星数、日期、URL。
7. 最终报告用中文，正文不超过 700 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目："万能下载"类开源仓库 Top 10（按星数）
"万能下载"指：从几乎任何网站把视频 / 音频 / 图片 / 文本 / 文件下载到本地。覆盖四类：
(1) 通用下载器（如 aria2、Motrix、Gopeed、AB Download Manager）
(2) 多站点解析器（如 yt-dlp、you-get、lux、gallery-dl、cobalt）
(3) 中文平台专项（抖音、快手、小红书、B 站、微博、视频号等，如 MediaCrawler、Douyin_TikTok_Download_API）
(4) 用 AI / 自然语言驱动的下载器或下载类 Agent Skill（如果有）

做法：
- 至少 15 组搜索，中英文都要。例如：downloader、universal downloader、video downloader、youtube downloader、下载器、视频下载、万能下载、抖音下载、小红书下载、B站下载、爬虫 小红书 抖音、download agent skill、skill download video。也试 topic：downloader、video-downloader、youtube-downloader。
- 口径：主功能是下载。不含纯爬虫框架；BT / PT 客户端（qBittorrent 等）和网盘工具不进 Top 10，在"落榜但值得知道"里列出。被 DMCA 下架或已归档的要注明。
- 每个入榜仓库读 README 前 40 行，确认支持的站点范围。

## 报告格式
1. Top 10 表格：排名｜仓库全名｜Stars（精确整数）｜最后推送日期｜类别（通用 / 多站点 / 中文平台 / AI）｜支持什么｜许可证｜是否归档｜标注
2. "落榜但值得知道"（≤8 个，含 BT 客户端、网盘工具，同样的列）
3. "口径与排除"（3–5 条）
4. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **先给分类，再让它找。** "万能下载"是个口语词，没有现成的技术分类。提示词直接给了四类并各举了例子，子代理的工作就变成"把找到的仓库放进这四类"，而不是自己发明分类。
- **明确什么不进榜、去哪里。** BT 客户端、网盘工具星数很高（qBittorrent 42,814 星、alist 50,542 星），不说明的话一定挤进前十。让它们"进落榜表"而不是"删掉"，信息不会丢。
- **举例子有风险，所以写了"如"。** 举例能帮子代理对齐分类，但也可能让它只找例子里的仓库。这份提示词的做法是：例子 + "至少 15 组搜索" + 给出具体的搜索词，强迫它往例子之外找。
- **主动要它标"存疑"。** 它在报告里自己写出了"misterdownloadmanager 建仓 50 天 2.5 万星，未做真实性核查，引用需谨慎"——主笔复核时看到 fork 有 2,108 个，比例正常，才敢保留。
