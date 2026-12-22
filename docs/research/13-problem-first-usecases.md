# 13 · 按问题看：算命、万能下载、热门领域与技能市场

> 调研日：2026-12-18。星数、归档状态、建仓时间由主笔用 GitHub 仓库 API 逐一复核；合集条目的领域归类、页面的功能描述由 5 个子代理读取后报告。
> 证据标注：`✔` 主笔亲自读到（GitHub API、页面全文、网信办原文）；`○` 子代理读原文后转述，或仅见检索摘要，主笔未复核；`?` 未核实或没找到。
> 相关：[解决自己的问题](./12-solve-own-problem-usecases.md) · [Prompt → Skill → Agent 教程盘点](./11-prompt-skill-agent-tutorials.md) · [GitHub 榜单](./01-github-top-repos.md) · [中国特殊情况](./08-china-context.md)

## 1. 结论先行

1. **四个问题都有真实、活跃的开源或网站可对应，但"热"的形态各不相同。** 算命热在"代码排盘 + 模型解读"的 Skill；万能下载热在 yt-dlp 生态；热门领域是"教程热、开源弱"；市场是"两个开放标准 + 少数几个注册表"。
2. **算命：中式命理主导，LLM 形态集中爆发。** 紫微斗数排盘引擎 ziwei-doushu 21,482 星居首；Top 10 里 5 个是 LLM 形态的 Skill 或 Agent，共同做法是脚本确定性排盘、模型只做解读 ✔。中国监管已明确点名"AI 算命、AI 占卜"（网信办 2025-04-30 ✔）。
3. **万能下载：yt-dlp 一家独大。** 216,362 星；Top 10 里 5 个是多站点解析器或其图形界面。中文平台专项最高约 2.2 万星，而星数最高的 MediaCrawler（71,904 星）已归档并删除全部代码 ✔。没有独立的"AI 下载器"高星项目 ○。
4. **热门领域：跨合集出现最多的是求职招聘和法律合同（6 个合集都有）。** 但"出现度高"不等于"开源热"：法律、教育、健康、电商、房产在合集里常见，开源代表仓库却只有 83–938 星 ✔。
5. **网站：从国内能直连验证到的集中在通用助手、搜索、文档 / PPT、图像视频、设计。** Top 20 领域里的求职、理财、旅行、社媒运营等，本轮没有验证到代表网站，是缺口。
6. **市场：Skill 与 Plugin 市场建在 SKILL.md 和 MCP 两个开放标准之上。** 开源市场里星数最高的是 Anthropic 官方插件仓库（50,131）、Vercel 的 skills.sh（44,103）、官方 MCP Registry（7,581）；中国侧有腾讯 SkillHub、魔搭 MCP 广场与技能中心、DeepSeek Harness 插件市场 ✔。
7. **星数会被污染。** 算命榜原本排第 2 的 SoulMatrix 有 4,681 星却只有 1 个 fork（入榜仓库约为 5–7 星 / fork），已移出榜单 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 为什么"按问题看" | 不按"用什么工具"分类，按"用户想解决什么问题"分类 |
| 算命 | 仓库核心功能是算命、占卜、命理之一，含排盘库、历法库、星历库。评测集、通用天文库、游戏抽卡不进 Top 10 |
| 万能下载 | 主功能是从网络下载到本地。BT / PT 客户端、网盘工具、纯爬虫框架不进 Top 10 |
| 容易关注的领域 | 释义为"在 use case 合集里出现得多、且普通人日常会用到的领域"。排序规则见 §5 |
| 市场 | 公开可浏览、可安装或订阅，基于 SKILL.md、MCP 或开放源码的注册表。只列链接的静态目录不算市场 |
| 怎么排 | 算命、下载、市场按 GitHub 星数；领域按"跨合集出现数 → 代表仓库最高星数"；网站是判断（没有流量数据） |
| 方法 | 5 个子代理分头检索（GitHub 搜索合计 70 组以上）；主笔复核约 80 个仓库的 API 数据、5 个大合集的条目数、44 个网站的可达性 |

## 3. 算命 / 八卦 / 占卜仓库 Top 10

| # | 仓库 | Stars | 最后推送 | 子领域 | 用 LLM | 许可证 | 一句话功能 |
|---|---|---|---|---|---|---|---|
| 1 | [Renhuai123/ziwei-doushu](https://github.com/Renhuai123/ziwei-doushu) | 21,482 | 2026-12-15 | 紫微斗数 | 否 | MIT | 紫微斗数开源排盘引擎，基于倪海厦《天纪》体系，含排盘算法、四化系统、格局知识库、古籍原文数据 ✔ |
| 2 | [SylarLong/iztro](https://github.com/SylarLong/iztro) | 4,568 | 2026-12-17 | 紫微斗数 | 否 | MIT | 多语言轻量级紫微斗数排盘 JavaScript 库 ✔ |
| 3 | [jinchenma94/bazi-skill](https://github.com/jinchenma94/bazi-skill) | 4,459 | 2026-12-11 | 八字 | 是 | MIT | 四柱八字命理分析 Skill ✔；脚本排盘、模型解读，附九本典籍 ○ |
| 4 | [FANzR-arch/Numerologist_skills](https://github.com/FANzR-arch/Numerologist_skills) | 2,354 | 2026-12-06 | 奇门遁甲 / 紫微 / 八字 | 是 | MIT | "给赛博半仙戴上紧箍咒"：减少幻觉、固定排盘步骤的术数 AI skills 工程框架 ✔ |
| 5 | [6tail/lunar-javascript](https://github.com/6tail/lunar-javascript) | 1,782 | 2026-12-09 | 农历 / 黄历 | 否 | MIT | 农历、老黄历库：干支、八字、五行、十神、每日宜忌、吉神方位 ✔ |
| 6 | [china-testing/bazi](https://github.com/china-testing/bazi) | 1,643 | 2026-09-04 | 八字 | 否 | 无 | Python 八字排盘软件，另有合婚、风水功能及手相教程 ✔ |
| 7 | [CNWU16/vedic-astro-skills](https://github.com/CNWU16/vedic-astro-skills) | 1,080 | 2026-12-05 | 吠陀占星 | 是 | AGPL-3.0 | 吠陀占星 AI 分析工具包，支持所有可挂载 Skill 的平台 ✔ |
| 8 | [dreamhunter2333/chatgpt-tarot-divination](https://github.com/dreamhunter2333/chatgpt-tarot-divination) | 1,044 | 2026-12-18 | 塔罗 / 紫微 / 八字 / 起名 / 解梦 | 是 | MIT | AI 算命占卜平台，支持多轮追问对话与签文长图分享 ✔ |
| 9 | [6tail/lunar-java](https://github.com/6tail/lunar-java) | 991 | 2026-12-10 | 农历 / 黄历 | 否 | MIT | lunar 系列的 Java 版本 ✔ |
| 10 | [hhszzzz/taibu](https://github.com/hhszzzz/taibu) | 865 | 2026-12-17 | 多体系命理 | 是 | 未声明标准许可证 | 命理分析 Agent，涵盖八字、紫微、六爻、梅花、奇门、占星、塔罗、面 / 手相等，支持 MCP 和 Skills ✔ |

**移出榜单（星数存疑）**

| 仓库 | Stars | fork | 说明 |
|---|---|---|---|
| [AhmadHassan-BTed/SoulMatrix](https://github.com/AhmadHassan-BTed/SoulMatrix) | 4,681 | 1 | 西方"命运矩阵"灵数占卜的直播解读仪表盘，2026-06-24 建仓，无许可证 ✔。4,681 星对 1 个 fork，比例异常；这是间接证据，加星时间本次没能查到（接口返回 404，见 §11）。同一账号的另一个仓库 NaSuno-SongHumanizer 是 5,926 星对 8 个 fork，比例同样异常（见 [14 文档](./14-music-practice-guitar-ai-creation.md) §4）✔ |

**落榜但值得知道**

| 仓库 | Stars | 子领域 | 说明 |
|---|---|---|---|
| [DestinyLinker/MingLi-Bench](https://github.com/DestinyLinker/MingLi-Bench) | 2,670 | LLM 命理评测 | 评测 LLM 八字、紫微水平的基准集 ✔；用 160 道全球算命师大赛真题 ○。是评测，不是算命工具，不进 Top 10 |
| [aloistr/swisseph](https://github.com/aloistr/swisseph) | 769 | 星历 | Swiss Ephemeris 官方源码，西方占星软件的事实标准星历库 ✔ |
| [g-battaglia/kerykeion](https://github.com/g-battaglia/kerykeion) | 749 | 西方占星 | Python 占星计算与 SVG 星盘图生成库 ✔ |
| [NanBox/PiPiName](https://github.com/NanBox/PiPiName) | 724 | 起名 | 根据三才五格和古诗文给宝宝起名 ✔ |
| [voidforall/fengshui.skill](https://github.com/voidforall/fengshui.skill) | 677 | 风水 | 玄空飞星、八宅、择日的 Claude Code Skill ✔ |
| [6tail/lunar-python](https://github.com/6tail/lunar-python) | 711 | 农历 / 黄历 | lunar 系列的 Python 版本 ✔ |

观察：
- 头部集中在中式命理（紫微斗数、八字），西方占星、塔罗头部仓库星数低一个量级。
- 第 5、9 名是同一套历法库的两种语言版本；合并算 1 个的话，递补 swisseph（769 星）。
- 易经、六爻、抽签、面相的头部仓库只有几百星（子代理报告 ichingshifa 321 星、liu-yao-divining 351 星 ○，主笔未复核）。

## 4. "万能下载"仓库 Top 10

| # | 仓库 | Stars | 最后推送 | 类别 | 支持什么 | 许可证 |
|---|---|---|---|---|---|---|
| 1 | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 216,362 | 2026-12-17 | 多站点 | 功能丰富的命令行音视频下载器，事实标准 ✔ | Unlicense |
| 2 | [ytdl-org/youtube-dl](https://github.com/ytdl-org/youtube-dl) | 141,797 | 2026-11-28 | 多站点 | YouTube 及其他视频站 ✔；已被 yt-dlp 取代 ○ | Unlicense |
| 3 | [agalwood/Motrix](https://github.com/agalwood/Motrix) | 59,775 | 2026-12-17 | 通用 | 全功能下载管理器 ✔ | 未声明标准许可证 |
| 4 | [soimort/you-get](https://github.com/soimort/you-get) | 56,833 | 2026-11-15 | 多站点 | 抓取网页媒体的下载器 ✔ | 未声明标准许可证 |
| 5 | [imputnet/cobalt](https://github.com/imputnet/cobalt) | 48,029 | 2026-04-06 | 多站点 | 贴链接即下载的网页工具，"best way to save what you love" ✔ | AGPL-3.0 |
| 6 | [aria2/aria2](https://github.com/aria2/aria2) | 43,843 | 2026-06-25 | 通用 | 轻量多协议下载工具，众多图形界面的内核 ✔ | GPL-2.0 |
| 7 | [iawia002/lux](https://github.com/iawia002/lux) | 31,879 | 2026-03-29 | 多站点 | Go 写的视频下载库和命令行工具 ✔ | MIT |
| 8 | [JunkFood02/Seal](https://github.com/JunkFood02/Seal) | 31,725 | 2026-11-25 | 多站点图形界面 | Android 上的视频 / 音频下载器，基于 yt-dlp ✔ | GPL-3.0 |
| 9 | [GopeedLab/gopeed](https://github.com/GopeedLab/gopeed) | 30,111 | 2026-12-18 | 通用 | HTTP、BT、磁力、HLS、FTP、ed2k 下载管理器 ✔ | GPL-3.0 |
| 10 | [spotDL/spotify-downloader](https://github.com/spotDL/spotify-downloader) | 27,198 | 2026-12-06 | 音乐专项 | 下载 Spotify 歌单，音源取自 YouTube ✔；单一场景，不算"万能" | MIT |

**落榜但值得知道**

| 仓库 | Stars | 状态 | 类别 | 说明 |
|---|---|---|---|---|
| [NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler) | 71,904 | **已归档** | 中文平台 | 小红书、抖音、快手、B 站、微博采集；仓库描述写明"已永久停止维护，所有历史代码已彻底删除" ✔ |
| [AlistGo/alist](https://github.com/AlistGo/alist) | 50,542 | — | 网盘聚合 | 多存储聚合的文件列表程序 ✔ |
| [qbittorrent/QBittorrent](https://github.com/qbittorrent/QBittorrent) | 42,814 | — | BT 客户端 | ✔ |
| [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3) | 25,914 | — | 通用 | 国产多线程下载器 ✔ |
| [anefzaoui/misterdownloadmanager](https://github.com/anefzaoui/misterdownloadmanager) | 25,484 | — | 通用 | Rust 写的下载管理器；2026-10-29 建仓，50 天 2.5 万星，fork 2,108 ✔ |
| [xifangczy/cat-catch](https://github.com/xifangczy/cat-catch) | 23,710 | — | 浏览器嗅探 | 猫抓：浏览器资源嗅探扩展 ✔ |
| [Evil0ctal/Douyin_TikTok_Download_API](https://github.com/Evil0ctal/Douyin_TikTok_Download_API) | 21,968 | — | 中文平台 + AI | 抖音、TikTok 无水印视频下载 API，支持 AI agent 通过 MCP 调用 ✔ |
| [putyy/res-downloader](https://github.com/putyy/res-downloader) | 21,944 | — | 中文平台 | 视频号、小程序、抖音、快手、小红书、直播流等资源下载 ✔ |
| [mikf/gallery-dl](https://github.com/mikf/gallery-dl) | 20,922 | — | 多站点（图片） | 从多个图站下载图片合集的命令行工具 ✔ |
| [JoeanAmier/TikTokDownloader](https://github.com/JoeanAmier/TikTokDownloader) | 18,138 | — | 中文平台 | 抖音 / TikTok 作品下载与数据采集工具 ✔ |
| [alexta69/metube](https://github.com/alexta69/metube) | 15,506 | — | 多站点网页界面 | yt-dlp 的自托管网页界面 ✔ |
| [nilaoda/BBDown](https://github.com/nilaoda/BBDown) | 13,807 | **已归档** | 中文平台 | 命令行哔哩哔哩下载器 ✔ |

观察：
- AI 与下载的结合目前是"给传统下载器加 MCP 接口"（如 Douyin_TikTok_Download_API 的描述 ✔），没有独立的"AI 下载器"高星项目 ○。
- 中文平台专项仓库的星数比英文同类低一到两个量级，且星数最高的两个（MediaCrawler、BBDown）都已归档 ✔。
- 用榜首的 yt-dlp 下载 X 上某个账号的视频推文，实测做法见 [use-cases/01](../../use-cases/01-x-account-videos.md)（以 @aimusheng 为例，2026-12-20；下载这一步不用登录，找推文地址要登录）。

## 5. 热门领域 Top 20（从 use case 合集里抽取）

合集简称：**LLM** = Shubhamsaboo/awesome-llm-apps；**AIA** = Arindam200/awesome-ai-apps；**PC** = f/prompts.chat；**CS1** = ComposioHQ/awesome-claude-skills；**CS2** = travisvn/awesome-claude-skills；**E2B** = e2b-dev/awesome-ai-agents；**MCP** = punkpeye/awesome-mcp-servers。

排序规则：先按领域在几个合集里出现，相同再按代表仓库最高星数。领域归类由子代理逐条判读（○），代表仓库星数由主笔复核（✔）。"属性"一栏：消费级指普通人日常会用，专业级指偏工作场景。

| # | 领域 | 出现于 | 属性 | 代表开源仓库（Stars） | AI 在做什么 |
|---|---|---|---|---|---|
| 1 | 求职 / 招聘 | LLM、AIA、PC、CS1、E2B、MCP | 消费级 | [feder-cr/Jobs_Applier_AI_Agent](https://github.com/feder-cr/Jobs_Applier_AI_Agent)（32,882） | 自动搜岗、自动投递简历 ○ |
| 2 | 法律服务 / 合同审阅 | LLM、AIA、PC、CS1、E2B、MCP | 专业级 | [sboghossian/master-claude-for-legal](https://github.com/sboghossian/master-claude-for-legal)（83） | NDA 分诊、合同条款风险分析 ○ |
| 3 | 浏览器自动化 | LLM、AIA、CS1、CS2、MCP | 通用能力 | [browser-use/browser-use](https://github.com/browser-use/browser-use)（123,802） | 用自然语言驱动真实浏览器办事 ○ |
| 4 | 个人理财 / 投资 | LLM、AIA、PC、E2B、MCP | 消费级 | [openbq-org/OpenBB](https://github.com/openbq-org/OpenBB)（76,451）；[virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund)（65,148） | 面向分析师和 AI agent 的开放数据平台；AI 对冲基金团队 ✔ |
| 5 | 销售 / 营销 / 竞品情报 | LLM、AIA、CS1、E2B、MCP | 专业级 | [twentyhq/twenty](https://github.com/twentyhq/twenty)（62,380） | "为 AI 设计的开源 Salesforce 替代品" ✔ |
| 6 | 社交媒体运营 | LLM、AIA、PC、CS1、MCP | 消费级 | [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)（44,078） | agentic 社媒定时发布工具 ✔ |
| 7 | 个人助理 / 日程 / 邮箱 | LLM、AIA、CS1、E2B、MCP | 消费级 | [khoj-ai/khoj](https://github.com/khoj-ai/khoj)（38,479） | AI 第二大脑，见 12 文档 |
| 8 | 数据分析 / SQL 问答 | LLM、AIA、CS1、E2B、MCP | 专业级 | [OtterMind/Chat2DB](https://github.com/OtterMind/Chat2DB)（28,372） | 本地优先的数据库客户端与 SQL 工作区 ✔ |
| 9 | 旅行规划 | LLM、AIA、PC、E2B、MCP | 消费级 | [liketrek/TREK](https://github.com/liketrek/TREK)（16,420） | 开源旅行规划器：协作、预订、预算 ✔ |
| 10 | 写作 / 内容创作 | LLM、AIA、PC、CS1、E2B | 消费级 | [LostRuins/koboldcpp](https://github.com/LostRuins/koboldcpp)（12,561） | 本地运行小说生成模型的运行时 ✔ |
| 11 | 教育学习 / 辅导 | LLM、AIA、PC、E2B、MCP | 消费级 | [plastic-labs/tutor-gpt](https://github.com/plastic-labs/tutor-gpt)（938） | 基于心智理论推理的 AI 家教 ✔ |
| 12 | 音视频 / 图像生成处理 | LLM、CS1、CS2、MCP | 消费级 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI)（151,824） | 模块化扩散模型图形界面、API 与后端 ✔ |
| 13 | 文档问答 / RAG | LLM、AIA、CS1、MCP | 专业级 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow)（95,657） | agent 原生的检索增强生成引擎 ✔ |
| 14 | 深度研究 / 调研 | LLM、AIA、CS1、E2B | 消费级 | [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)（31,223） | 对任意数据做深度研究的自主 agent ✔ |
| 15 | 游戏 / 娱乐 | LLM、PC、MCP | 消费级 | [a16z-infra/ai-town](https://github.com/a16z-infra/ai-town)（10,933） | 可部署的 AI 小镇起步套件 ✔ |
| 16 | 医疗 | LLM、AIA、MCP | 专业级 | [Project-MONAI/MONAI](https://github.com/Project-MONAI/MONAI)（8,923） | 医疗影像 AI 工具包 ✔ |
| 17 | 播客 / 新闻简报 | LLM、AIA、MCP | 消费级 | [souzatharsis/podcastfy](https://github.com/souzatharsis/podcastfy)（6,904） | 把多模态内容转成播客的开源 NotebookLM 替代品 ✔ |
| 18 | 健康 / 健身 | LLM、PC、MCP | 消费级 | [thetahealth/ironm](https://github.com/thetahealth/ironm)（515） | 读取训练、饮食、睡眠数据的 AI 健身教练 ✔ |
| 19 | 房产 | LLM、PC、MCP | 专业级 | [brightdata/real-estate-ai-agent](https://github.com/brightdata/real-estate-ai-agent)（162） | 用 AI 把房源数据提取成结构化 JSON ✔ |
| 20 | 电商 / 购物比价 | AIA、E2B、MCP | 消费级 | [Shopify/claude-for-commerce-examples](https://github.com/Shopify/claude-for-commerce-examples)（156） | 商店购物 agent 的示例实现 ✔ |

**开发者专属领域**（出现得更多，但不是普通人的日常，单列）

| 领域 | 出现于 | 代表仓库（Stars） |
|---|---|---|
| 编码代理 / 结对编程 | 全部 7 个合集 | [Aider-AI/aider](https://github.com/Aider-AI/aider)（50,508） |
| MCP / 技能开发基建 | LLM、AIA、CS1、CS2、MCP | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)（92,982） |
| 代码审查 / PR | LLM、AIA | [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent)（17,131） |
| 测试 / QA | CS1、AIA、LLM | [anthropics/skills](https://github.com/anthropics/skills)（见 11 文档） |
| 运维 / 告警 | LLM、AIA、MCP | [keephq/keep](https://github.com/keephq/keep)（12,637） |
| Agent 框架与教程 | LLM、AIA、E2B | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)（62,007） |
| 数据库接入 | MCP、AIA、CS1 | [supabase/mcp](https://github.com/supabase/mcp)（3,062） |
| 安全 / 渗透测试 | CS1、MCP、AIA | [trailofbits/skills](https://github.com/trailofbits/skills)（9,023） |

**各合集规模**

| 合集 | 规模 | 核实 |
|---|---|---|
| MCP（awesome-mcp-servers） | 5,083 条，60 个三级标题 | ✔ 主笔取全文数（README 1,848,335 字节） |
| PC（prompts.chat） | 3,295 条角色提示词 | ○ 子代理数；主笔未复核 |
| CS1（ComposioHQ/awesome-claude-skills） | 194 行链接（其中顶层 184） | ✔ 主笔数；子代理数 164 ○ |
| AIA（awesome-ai-apps） | 162 条 | ✔ 主笔数与子代理 157 接近 |
| LLM（awesome-llm-apps） | README 自称 100+，17 个三级标题 | ✔ 主笔数；子代理逐条数 128 条、19 类 ○ |
| E2B（awesome-ai-agents） | 223 个二级标题，630 行顶层链接 | ✔ 主笔数；子代理数 215 个 agent 条目 ○；合集偏旧 ○ |
| CS2（travisvn/awesome-claude-skills） | 29 条、8 类 | ○ 子代理数 |

观察：
- "出现度高、开源也热"：浏览器自动化、音视频生成、文档问答、理财。
- "出现度高、开源弱"：法律（83 星）、教育（938 星）、健康（515 星）、房产、电商。这些领域的关注被商业产品和教程接住了，不是独立开源项目。教育类的开源代表不在这几个合集里，见 01 文档的 AI 辅导榜单。

## 6. 同类 use case 网站 Top 10

没有流量数据，排序是判断：大众日常使用频次 × 该领域的代表性，一个领域最多 1 个。海外站多数从本机直连超时，按可达性与证据可靠度降权，所以榜单偏国内站。

| # | 网站 | 领域 | 做什么 | 免费 / 付费 | 国内可达性 | 标注 |
|---|---|---|---|---|---|---|
| 1 | [豆包](https://www.doubao.com) | 中文通用助手 | 字节跳动旗下 AI 智能助手 ✔；写作、文案、翻译、编程 ○ | 页面称登录即可免费使用 ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 2 | [ChatGPT](https://chatgpt.com) | 全球通用助手 | 问答、写作、图像、语音、深度研究 ○ | "免费可用；Plus $20/月"（官方帮助页）○ | 本机直连超时 ✔ | 内容来自官方帮助页 ○ |
| 3 | [秘塔AI搜索](https://metaso.cn) | AI 搜索 | "秘塔AI搜索"；没有广告、直达结果 ○ | 页面写"免费使用" ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 4 | [夸克](https://quark.cn) | 学习辅助 / 文档 | "夸克_AI旗舰应用官网" ✔；扫描识别、AI 文件总结 ○ | 页面未标价格 ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 5 | [WPS AI](https://ai.wps.cn) | 文档 / PPT | PPT 一键生成、AI 写作文档、AI 表格处理 ✔ | 有会员入口，未标价格 ○ | 直连 200 ✔ | ✔ 标题 |
| 6 | [即梦AI](https://jimeng.jianying.com) | 图片生成 | "即梦AI - 即刻造梦" ✔；AI 绘画与视频、社区 ○ | 每日登录送免费积分，会员付费 ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 7 | [可灵AI](https://klingai.com) | 视频生成 | "可灵AI - AI创意生产力平台" ✔；动作控制、首尾帧 ○ | 页面未标价格 ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 8 | [美图设计室](https://design.meitu.com) | 照片编辑 / 设计 | "免费AI设计工具，支持AI PPT、AI海报、AI商品图在线设计制作" ✔ | 页面写"免费" ✔ | 直连 200 ✔ | ✔ 标题 |
| 9 | [通义听悟](https://tingwu.aliyun.com) | 会议纪要 / 音视频笔记 | "通义听悟-你的工作学习AI助手" ✔；整理会议记录、语音翻译 ○ | 页面写"免费体验" ○ | 直连 200 ✔ | ✔ 标题；○ 功能 |
| 10 | [Duolingo](https://www.duolingo.com) | 语言学习 | 游戏化语言学习 ○ | 页面写 "100% free" ○ | 直连 200 ✔；应用商店可用性 `?` | ✔ 可达；○ 功能 |

**落榜但值得知道**：[Kimi](https://kimi.moonshot.cn)（"K3.1 Pro 上线，编程与智能体任务全面升级" ✔）、[DeepSeek](https://chat.deepseek.com)（✔ 可达）、[海螺视频](https://hailuoai.com)（"每个想法都是一部大片" ✔）、[Otter](https://otter.ai)（"AI Notetaker, Transcription, Insights" ✔）。NotebookLM 的"已更名"说法只见于一条搜索摘要 `?`，官方页本机打不开。

**use case 目录站**：[AI工具集](https://ai-bot.cn)（"1000+ AI工具集合" ✔）、[Futurepedia](https://www.futurepedia.io)（✔ 可达）、[aitools.fyi](https://aitools.fyi)（✔ 可达）。There's An AI For That、Toolify 拒绝脚本访问（403）✔。

**与 §5 的对应关系**：Top 20 领域里，本轮验证到对应网站的有个人助理（豆包、ChatGPT、Kimi、DeepSeek）、深度研究（秘塔）、教育学习（夸克，偏扫描和文档）、音视频图像（即梦、可灵、美图设计室）。求职、法律、理财、销售、社媒运营、数据分析、旅行、写作、文档问答、游戏、医疗、播客、健康、房产、电商都没有验证到代表网站。理财（同花顺问财）和旅行（马蜂窝）的页面是动态渲染，没读到内容。

## 7. AI Skill 与 Plugin 开放市场 Top 10

排序规则：按对应开源仓库的星数；没有开源仓库的排在后面，标"判断席位"。

| # | 市场 | 类型 | 运营方 | 开源仓库（Stars） | 规模 | 国内可达性 | 标注 |
|---|---|---|---|---|---|---|---|
| 1 | [Claude 官方插件目录](https://claude.ai/plugins) | Plugins | Anthropic | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)（50,131） | 区域限制，未读到 `?` | 本机返回 302；子代理实测跳转 region-unavailable ○ | 仓库 README 写明只托管 Anthropic 自家插件，第三方插件统一在 claude.ai/directory/manage 提交、由 claude.ai/plugins 提供 ✔ |
| 2 | [skills.sh](https://skills.sh) | Skills | Vercel | [vercel-labs/skills](https://github.com/vercel-labs/skills)（44,103） | 累计安装 1,767,661、支持 20 个 agent ○ | 200 ✔ | "The Agent Skills Directory" ✔；`npx skills add` ✔ |
| 3 | [wshobson/agents](https://github.com/wshobson/agents) | Plugins + Skills | 个人 | 同左（43,900） | 94 插件 / 199 agents / 186 skills / 103 命令 ○ | GitHub API ✔ | 仓库本身就是 marketplace，一处编写、适配多类 harness ✔ |
| 4 | [Composio](https://mcp.composio.dev) | MCP | Composio | [ComposioHQ/composio](https://github.com/ComposioHQ/composio)（31,637） | "1000+ toolkits" ✔ | 200 ✔ | "MCP and API Integrations for AI Agents" ✔ |
| 5 | [DSH Plugin Market](https://dshmarket.com) | Plugins | DeepSeek Harness 生态社区 | [dsh-market/dsh-market](https://github.com/dsh-market/dsh-market)（15,007） | 页面出现 16,186 ✔；子代理读到 12,000+ 插件 ○ | 200 ✔ | "DeepSeek Harness (DSH) Plugin Market"；浏览、搜索、一键安装 ✔ |
| 6 | [ClawHub](https://clawhub.ai) | Skills + Plugins | OpenClaw 基金会 ○ | [openclaw/clawhub](https://github.com/openclaw/clawhub)（9,596） | API 翻页 ≥3,977 skills ○；页面出现 9,417、8,271 installs ✔ | 200 ✔ | "Skill + Plugin Registry for OpenClaw" ✔ |
| 7 | [官方 MCP Registry](https://registry.modelcontextprotocol.io) | MCP | MCP 社区项目 | [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry)（7,581） | 页面动态加载，未读到数字 `?` | 200 ✔ | "Official MCP Registry" ✔；社区驱动的注册表服务 ✔ |
| 8 | [mcp.so](https://mcp.so) | MCP 目录 | ThinkAny LLC ○ | [chatmcp/mcpso](https://github.com/chatmcp/mcpso)（2,127） | 页面出现 21,263 与 398 ✔；子代理读 21,261 servers / 398 clients / 279 skills ○ | 200 ✔ | 独立社区目录，不是官方注册表 ○ |
| 9 | [腾讯 SkillHub](https://skillhub.cn) | Skills | 腾讯 ○ | 无开源仓库 | 页面数字为占位；社区称 70,000+ 技能 ○ | 200 ✔ | "专为中国用户优化的 AI Skills 社区" ✔；判断席位 |
| 10 | [魔搭 MCP 广场](https://modelscope.cn/mcp) + [Skills 技能中心](https://modelscope.cn/skills) | MCP + Skills | 阿里魔搭 | 无开源仓库 | 未渲染出数字 `?` | 200 ✔ | 页面标题 ✔；判断席位 |

**另列：目录类（只列链接，不是市场）**

| 名称 | Stars / 规模 | 说明 |
|---|---|---|
| [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 99,327 星；5,083 条 ✔ | 星数最高的 MCP 索引，静态目录 |
| [Glama](https://glama.ai/mcp/servers) | 标题写 "147,205 in the Glama Registry" ✔ | 聚合注册量最大 ○；未开源 ○ |

**落榜但值得知道**

| 名称 | 说明 |
|---|---|
| [CodeBuddy 插件市场](https://cnb.cool/codebuddy/marketplace) | 腾讯；托管在 CNB 平台，200 ✔ |
| [iflytek/skillhub](https://github.com/iflytek/skillhub) | 5,576 星 ✔；"面向企业的自托管开源 agent skill 注册表" ✔；没有公开市场站 ○ |
| [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) | 5,016 星 ✔；描述写明是只读镜像，提交入口已迁移 ✔ |
| Docker MCP Catalog | 仓库 docker/mcp-registry 已归档（602 星）✔ |
| Smithery | 子代理报告：代理与托管身份服务于 2026-10-31 关停 ○ |
| PulseMCP | 拒绝脚本访问（403）✔ |

## 8. 对子代理报告的更正

| 子代理说法 | 主笔复核结果 |
|---|---|
| SoulMatrix 4,681 星，算命榜第 2 | 星数属实，但 fork 只有 1 个；移出榜单 ✔ |
| awesome-mcp-servers 条目数：一份报 5,083，一份报 1,397 | 5,083 正确。1,397 是读取被截断在 512KB 时数出来的；全文 1,848,335 字节 ✔ |
| ComposioHQ/awesome-claude-skills 164 条 | 主笔数 194 行链接（顶层 184）✔，口径差异未消除 |
| e2b-dev/awesome-ai-agents 215 条 | 主笔数 223 个二级标题、630 行顶层链接 ✔，子代理数的是 agent 条目 |
| "TikTokDownloader 18,138 星"（未写组织名） | 仓库现名 JoeanAmier/TikTokDownloader ✔ |
| 同花顺问财、马蜂窝可作为理财、旅行的代表网站（主笔自己补查的两个候选，不是子代理的结论） | 页面动态渲染，没读到内容，不采纳 |
| 可灵"页面未标价格"等页面细节 | 与主笔抓取的标题一致；功能细节仍是 ○ |

## 9. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 星数会被污染 | SoulMatrix 4,681 星对 1 个 fork ✔。看榜单要配 fork 比例；本次加星时间接口不可用，无法直接验证 |
| "教程热"不等于"开源热" | 法律、教育、健康、电商、房产在合集里常见，开源代表只有几百星 ✔ |
| 下载类仓库的法律风险直接体现在归档上 | MediaCrawler 71,904 星归档删码、BBDown 归档 ✔ |
| 市场碎片化 | SKILL.md、MCP、厂商插件三套格式并存；Anthropic 自己也在把第三方插件从仓库迁到官方目录 ✔ |
| 网站验证受网络限制 | 海外站从本机直连超时，榜单偏国内站；海外领先产品的页面没能亲自读到 |
| 算命类仓库的许可证和存续 | 部分仓库没有许可证（china-testing/bazi、SoulMatrix）；多为 2026 年新建 ✔ |

## 10. 中国特殊情况

| 事项 | 说明 |
|---|---|
| AI 算命被监管点名 | 网信办 2025-04-30["清朗·整治AI技术滥用"专项行动](https://www.cac.gov.cn/2025-04/30/c_1747719097461951.htm)通知原文："借助AI算命、AI占卜等误导欺骗网民，传播迷信思想" ✔ |
| 平台规则 | 《微信公众平台运营规范》禁止以算命、看相、取名、运势预测为噱头 ○（读到的是第三方转载）；抖音小程序禁入类目含算命、占卜 ○（仅搜索摘要） |
| 对教育产品的含义（判断） | 算命、占卜不适合作为面向未成年人的课程选题。排盘算法、历法库作为文化和编程案例在技术上可用，但不能做"运势预测"功能。边界见 08、09 文档 |
| 中文平台下载的法律风险 | 星数最高的两个中文平台专项仓库都已归档 ✔；平台用户协议与著作权是主要风险 |
| 国内可直连的市场 | skills.sh、DSH Plugin Market、ClawHub、官方 MCP Registry、mcp.so、腾讯 SkillHub、魔搭、Composio 均 200 ✔；Claude 官方目录受区域限制 |
| 国内可直连的网站 | 豆包、秘塔、夸克、WPS AI、即梦、可灵、美图设计室、通义听悟、Kimi、DeepSeek、海螺视频均 200 ✔ |

## 11. 未能核实的部分

- 没有安装运行任何仓库，也没有注册任何网站账号；功能描述来自仓库描述和页面首页。
- 加星时间分布：GitHub 的 stargazers 接口对本机所有请求返回 404，无法直接验证刷星。
- 子代理读 README 得到的细节（模块数、技能数、安装量、条目数）标 ○，主笔没有逐条复核。
- ChatGPT 官网、NotebookLM、Perplexity、Gamma、Suno、Character.AI 从本机直连超时；Canva、Midjourney 拒绝脚本访问。
- Top 20 领域里的求职、理财、旅行、社媒运营等，没有验证到代表网站。
- TRAE 插件市场、Qoder 技能广场、智谱 MCP 只见于检索摘要 ○。
- omniget、VidBee、wx_channels_download、prism-download-manager 的仓名没有复核，未列入。
- 网站排序和市场第 9、10 名是判断，没有装机量或流量数据支撑。
