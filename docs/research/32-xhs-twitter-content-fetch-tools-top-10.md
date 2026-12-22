# 32 · 获取小红书与 X（Twitter）内容的工具：两个平台各 Top 10

> 调研日：2026-12-22。星数、fork 数、建仓月份、许可证由主笔用 GitHub 仓库 API 逐一复核（入围 127 个，全部复核到）；各项目的功能来自主笔读的 118 份 README，其中 46 个关键项目的相关段落逐行读过。没有安装、没有运行任何第三方仓库。另外读了 X 的两版服务条款、X API 的价目和接入说明、小红书的用户服务协议和两家的 robots.txt，并用 curl 不带登录做了四项检查（§8）。
> 证据标注：`✔` 主笔亲自读到；`○` 只见仓库描述、搜索摘要或转述；`?` 未核实或没找到。
> 相关：[13 文档](./13-problem-first-usecases.md)（"万能下载"榜，只下载图片视频的工具在那里）、[实测记录 01](../../use-cases/01-x-account-videos.md)（X 不登录能下视频、拿不到列表）、[08 文档](./08-china-context.md)（中国的边界）、[调研脚本](./playbook/README.md)、[原始数据](./data/xhs-twitter-fetch-tools/README.md)

## 1. 结论先行

1. **两个平台的情况不一样。** X 有一条官方付费接口，按条计费（读一条推文 0.005 美元），开源工具则是"用你自己登录的账号"去读；小红书没有查到面向个人的官方内容接口，入围的工具全部要用你自己登录的账号，走网页接口或浏览器自动化 ✔。
2. **星数最高的两个项目都已经不能用。** MediaCrawler（71,831 星）2026-12-08 最后一次推送后归档，README 只剩一篇公告：收到平台的合规通知，永久停止维护，删除了全部代码 ✔。Nitter（14,439 星）的 README 写着 2026 年 8 月 24 日收到 X Corp. 要求永久下架的律师函，仓库已归档 ✔。所以榜单从仍在维护的项目里排。
3. **小红书 Top 10**（§5，按星数）：Agent Reach 122,750；OpenCLI 33,697；xiaohongshu-mcp 17,830；Spider_XHS 8,830；CreatorHub 5,424；OpenBiliClaw 3,956；XiaohongshuSkills 3,694；Beav 2,810；xiaohongshu-cli 2,805；xiaohongshu-ops-skill 2,727 ✔。
4. **X Top 10**（§6，按星数）：Agent Reach 122,750；last30days-skill 86,508；OpenCLI 33,697；CreatorHub 5,424；twikit 4,811；OpenBiliClaw 3,956；twitter-cli 3,111；twscrape 3,076；twitter-web-exporter 2,873；Scweet 1,684 ✔。两边都支持的 8 个仓库单列在 §4，其中 4 个同时进了两个榜。
5. **不登录能拿到的东西很少。** X：单条推文的正文和互动数可以（第三方镜像接口，今天实测可行），单条推文里的视频可以下载；列表、搜索、评论拿不到 ✔。小红书：发现页和用户主页对未登录的请求直接跳到登录页，搜索页返回的是一个空壳 ✔。
6. **两家的条款都禁止抓取。** X 的服务条款（2026 年 10 月 9 日生效的第 23 版，以及 2027 年 1 月 17 日生效的新版）都写着：未经事先书面同意，"以任何形式、为任何目的抓取或爬取服务都被明确禁止" ✔。小红书的用户服务协议（2026 年 3 月 23 日更新）写着：未经书面许可不得复制、读取、统计平台的信息内容；不得用小红书公司没有开发、授权的第三方软件登录或使用平台 ✔。也就是说，这份榜单里的工具按字面都在条款禁止的范围里。实际见的后果主要是账号层面的：验证码、限流、封号，README 里作者自己都在提醒 ✔。
7. **怎么选**（判断，§10）：给 AI 助手用、只读，选 Agent Reach（但用小号）；要 MCP 选 xiaohongshu-mcp 和 OpenCLI；自己写代码批量取，小红书选 Spider_XHS 或 xiaohongshu-cli，X 选 twscrape 或 Scweet；一点账号风险都不想担，X 走官方 API 或付费服务，小红书没有对应的合规通道，只能手工看。

## 2. 口径

| 项 | 说明 |
|---|---|
| 题目 | 获取小红书、X（Twitter）内容的开源工具，各排一个 Top 10 |
| "获取内容"指什么 | 搜索；读一条内容的正文；读评论或回复；看某个账号的主页、时间线、推荐流 |
| 入榜条件 | 代码在 GitHub 上取得到；仓库没有归档；2026 年内有过推送，或最后推送离调研日不超过 12 个月；README 写明能取内容 |
| 排序 | 按仓库 API 复核的星数，从高到低 |
| 两边都支持的 | 只要 README 写明支持，就同时进两个榜；§4 另列一张合表 |
| 不参与 | 只下载图片视频、不取文字和评论的工具（§9.4 指路）；只发布、不读取的工具；卖接口的广告仓库；算法逆向的笔记型仓库（§11） |
| 星数 | 全部取自 2026-12-22 的仓库 API；建仓一栏只写年月 |
| 只读 | 没有安装、没有运行；"能不能用"的判断来自 README、仓库状态（是否归档、最后推送）和 §8 的四项检查 |
| 方法 | GitHub 搜索 67 组（小红书 21、推特 25、多平台 8、只搜 README 6、代码搜索 4），候选池去重后 978 个仓库 → 入围 127 个 → 仓库 API 全部复核 → 118 份 README 出摘要、46 个关键项目摘出相关行（另外 9 个只在 §11 里引用星数，没有读 README）→ 读了 X 的条款和 API 文档、小红书的用户服务协议、两家的 robots.txt。查询原文和原始结果在 [data/xhs-twitter-fetch-tools](./data/xhs-twitter-fetch-tools/README.md) |

## 3. 先看现实：两个平台现在是什么情况

| 项 | 小红书 | X（Twitter） |
|---|---|---|
| 官方接口 | 没有查到面向个人的官方内容读取接口 ? | 有。X API 按量付费：读一条推文 0.005 美元，读一个用户 0.010 美元，每月最多读 300 万条推文；最近 7 天的搜索对所有开发者开放，全量搜索只给付费和企业客户；没有起步费和合约 ✔ |
| 条款 | 用户服务协议（2026 年 3 月 23 日更新）3.4 条：未经书面许可，不得复制、读取、采用、统计平台的信息内容；4.1 条：不得反向工程，不得以盗链、非法抓取、模拟下载等方式盗取内容，不得通过平台方没有开发、授权的第三方软件登录或使用平台 ✔ | 第 23 版（2026 年 10 月 9 日生效）：没有书面许可不得抓取，不得绕过技术限制 ✔；2027 年 1 月 17 日生效的新版保留了同一句 ✔ |
| robots.txt | 对所有爬虫 `Disallow: /`，只对几家搜索引擎开放首页、发现页和下载页 ✔ | 对 Googlebot、Bingbot 有选择地开放；对 Google-Extended、meta-externalagent 等 AI 爬虫和其余所有爬虫 `Disallow: /` ✔ |
| 不登录能拿到 | 发现页、用户主页跳到登录页；搜索页是空壳 ✔ | 单条推文可以；列表、搜索、评论不行 ✔ |
| 星数最高的项目现状 | MediaCrawler 归档，代码已删 ✔ | Nitter 归档，收到律师函 ✔；twint 归档 ✔ |
| 工具靠什么取数 | 你自己登录的账号：扫码、导入 Cookie，或者直接在你登录的浏览器里操作 ✔ | 你自己登录的账号（Cookie 里的 `auth_token` 和 `ct0`），或者官方 API ✔ |
| 违反的后果（条款写的） | 禁言、屏蔽信息、封禁账号、注销账号；账号仅限本人使用 ✔ | 删除内容、限制可见性、停止访问；保留法律追究的权利 ✔ |

## 4. 两边都支持的 8 个仓库

这 8 个仓库的 README 都写明同时支持小红书和 X。前 4 个进了 §5、§6 的榜，后 4 个星数不够，只在这里列。

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 形态 | 小红书能取什么 | X 能取什么 | 怎么取 | 会不会写 |
|---|---|---|---|---|---|---|---|---|---|---|
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 122,750 | 11,149 | 2026-12-21 | 2026-02 | MIT | 给 AI 助手装的技能加命令行 | 搜笔记、读正文、看评论 ✔ | 搜推文、用户资料、用户推文、读推文串（README 标为"实验"）✔ | 独立的后台专用浏览器；第一次用某个网站时，从你 Chrome 里复制这一个网站的登录态 ✔ | 只读，不发帖、不评论、不点赞 ✔ |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 86,508 | 7,696 | 2026-12-21 | 2026-01 | MIT | 调研技能：搜最近 30 天一个话题的讨论 | 自己不取，要用本机的 xiaohongshu-mcp 或 x-mcp 服务 ✔ | 最近一周的推文搜索：填官方 API 令牌，或者在任意浏览器登录 x.com 后由它读浏览器 Cookie，或者填付费服务的 key ✔ | 取决于你选的来源；自带一个 Node 写的 X 搜索客户端 ✔ | 没看到发帖功能 |
| [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | 33,697 | 3,276 | 2026-12-21 | 2026-03 | Apache-2.0 | 命令行框架，170 多个网站的适配器 | search、ask、note、comments、feed、user、saved、liked、notifications 等 ✔ | trending、search、timeline、tweets、lists、bookmarks、profile、article、thread、followers 等 ✔ | 浏览器扩展（Browser Bridge）连到你已登录的 Chrome，不导出 Cookie ✔ | 会：两边都有发布、关注、点赞、回复的命令 ✔ |
| [3441293738/creatorhub](https://github.com/3441293738/creatorhub) | 5,424 | 1,118 | 2026-12-22 | 2026-07 | NOASSERTION（源码公开的自定义许可） | 本地桌面工作台，11 个平台 | 主页笔记和评论监控、关键词与推荐流采集 ✔ | 关键词与推荐流推文采集、主页作品与回复监控 ✔ | 浏览器自动化（Chrome 调试端口、Patchright、指纹浏览器、AdsPower）✔ | 会：多平台群发、私信、自动评论 ✔ |
| [whiteguo233/OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) | 3,956 | 219 | 2026-12-21 | 2026-03 | MIT | 个人内容推荐助理（桌面程序加浏览器插件） | 被动收集、搜索、看创作者 ✔ | 搜索、For-You、关注作者 ✔ | 小红书由已登录的插件读页面；X 走后端的 twitter-cli 只读会话，复用插件同步的 Cookie ✔ | 只读 |
| [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills) | 1,386 | 160 | 2026-10-14 | 2026-06 | MIT | 14 个技能加命令行，把内容存成 Markdown | 图文正文；README 把这一档叫"手动兜底" ✔ | 推文正文；长文章要配自己账号的 Cookie ✔ | 只用 Python 标准库调轻量接口；README 明说不做反爬对抗 ✔ | 不写 |
| [cv-cat/catbus](https://github.com/cv-cat/catbus) | 736 | 229 | 2026-12-16 | 2026-09 | MIT | 命令行，一套命令操作多个平台 | `xhs item search` 这类命令 ✔ | `x` 平台同一套命令 ✔ | 纯 HTTP，按网页的方式给请求签名，不开浏览器 ✔ | 会：有发布、发私信的命令 ✔ |
| [iBigQiang/feedgrab](https://github.com/iBigQiang/feedgrab) | 630 | 68 | 2026-10-24 | 2026-02 | MIT | 命令行，18 个以上平台的抓取，输出 Markdown | 批量抓某个作者的笔记、搜索结果（要先 `feedgrab login xhs`）✔ | 推文、书签、用户推文、列表、回复、人物搜索 ✔ | X 逐级回退：GraphQL → FxTwitter → Syndication → oEmbed → Jina → Playwright ✔ | 取为主，没看到写命令 |

许可要单独说两句：CreatorHub 不是标准开源许可。它的 LICENSE 写的是个人非商业免费；企业内部用不收授权费但要先找作者书面确认；禁止出售、付费分发、做成收费服务 ✔。Agent Reach 另有一个收费的云端版，开源版 14 个渠道，云端版 60 多个数据源 ✔。

## 5. 小红书 Top 10

### 5.1 榜单

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 形态 | 登录 | 能取什么 | 怎么取 | 会不会写 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Agent Reach | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 122,750 | 11,149 | 2026-12-21 | 2026-02 | MIT | 技能加命令行 | 要登录；从 Chrome 复制该站登录态，或本人扫码 ✔ | 搜笔记、读正文、看评论 ✔ | 专用浏览器 ✔ | 只读 ✔ |
| 2 | OpenCLI | [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | 33,697 | 3,276 | 2026-12-21 | 2026-03 | Apache-2.0 | 命令行 | 用你已登录的 Chrome ✔ | 搜索、单条笔记、评论、推荐流、用户主页、已收藏、已点赞 ✔ | 浏览器扩展连到你的 Chrome ✔ | 会 ✔ |
| 3 | xiaohongshu-mcp | [xpzouying/xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) | 17,830 | 2,606 | 2026-12-21 | 2025-08 | Apache-2.0 | MCP 服务 | 要登录，Docker 部署 ✔ | 搜索内容、推荐列表、帖子详情（互动数据和评论、子评论）、用户主页 ✔ | 浏览器自动化，封装成 MCP 工具 ✔ | 会：发布图文、发布视频、发表评论 ✔ |
| 4 | Spider_XHS | [cv-cat/Spider_XHS](https://github.com/cv-cat/Spider_XHS) | 8,830 | 1,500 | 2026-12-18 | 2023-08 | 无（README 的徽章写 MIT） | Python 库 | 扫码、手机验证码、导入 Cookie，可绑多个账号 ✔ | 用户主页、用户发布和喜欢和收藏的笔记、搜索笔记和用户、笔记评论、未读消息 ✔ | 带 Cookie 直接请求网页接口（签名是逆向出来的）✔ | 会：经创作者平台发布，经蒲公英取 KOL 数据 ✔ |
| 5 | CreatorHub | [3441293738/creatorhub](https://github.com/3441293738/creatorhub) | 5,424 | 1,118 | 2026-12-22 | 2026-07 | NOASSERTION（源码公开的自定义许可） | 桌面工作台 | 在它打开的面板里登录 ✔ | 主页笔记和评论监控、关键词与推荐流采集 ✔ | 浏览器自动化 ✔ | 会 ✔ |
| 6 | OpenBiliClaw | [whiteguo233/OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) | 3,956 | 219 | 2026-12-21 | 2026-03 | MIT | 推荐助理 | 在装了插件的浏览器里登录 ✔ | 被动收集、搜索、看创作者 ✔ | 插件读页面 ✔ | 只读 ✔ |
| 7 | XiaohongshuSkills | [white0dew/XiaohongshuSkills](https://github.com/white0dew/XiaohongshuSkills) | 3,694 | 363 | 2026-12-21 | 2026-02 | MIT | 命令行加技能 | 扫码 ✔ | 首页推荐流、搜索笔记、笔记详情（含评论，可继续加载回复）、用户主页 ✔ | Chrome 调试端口（CDP）✔ | 会：发布图文和视频、评论、回复 ✔ |
| 8 | Beav | [Jamailar/Beav](https://github.com/Jamailar/Beav) | 2,810 | 334 | 2026-12-21 | 2025-06 | NOASSERTION（写了 MIT 但限非商业） | 桌面程序加浏览器插件 | 在插件里登录 ✔ | 粘贴链接或订阅对标账号采集，评论区一起存 ✔ | 插件和桌面程序 ✔ | 会：发布，发布前要你确认 ✔ |
| 9 | xiaohongshu-cli | [jackwener/xiaohongshu-cli](https://github.com/jackwener/xiaohongshu-cli) | 2,805 | 306 | 2026-12-20 | 2026-03 | 无 | 命令行 | 自动从浏览器取 Cookie，或扫码 ✔ | 搜索、笔记详情、评论和子评论、用户主页、通知 ✔ | 带 Cookie 直接请求网页接口，签名是逆向出来的 ✔ | 会：评论、点赞、收藏、发布 ✔ |
| 10 | xiaohongshu-ops-skill | [Xiangyu-CAS/xiaohongshu-ops-skill](https://github.com/Xiangyu-CAS/xiaohongshu-ops-skill) | 2,727 | 292 | 2026-03-19 | 2026-02 | 无 | 技能 | 扫码一次 ✔ | 首页推荐流分析、账号分析 ✔ | Chrome 调试端口（CDP）✔ | 会：自动发布、自动回复评论 ✔ |

### 5.2 第二梯队

星数不够前十，但 README 写明能取内容、2026 年内有推送。

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 一句话 |
|---|---|---|---|---|---|---|
| [autoclaw-cc/xiaohongshu-skills](https://github.com/autoclaw-cc/xiaohongshu-skills) | 2,105 | 252 | 2026-05-23 | 2026-03 | MIT | 装个扩展，让 AI 用你已登录的浏览器和真实账号操作；能关键词搜索、看笔记详情、用户主页、首页推荐 ✔ |
| [submato/xhscrawl](https://github.com/submato/xhscrawl) | 1,565 | 187 | 2026-12-08 | 2023-07 | 无 | 逆向网页签名 `x-s` 的爬虫；作者另外卖接口和云端托管的 MCP ✔ |
| [ShilongLee/Crawler](https://github.com/ShilongLee/Crawler) | 1,507 | 374 | 2026-12-16 | 2024-05 | NOASSERTION（自写的许可） | 抖音、小红书等七个平台的爬虫接口服务器，Docker 一键起；README 写明仅供学习研究 ✔ |
| [xisuo67/XHS-Spider](https://github.com/xisuo67/XHS-Spider) | 1,462 | 85 | 2025-12-16 | 2023-04 | GPL-3.0 | 带界面的采集工具：扫码登录、博主合集、单条笔记解析、关键字搜索；最后推送是一年前 ✔ |
| [iszhouhua/social-media-copilot](https://github.com/iszhouhua/social-media-copilot) | 1,424 | 231 | 2026-08-31 | 2024-09 | GPL-3.0 | 浏览器插件：小红书、抖音、快手上采集指定作品的数据和评论、指定创作者的作品；另有服务端分支提供 HTTP 接口 ✔ |
| [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills) | 1,386 | 160 | 2026-10-14 | 2026-06 | MIT | 见 §4 |
| [cv-cat/XHS_ALL_IN_ONE](https://github.com/cv-cat/XHS_ALL_IN_ONE) | 1,044 | 284 | 2026-08-18 | 2026-05 | 无 | Spider_XHS 同作者的一站式平台：站内搜索加一键入库、AI 改写、发布 ✔ |
| [pbeenigg/LittleCrawler](https://github.com/pbeenigg/LittleCrawler) | 767 | 117 | 2026-08-09 | 2026-01 | MIT | 多平台爬虫框架加接口；小红书取笔记、详情、作者 ✔ |
| [cv-cat/catbus](https://github.com/cv-cat/catbus) | 736 | 229 | 2026-12-16 | 2026-09 | MIT | 见 §4 |
| [jackwener/xhs-cli](https://github.com/jackwener/xhs-cli) | 724 | 71 | 2026-12-04 | 2026-03 | Apache-2.0 | 同一个作者的另一个小红书命令行，直接操作浏览器；作者说它在风控上应该比逆向版"更真实" ✔ |
| [lucasygu/redbook](https://github.com/lucasygu/redbook) | 559 | 56 | 2026-09-12 | 2026-02 | MIT | 命令行：搜索笔记、阅读内容、分析博主、发布图文；用 Chrome 的 Cookie ✔ |
| [jobsonlook/xhs-mcp](https://github.com/jobsonlook/xhs-mcp) | 527 | 107 | 2026-10-29 | 2025-04 | 无 | MCP 服务：用逆向出来的签名直接发 HTTP 请求，不开 Playwright；搜索、取内容、取评论 ✔ |
| [xpzouying/x-mcp](https://github.com/xpzouying/x-mcp) | 514 | 34 | 2026-12-16 | 2025-10 | 无 | xiaohongshu-mcp 的浏览器插件版：搜索笔记、看推荐、读详情、看用户主页，不用自己部署 ✔ |

### 5.3 逐个说

**1. Agent Reach**（122,750 星，MIT）。装进 Claude Code、Codex、Cursor、OpenClaw 这些 AI 助手里的技能，让助手替你去搜、去读。它的边界写得最清楚：只读，不发帖、不评论、不点赞、不私信；登录态只留在本机，不读密码库；用一个独立的后台浏览器，第一次用某个网站时只从 Chrome 复制这一个网站的登录态 ✔。README 建议"用小号登录"，因为复用过来的通常是主账号，而平台可能限制自动访问的账号 ✔。推特渠道标为"实验"："能用，但平台反爬更严，可能随时失效" ✔。本机装的版本（1.6.0）的能力表写得更保守：小红书给"文字描述、顶级评论及已加载回复，不保证全部评论"；X 是"单帖可读不代表回复流可读，不保证完整评论树" ✔。作者另卖云端版，README 里有三家数据采集服务商的赞助位 ✔。

**2. OpenCLI**（33,697 星，Apache-2.0）。一个通用的浏览器自动化命令行，内置 170 多个网站的适配器，靠一个浏览器扩展连到你已登录的 Chrome，"零 Cookie 导出" ✔。小红书的命令有 search、ask、note、comments、feed、user、saved、liked 等；推特的有 trending、search、timeline、tweets、lists、bookmarks、profile、article、thread 等 ✔。它两边都有写命令，交给 AI 助手用的时候要看清楚会做什么。Agent Reach 的致谢里列了 OpenCLI，本机版本的说明也写着加渠道时会准备 OpenCLI 和它的扩展 ✔。

**3. xiaohongshu-mcp**（17,830 星，Apache-2.0）。把小红书封装成 MCP 工具：登录检查、搜索内容、获取推荐列表、获取帖子详情（互动数据、评论和子评论）、获取用户主页，另外有发布图文、发布视频、发表评论 ✔。读帖子详情要同时给帖子 ID 和 `xsec_token`，"两个参数缺一不可"，而且必须先登录 ✔。同作者还有一个浏览器插件版 x-mcp（514 星），不用自己部署 ✔。

**4. Spider_XHS**（8,830 星，没有许可证文件）。Python 库，是入围项目里小红书功能最全的：电脑端取用户主页、用户发布和喜欢和收藏的笔记、搜索笔记和用户、笔记评论；创作者平台发布；蒲公英平台取 KOL 数据；能绑多个账号，扫码、手机验证码、导入 Cookie 三种登录 ✔。两处要注意：仓库里没有许可证文件（接口返回 404），README 顶上的徽章却写着 MIT ✔；README 另有一句"仅供学习交流使用，禁止任何商业化行为" ✔。它有一块指纹浏览器 AdsPower 的推广位 ✔。

**5. CreatorHub**（5,424 星，源码公开的自定义许可）。本地优先的桌面工作台，11 个平台一套：关键词和推荐流采集、主页作品和评论监控、文案提取、多平台群发和私信，另带一个本地只读的 MCP 服务 ✔。小红书这一行是"主页笔记和评论监控、关键词与推荐流采集、下载、发布、私信" ✔。它和 AdsPower 指纹浏览器有合作，README 里挂着注册送周卡的推广 ✔。许可证见 §4 末尾。

**6. OpenBiliClaw**（3,956 星，MIT）。严格说它不是取数工具，是一个"替你找值得看的内容"的推荐助理：装插件、登录平台、生成一份你的画像，它去 14 个平台找内容并说明每一条为什么适合你 ✔。小红书"由已登录的浏览器插件读取页面，零后端爬取" ✔。数据都在本机的 SQLite 里 ✔。要的是"替我盯着"而不是"给我一批数据"的话，它最省事。

**7. XiaohongshuSkills**（3,694 星，MIT）。以发布为主，顺带能取：首页推荐流、搜索笔记、笔记详情（含评论，可以继续滚动加载回复）、用户主页的快照和笔记列表 ✔。走 Chrome 调试端口（CDP），登录时弹窗扫码 ✔。README 有一段加粗的风险提示：使用本项目有被平台风控、限流、封号的风险，建议先在测试号上验证 ✔。

**8. Beav**（2,810 星，限非商业）。桌面程序加浏览器插件，定位是自媒体运营：粘贴链接或者订阅对标账号，把笔记和评论区存进知识库，再拆成选题 ✔。许可证是"MIT 但仅限非商业使用"，商业使用要作者书面许可 ✔。README 讲的是 3.0 版，公开的源码停在 2.6.0 ✔；桌面端个人免费，AI 生图和视频按积分收费，另有 238 元的终身版 ✔。

**9. xiaohongshu-cli**（2,805 星，没有许可证文件）。命令行，逆向了网页接口的签名（`x-s`、`x-s-common`、`x-t`），带 Cookie 直接发请求 ✔。登录是自动从本机浏览器里取 Cookie，保存 7 天，过期再取 ✔。遇到验证码（HTTP 461、471）会逐步加长等待 ✔。能读笔记详情、评论和子评论、用户主页 ✔。README 里有一家代理和一家付费接口商的赞助 ✔。

**10. xiaohongshu-ops-skill**（2,727 星，没有许可证文件）。把 AI 助手变成小红书运营助手的技能：首页推荐流分析、账号分析、选题灵感、自动发布、自动回复评论 ✔。取数走浏览器自动化，第一次扫码 ✔。它以运营为主，读取只是其中一步；最后推送在 2026 年 3 月，是榜里最久没动的 ✔。

## 6. X（Twitter）Top 10

### 6.1 榜单

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 形态 | 登录 | 能取什么 | 怎么取 | 会不会写 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Agent Reach | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 122,750 | 11,149 | 2026-12-21 | 2026-02 | MIT | 技能加命令行 | 要登录 ✔ | 搜推文、用户资料、用户推文、读推文串（"实验"档）✔ | 专用浏览器 ✔ | 只读 ✔ |
| 2 | last30days | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 86,508 | 7,696 | 2026-12-21 | 2026-01 | MIT | 调研技能 | 官方 API 令牌，或浏览器里登录 x.com，或付费 key ✔ | 最近 30 天一个话题下 X 上的讨论，按点赞、浏览数等打分排序 ✔ | 三选一：官方 API、读浏览器 Cookie、付费接口 ✔ | 没看到发帖功能 |
| 3 | OpenCLI | [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | 33,697 | 3,276 | 2026-12-21 | 2026-03 | Apache-2.0 | 命令行 | 用你已登录的 Chrome ✔ | 热门、搜索、时间线、某用户的推文、列表、书签、资料、长文、推文串、粉丝和关注 ✔ | 浏览器扩展连到你的 Chrome ✔ | 会 ✔ |
| 4 | CreatorHub | [3441293738/creatorhub](https://github.com/3441293738/creatorhub) | 5,424 | 1,118 | 2026-12-22 | 2026-07 | NOASSERTION（源码公开的自定义许可） | 桌面工作台 | 在它打开的面板里登录 ✔ | 关键词与推荐流推文采集、主页作品与回复监控 ✔ | 浏览器自动化 ✔ | 会 ✔ |
| 5 | twikit | [d60/twikit](https://github.com/d60/twikit) | 4,811 | 582 | 2026-03-10 | 2024-01 | MIT | Python 库 | 账号密码登录，登录后可以把 Cookie 存成文件下次加载 ✔ | 搜索推文、某用户的推文、趋势、推文详情 ✔ | 逆向网页接口 ✔ | 会：README 的示例有发推、发私信 ✔ |
| 6 | OpenBiliClaw | [whiteguo233/OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) | 3,956 | 219 | 2026-12-21 | 2026-03 | MIT | 推荐助理 | 在装了插件的浏览器里登录 ✔ | 搜索、For-You、关注作者 ✔ | 后端起 twitter-cli 的只读会话，复用插件同步的 Cookie ✔ | 只读 ✔ |
| 7 | twitter-cli | [jackwener/twitter-cli](https://github.com/jackwener/twitter-cli) | 3,111 | 311 | 2026-12-20 | 2026-03 | Apache-2.0 | 命令行加 Python 库 | 从浏览器取 Cookie，或者给 `auth_token` 和 `ct0` ✔ | For-You 和 Following 时间线、书签、搜索（Top、Latest、图片、视频）、推文详情和回复、列表时间线、长文 ✔ | 带 Cookie 请求网页的 GraphQL 接口，模拟浏览器的 TLS 指纹 ✔ | 会：发推、回复、加书签 ✔ |
| 8 | twscrape | [vladkens/twscrape](https://github.com/vladkens/twscrape) | 3,076 | 363 | 2026-12-17 | 2023-05 | MIT | Python 库加命令行 | 要账号，推荐从浏览器导出含 `auth_token` 和 `ct0` 的 Cookie ✔ | 搜索、用户资料、用户推文、用户媒体、粉丝、关注、转发者、书签 ✔ | 自带账号池（存在 SQLite），每个账号可配代理，撞到限流自动换号 ✔ | 读为主，README 的接口清单里没有写操作 ✔ |
| 9 | twitter-web-exporter | [prinsss/twitter-web-exporter](https://github.com/prinsss/twitter-web-exporter) | 2,873 | 229 | 2026-12-13 | 2023-09 | MIT | 浏览器用户脚本 | 用你已登录的网页 ✔ | 任意用户的推文、回复、点赞；你自己的书签；首页和列表时间线；搜索结果；导出 JSON、CSV、HTML ✔ | 不发请求，只拦截网页自己收到的接口返回再解析 ✔ | 不写 |
| 10 | Scweet | [Altimis/Scweet](https://github.com/Altimis/Scweet) | 1,684 | 293 | 2026-12-16 | 2020-12 | MIT | Python 库加命令行 | 要账号：给 `auth_token`，多个账号可轮换 ✔ | 搜索推文、用户时间线、粉丝和关注列表、人物搜索、趋势 ✔ | 带 Cookie 请求网页接口，自己管账号和代理；另有托管在 Apify 上的版本 ✔ | 读为主，没看到写操作 ✔ |

### 6.2 第二梯队

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 一句话 |
|---|---|---|---|---|---|---|
| [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills) | 1,386 | 160 | 2026-10-14 | 2026-06 | MIT | 见 §4 |
| [rohunvora/x-research-skill](https://github.com/rohunvora/x-research-skill) | 1,256 | 114 | 2026-02-19 | 2026-02 | 无 | 走官方 API 的技能：搜索、看资料、拉推文串、盯账号名单；每次搜索后显示花了多少钱，1 小时内重复搜索走缓存 ✔ |
| [ythx-101/x-tweet-fetcher](https://github.com/ythx-101/x-tweet-fetcher) | 1,036 | 87 | 2026-11-12 | 2026-02 | MIT | 不登录、不要 key：单条推文走 FxTwitter（零依赖）；时间线和搜索要自己有一个 Nitter 实例；结果可存进本地 SQLite ✔ |
| [xiaoxiunique/x-kit](https://github.com/xiaoxiunique/x-kit) | 945 | 146 | 2026-11-04 | 2024-12 | MIT | 纯 Python 的协议工具加逆向笔记：用户推文、搜索（可按日期窗口翻更早的）、推文详情；要 `auth_token` 和 `ct0` ✔ |
| [nirholas/XActions](https://github.com/nirholas/XActions) | 694 | 123 | 2026-12-21 | 2024-02 | Apache-2.0 | 命令行加 MCP：README 称不登录可读资料、推文、推文串、媒体、话题；搜索、粉丝、书签、私信要登录；写操作先进草稿等批准 ✔ |
| [mahrtayyab/tweety](https://github.com/mahrtayyab/tweety) | 673 | 98 | 2026-12-16 | 2021-09 | 无 | 逆向网页接口的 Python 库；README 说账号密码登录已经不被 X 支持，只剩 Cookie 和 auth token；滥用会把账号变成只读 ✔ |
| [the-convocation/twitter-scraper](https://github.com/the-convocation/twitter-scraper) | 643 | 100 | 2026-04-01 | 2022-05 | MIT | n0madic/twitter-scraper 的 Node 移植；多数操作要用真实账号登录，README 提醒登录的账号有风险 ✔ |
| [iBigQiang/feedgrab](https://github.com/iBigQiang/feedgrab) | 630 | 68 | 2026-10-24 | 2026-02 | MIT | 见 §4 |
| [Infatoshi/x-cli](https://github.com/Infatoshi/x-cli) | 433 | 26 | 2026-06-07 | 2026-02 | 无 | 走官方 API v2 的命令行：发推、搜索、读时间线、管书签 ✔ |
| [escape9th/x-post-reader](https://github.com/escape9th/x-post-reader) | 330 | 40 | 2026-10-18 | 2026-10 | MIT | 不登录、不要 key 的技能加 MCP：靠 FxEmbed 的公开镜像接口读推文、评论、推文串、时间线；README 自己说搜索是"浅索引" ✔ |

### 6.3 逐个说

**1、3、4、6**：Agent Reach、OpenCLI、CreatorHub、OpenBiliClaw 见 §4 和 §5.3。Agent Reach 的 X 渠道是"实验"档；OpenCLI 的 X 适配器命令最多；CreatorHub 取 X 的方式和小红书一样是浏览器自动化；OpenBiliClaw 取 X 靠的是 jackwener 的 twitter-cli ✔。

**2. last30days**（86,508 星，MIT）。输入一个话题或一个人名，它去十几个平台找最近 30 天的讨论，按点赞、顶票数、浏览数这些指标打分再总结 ✔。X 这一路有三种接法：填官方 API 的 Bearer Token（只能搜最近一周，除非你的开发者项目有全量权限）；在任意浏览器登录 x.com，它读浏览器 Cookie，免费；或者填 Xquik 或 xAI 的 key ✔。默认全部在你自己机器上跑，只和你调用的那几个搜索接口通信 ✔。它的小红书一路自己不取数，要本机先跑着 xiaohongshu-mcp 或 x-mcp，所以只进 X 的榜 ✔。

**5. twikit**（4,811 星，MIT）。老牌的 Python 库，README 的卖点是"不用 API key、免费"，示例是账号密码登录，登录后可以把 Cookie 存成文件下次加载 ✔。它 2026 年 3 月之后没有推送；同类的 tweety 在 README 里说 X 已经不支持账号密码登录 ✔。账号密码这条路现在多半走不通，没有实测 ?；有存下来的 Cookie 的话也许还能用，同样没有实测 ?。

**7. twitter-cli**（3,111 星，Apache-2.0）。和 xiaohongshu-cli 是同一个作者、同一套做法：逆向网页的 GraphQL 接口，从浏览器取 Cookie，模拟浏览器的 TLS 指纹，接口的 queryId 变了会自己重新解析 ✔。读的功能有 For-You 和 Following 时间线、书签（含书签文件夹）、搜索的四个标签页、推文详情和回复、列表时间线、长文 ✔。README 里有两家代理 IP 服务商的赞助 ✔。

**8. twscrape**（3,076 星，MIT）。它的特点是账号池：你加进去几个账号，它存在 SQLite 里，撞到限流就换下一个，每个账号可以配自己的代理 ✔。登录推荐从浏览器导出含 `auth_token` 和 `ct0` 的 Cookie，给了导出工具的名字 ✔。README 自己提醒："X 的服务条款不鼓励使用多个账号，请自行斟酌" ✔。README 里有卖现成 Cookie 和卖代理的推广链接 ✔。

**9. twitter-web-exporter**（2,873 星，MIT）。一个用户脚本，装在你已登录的 X 网页里。它的做法是入围项目里最"轻"的：脚本自己不向 X 发任何请求，只拦截网页本来就会收到的接口返回，解析后导出 ✔。所以能导出官方 API 拿不到的东西，比如超过 800 条上限的全部书签 ✔。README 的 FAQ 说网页端有自己的限额，撞上了等几分钟再试 ✔。

**10. Scweet**（1,684 星，MIT）。两种用法：自己部署，带上你自己的 X 账号和代理，给一个 `auth_token` 就能跑；或者用托管在 Apify 上的版本，"不需要 X 账号、Cookie 或代理"，有免费额度，之后按用量付费 ✔。能搜推文、取用户时间线、取完整的粉丝和关注列表、人物搜索、趋势 ✔。README 提醒"用专用账号，别用你的主号" ✔，另有一家代理商的优惠码 ✔。

## 7. 已归档或停更的：别再用

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 状态和原因 |
|---|---|---|---|---|---|---|
| [NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler) | 71,831 | 13,582 | 2026-12-08 | 2023-06 | 无 | 已归档。README 只剩一篇公告：收到相关平台的合规通知，要求下线并删除数据采集类开源项目，于是永久停止维护和分发，历史源码、脚本、文档都已删除；作者同时声明不支持、不参与另建仓库或公开 Fork 传播 ✔ |
| [twintproject/twint](https://github.com/twintproject/twint) | 16,413 | 2,713 | 2023-02-23 | 2017-06 | MIT | 已归档，三年多没动 ✔ |
| [zedeus/nitter](https://github.com/zedeus/nitter) | 14,439 | 1,387 | 2026-10-09 | 2019-06 | AGPL-3.0 | 已归档。README：2026 年 8 月 24 日 X Corp. 发来律师函，要求永久下架 Nitter 的实例和仓库；10 月 10 日的更新是作者在筹款和找法律援助 ✔ |
| [JustAnotherArchivist/snscrape](https://github.com/JustAnotherArchivist/snscrape) | 5,471 | 783 | 2023-11-15 | 2018-09 | GPL-3.0 | 没归档，但三年没推送；X 现在不登录看不到内容，它的免登录抓取应该已经不成立（推断）? |
| [bisguzar/twitter-scraper](https://github.com/bisguzar/twitter-scraper) | 4,005 | 592 | 2023-10-30 | 2018-02 | MIT | 已归档 ✔ |
| [harismuneer/Ultimate-Social-Scrapers](https://github.com/harismuneer/Ultimate-Social-Scrapers) | 3,199 | 736 | 2025-06-07 | 2018-08 | 无 | README 顶上写着"Cyfy Labs is no longer active" ✔ |
| [x0rz/tweets_analyzer](https://github.com/x0rz/tweets_analyzer) | 2,981 | 449 | 2023-11-14 | 2017-01 | GPL-3.0 | 三年没推送 ✔ |
| [ReaJason/xhs](https://github.com/ReaJason/xhs) | 2,251 | 447 | 2025-07-01 | 2023-04 | MIT | 小红书网页请求的 Python 封装，17 个月没推送；README 只讲用法，没说现在还能不能用 ✔ |
| [trevorhobenshield/twitter-api-client](https://github.com/trevorhobenshield/twitter-api-client) | 1,896 | 245 | 2024-05-22 | 2023-03 | MIT | 两年半没推送 ✔ |
| [DocNow/twarc](https://github.com/DocNow/twarc) | 1,395 | 249 | 2025-10-31 | 2013-01 | MIT | 走官方 API 的归档工具。README："Twitter 的 API 配额变化之后，twarc 已经没法用，不再积极维护" ✔ |
| [aki66938/xhs-toolkit](https://github.com/aki66938/xhs-toolkit) | 1,368 | 184 | 2026-06-13 | 2025-06 | MIT | README 第一段是停更说明：停止推进约一年，后续也不再维护 ✔ |
| [iFurySt/RedNote-MCP](https://github.com/iFurySt/RedNote-MCP) | 1,138 | 187 | 2025-05-11 | 2025-04 | MIT | 19 个月没推送 ✔ |
| [jonbakerfish/TweetScraper](https://github.com/jonbakerfish/TweetScraper) | 1,059 | 301 | 2021-04-03 | 2015-12 | GPL-2.0 | 五年没推送 ✔ |
| [xdevplatform/search-tweets-python](https://github.com/xdevplatform/search-tweets-python) | 900 | 254 | 2024-07-23 | 2017-09 | MIT | X 官方账号下的旧版客户端，README 自己指向 v2 分支；现在官方文档主推的是按量付费的新接口和新的 SDK ✔ |
| [mmpx12/twitter-media-downloader](https://github.com/mmpx12/twitter-media-downloader) | 870 | 94 | 2026-01-06 | 2021-05 | 无 | 已归档（下载类）✔ |
| [markowanga/stweet](https://github.com/markowanga/stweet) | 623 | 68 | 2023-07-25 | 2020-11 | MIT | 三年没推送 ✔ |
| [ytorg/Yotter](https://github.com/ytorg/Yotter) | 456 | 36 | 2021-08-29 | 2020-07 | AGPL-3.0 | 已归档 ✔ |
| [LuckyTime1025/xiaohongshu](https://github.com/LuckyTime1025/xiaohongshu) | 244 | 48 | 2023-04-26 | 2023-04 | BSD-3-Clause | 已归档（发布类）✔ |
| [adhikasp/mcp-twikit](https://github.com/adhikasp/mcp-twikit) | 237 | 38 | 2025-03-14 | 2024-12 | MIT | 21 个月没推送，依赖 twikit ✔ |
| [bocchilorenzo/ntscraper](https://github.com/bocchilorenzo/ntscraper) | 261 | 34 | 2026-07-24 | 2023-01 | MIT | 靠 Nitter 实例取数；README 自己说大多数 Nitter 实例已经关了，自建的也受影响 ✔ |
| [charstal/xhs_simple_crawler](https://github.com/charstal/xhs_simple_crawler) | 131 | 39 | 2019-04-09 | 2019-04 | MIT | 已归档 ✔ |

Nitter 倒下连带一批依赖它的工具：x-tweet-fetcher 的时间线和搜索、ntscraper 全部功能、Nitterium 这个安卓客户端，都要靠一个还能用的 Nitter 实例 ✔。

## 8. 不登录能拿到什么

| 要拿的东西 | 小红书 | X（Twitter） |
|---|---|---|
| 单条内容的正文 | 拿不到 ✔ | 能。第三方镜像接口 `api.fxtwitter.com/status/<编号>` 今天实测返回 200，带正文、作者、点赞、回复数、浏览数和媒体地址 ✔；x-post-reader 和 x-tweet-fetcher 用的就是它 ✔ |
| 单条内容里的图片视频 | 不在本篇范围，见 §9.4 | yt-dlp 不登录能下单条推文里的视频 ✔（实测记录 01） |
| 某个账号的内容列表 | 拿不到：用户主页对未登录请求返回 302，跳到登录页 ✔ | 拿不到：未登录的页面只是一个登录提示的空壳 ✔（实测记录 01） |
| 搜索 | 拿不到：搜索页返回 200，但页面里的数据是空的（`"feeds":[]`），可见文字里没有任何笔记 ✔ | 拿不到 ✔（实测记录 01） |
| 评论、回复 | 要登录，而且读详情要带 `xsec_token` ✔ | 要登录 ✔；本机的 x-replies 技能也是借 Chrome 里的 Cookie 去读 ✔ |
| 第三方镜像站 | 没有找到能用的 | xcancel、两个 Nitter 实例、sotwe、twstalker、threadreaderapp 两天前全部失败（451、403、404）✔（实测记录 01）；FxTwitter 是今天新试通的一条 ✔ |

四项检查的原始记录在 `data/xhs-twitter-fetch-tools/09_live_check/`。小红书是不带代理直连，X 是走本机代理；都只是各做了一两次请求，说明"当时拿得到"，不代表成功率。

README 里声称不登录能读更多的有三个：x-post-reader（评论、时间线、搜索都靠镜像接口，但"搜索是浅索引，经常返回空或 404"）、x-tweet-fetcher（时间线和搜索要自建 Nitter）、XActions（称资料、推文、推文串、媒体、话题都能免登录读）。三者都没有实测 ?。

## 9. 官方接口与付费服务

### 9.1 X 的官方 API

按量付费，没有起步费、没有合约 ✔。读一条推文 0.005 美元，读一个用户 0.010 美元，读一个粉丝或关注 0.010 美元；发一条推文 0.015 美元（带链接 0.200 美元）；每个计费月最多读 300 万条推文，再多要企业版 ✔。所有开发者都能搜最近 7 天；搜全量（2006 年起）只给付费和企业客户 ✔。新建的应用不能用 OAuth 1.0a，老应用的到 2027 年 3 月 31 日停用 ✔。第一次绑卡、第一次充值等有几笔赠送额度，页面写最多 70 美元 ✔。

用它的小工具：x-research-skill（1,256 星）和 x-cli（433 星）在 §6.2；last30days 可以接它 ✔。

### 9.2 用开源工具、但背后是付费服务的

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 它是什么 |
|---|---|---|---|---|---|---|
| [apify/apify-mcp-server](https://github.com/apify/apify-mcp-server) | 21,909 | 561 | 2026-12-21 | 2025-01 | MIT | Apify 官方的 MCP 服务，把它工具市场里上千个现成的工具接给 AI 助手；取小红书、推特用的是市场里的工具，怎么收费没有查 ? |
| [everyinfra/everyinfra-agent-plugins](https://github.com/everyinfra/everyinfra-agent-plugins) | 2,057 | 17 | 2026-12-21 | 2026-09 | Apache-2.0 | 一把 key 接 139 个平台的 1,151 个数据接口 ✔；它同时是 OpenCLI 和两个 jackwener 命令行的赞助商，赞助位写的是"每千次调用 0.56 美元起" ✔ |
| [6551Team/opentwitter-mcp](https://github.com/6551Team/opentwitter-mcp) | 1,448 | 102 | 2026-11-14 | 2026-02 | MIT | MCP 服务，但推文不是它自己取的：要先去 newsliquid.com 领一个 token，连 6551.io 的服务；功能偏币圈（盯 KOL、关注事件）✔；收费没查到 ? |
| [TikHub/TikHub-API-Python-SDK](https://github.com/TikHub/TikHub-API-Python-SDK) | 974 | 87 | 2026-10-03 | 2022-12 | Apache-2.0 | TikHub 数据接口的官方 Python SDK，16 个以上平台，含推特和小红书 ✔；价格没查到 ? |
| [justoneapi/data-api](https://github.com/justoneapi/data-api) | 615 | 30 | 2026-09-08 | 2023-08 | 无 | Just One API 的接口目录：小红书、抖音、淘宝等；同作者另有 Python SDK（justoneapi-python，286 星）✔；价格没查到 ? |
| [BlockRunAI/blockrun-mcp](https://github.com/BlockRunAI/blockrun-mcp) | 393 | 42 | 2026-12-21 | 2026-01 | MIT | 按次付费的实时数据 MCP，含 X；用加密货币钱包按次付 ✔ |
| [Xquik-dev/x-twitter-scraper](https://github.com/Xquik-dev/x-twitter-scraper) | 240 | 25 | 2026-12-21 | 2026-02 | MIT | Xquik 的 X 接口和技能；每千条结果 0.15 美元，不用 X 开发者账号 ✔ |

另有几个不带仓库的：Scweet 的托管版（在 Apify 上，有免费额度）✔；submato/xhscrawl 作者卖的接口和云端 MCP ✔；Agent Reach 的云端版 ✔；last30days 依赖的 ScrapeCreators（1 万次免费，之后按量）✔。MediaCrawler 的公告里仍留着 TikHub、NodeMaven、ThorData 三家赞助商的致谢，分别是卖数据接口和卖代理的 ✔。

### 9.3 小红书的官方通道

没有查到面向个人开发者的内容读取接口 ?。上面几家卖小红书数据的，README 都没有说明它们和平台方是什么关系 ?。小红书的用户服务协议里，未经书面许可读取、统计数据是被明文禁止的（§13）✔。

### 9.4 只下载图片视频的（不在本篇范围）

[13 文档](./13-problem-first-usecases.md)的"万能下载"榜已经评过，这里只列名字和今天的星数：yt-dlp 217,320；cobalt 48,127；Douyin_TikTok_Download_API 22,061；res-downloader 21,972；gallery-dl 20,962；XHS-Downloader 13,717；TwitterMediaHarvest 1,341；XHS_Downloader_Android 706；Twitter-X-Media-Batch-Downloader 592 ✔。XHS-Downloader 的 README 里有"采集小红书作品信息"和 API、MCP 两种调用方式 ✔，但它的主线是提取下载地址，所以没有进 §5 的榜。

## 10. 怎么选

| 你的情况 | 建议 | 理由 |
|---|---|---|
| 给 Claude Code、Codex 这类助手用，只想问"小红书上怎么说" | Agent Reach | 只读、登录态留在本机、两个平台都有；按它的建议用小号。本机已经装了 1.6.0 |
| 想要标准的 MCP 工具 | 小红书：xiaohongshu-mcp；两个平台都要：OpenCLI | 前者是这一类里星数最高、许可干净（Apache-2.0）；后者一个工具两边都有命令。两者都有写操作的命令，接给 AI 时要限定只用读的 |
| 自己写代码批量取 | 小红书：Spider_XHS 或 xiaohongshu-cli；X：twscrape 或 Scweet | 前两个是纯接口调用，功能最全，但都没有可依赖的许可证（一个没有文件，一个 README 禁止商用）；后两个带账号池，适合量大 |
| 最怕被封号 | 只读的那几个：Agent Reach、twitter-web-exporter、OpenBiliClaw、chubbyskills | twitter-web-exporter 连请求都不自己发；chubbyskills 明说不做反爬对抗。但条款层面的风险一样有（§13） |
| 不想碰任何账号 | X：官方 API（§9.1）或付费服务（§9.2）；小红书：手工 | 小红书没有官方接口，付费服务也只是替你承担了账号风险，没有消除合规风险 |
| 只想看一两条 | X：yt-dlp 下视频，或者镜像接口读正文（§8）；小红书：打开 app 看 | 为一两条内容装一套工具不值得 |
| 商业用途 | 不要用这份榜单里的任何工具 | 两家的条款都禁止；小红书 2025 年有一桩判赔 490 万元的案子（§13）✔ |

## 11. 落选与撞名

**落选的几类**：

- **只下载、不取文字和评论**：XHS-Downloader（13,717 星）等，见 §9.4。
- **只发布、不读取**：dreammis/social-auto-upload（17,689 星，多平台自动上传）、BetaStreetOmnis/xhs_ai_publisher（2,104 星）等，候选池里这类最多。
- **写稿、做图为主的技能**：alchaincyf/huashu-design（32,658 星，产出小红书图文）、op7418/guizang-social-card-skill（8,608 星）等。它们的名字里带"小红书"，但不取内容。
- **只是别人的客户端**：autoclaw-cc/xiaohongshu-mcp-skills（284 星，装 xiaohongshu-mcp 的技能包）、xjh1994/opencli-admin（129 星，OpenCLI 的可视化外壳）、joeseesun/qiaomu-opencli-skills（1,000 星）。last30days 在小红书这边也属于这一类。
- **卖接口的广告仓库**：xhs996/xhs_spider（371 星，README 只剩联系方式）、zhugezifang/Awesome-xiaohongshu-download-Tools（288 星）、wosjjid695/xiaohongshu-xiazai（110 星）。
- **算法逆向的笔记**：Cloxl/xhshow（1,130 星，小红书签名纯算）、Cialle/RedCrack（264 星）、fa0311/TwitterInternalAPIDocument（729 星，每天自动更新的 X 内部接口文档）。它们是上面那些工具的"图纸"，自己不是取数工具。
- **只处理自己的数据**：timhutton/twitter-archive-parser（2,432 星，解析 X 导出的档案）、viperrcrypto/Siftly（3,105 星，本地书签整理）。
- **云端的**：OWWZO/cute-agent（336 星，云端研究助手）、lonely-dance-lab/viral-topic-distill（604 星，网页版要填 key）。

**撞名**：

- "agent-reach"：Panniantong/Agent-Reach 是正主；EdisonChenAI/agent-reach（233 星）2026 年 3 月 7 日建仓，之后没有推送 ✔。README 特意提醒 PyPI 上叫 `agent-reach` 的包不是本项目 ✔。
- "twitter-scraper"至少有五个：bisguzar 的（已归档）、n0madic 的（已归档）、the-convocation 的（Node 移植）、Xquik-dev/x-twitter-scraper（付费接口的客户端）、imperatrona 的（245 星，mmpx12 的下载器提到）✔。
- "MediaCrawler"有一串同名仓库：lewis-007/MediaCrawler（525 星）等，是 NanmiCoder 版本的分支或仿名，原仓库已经删了代码。
- "xhs"：ReaJason/xhs（Python 封装，停更）、xiaoxiunique/xhs（Nuxt 写的下载站，228 星）、2044145178/xhs（123 星），三个不相干。
- "x-mcp"：xpzouying/x-mcp 是小红书的浏览器插件；Infatoshi 的 x-mcp（x-cli 的作者）走的是 X 官方接口 ✔；ihuzaifashoukat/x-use（190 星）是另一个 X 的 MCP。
- "redbook"：lucasygu/redbook 是小红书命令行；"RedNote"现在指海外的 rednote.com，CreatorHub 把它和国内小红书分开列 ✔。
- "twikit"和"tweety"：两个不同的库；adhikasp/mcp-twikit 是 twikit 的 MCP 封装。

## 12. 难点与现实差异

1. **星数说明不了能不能用。** 候选池里星数最高的小红书工具（MediaCrawler）和第二高的 X 工具（Nitter）都已经归档；真正还在更新的大多是新项目：小红书前十里有 8 个是 2025 年 8 月以后建的，X 前十里有 6 个是 2026 年建的 ✔。
2. **登录是硬门槛，而且只有三种形态。** 扫码（xiaohongshu-mcp、Spider_XHS、XiaohongshuSkills）；从浏览器导 Cookie（xiaohongshu-cli、twitter-cli、twscrape、redbook）；直接在你登录的浏览器里操作（OpenCLI、OpenBiliClaw、autoclaw-cc 的技能）。账号密码登录这条路，tweety 的 README 说 X 已经不支持 ✔，twikit 的卖点因此打了折扣。
3. **风控是所有作者都在提的事。** xiaohongshu-cli 遇到 461、471 自动退避；xhs-cli 的作者说浏览器操作版"风控上应该比逆向版更真实"；autoclaw-cc 提醒控制频率；XiaohongshuSkills 有一段加粗的风险提示；twscrape 说条款不鼓励多账号；tweety 说滥用会把账号变成只读 ✔。指纹浏览器（AdsPower）和代理的推广位几乎出现在每个中文工具的 README 里 ✔。
4. **小红书读详情要 `xsec_token`。** 帖子 ID 加 `xsec_token` 缺一不可，这个值只在带它的链接或列表返回里有 ✔，所以"我知道笔记 ID 就能读"不成立。
5. **免登录的路线全靠第三方。** FxTwitter、Nitter、Jina 都不是 X 自己的服务，今天通明天不一定；Nitter 已经被律师函打掉 ✔。
6. **许可证经常不可依赖。** 两个进前十的小红书工具没有许可证文件（Spider_XHS、xiaohongshu-cli），另两个是自定义的（CreatorHub、Beav）；Spider_XHS 的 README 徽章和仓库实际不一致 ✔。
7. **README 的功能描述没有经过验证。** 这份榜单没有运行任何工具；"能取什么"都是作者的陈述。平台上一次改版，哪些还能用就会变。
8. **国内网络。** X 的任何接口不带代理都连不上；命令行工具不会自动用系统代理（实测记录 01）✔。小红书直连即可。
9. **付费的影子。** 开源工具的 README 里普遍挂着代理、指纹浏览器、付费接口的赞助或推广位，甚至同一作者既做开源命令行又卖接口（jackwener、submato）✔。选型时把它们当成获客入口来看。

## 13. 中国特殊情况：两家的风险条款与已有判例

**X 的条款** ✔（原文节选见 `data/xhs-twitter-fetch-tools/08_compliance/`）：

- 第 23 版（2026 年 10 月 9 日生效，用到 2027 年 1 月 17 日）："you cannot scrape the Services without X's express written permission, try to work around any technical limitations we impose"；"crawling or scraping the Services in any form, for any purpose without our prior written consent is expressly prohibited"。
- 2027 年 1 月 17 日生效的新版保留了同样的两句；页面注明第 3 节的改动在 2027 年 1 月 1 日先生效。
- robots.txt 对其余爬虫全部禁止，只对 Googlebot、Bingbot 等有条件开放，对 Google-Extended、meta-externalagent 等写明禁止 ✔。

**小红书的条款** ✔（《小红书用户服务协议》，页面写的更新日期 2026 年 3 月 23 日；页面是脚本渲染的，原文经网页阅读工具取到）：

- 3.4 条：未经书面许可，"不得复制、读取、采用、统计小红书平台的信息内容及相关数据"，不得销售和商业使用，不得向第三方提供。
- 4.1 条：不得反向工程；不得"以任何方式（包括但不限于盗链、冗余盗取、非法抓取、模拟下载、深度链接、假冒注册等）直接或间接盗取"内容；不得"通过非小红书公司开发、授权、许可的第三方软件、插件、外挂、系统，登录或使用小红书平台"。
- 2.3 条：账号仅限本人使用；平台可以封禁、注销、收回账号。
- 5.1 条：违约的处置有禁言、屏蔽信息、删除内容、封禁账号、注销账号。

按字面读，4.1 条把"用第三方软件登录"也列进了禁止行为，这份榜单里的小红书工具没有一个例外。社区公约（2023 年 2 月 23 日更新）里没有关于抓取的条款 ✔。

**国内已有的判例**：小红书诉厦门一家网络公司非法抓取数据案，杭州市中级人民法院终审，责令赔偿 490 万元并删除数据 ✔（读到的是腾讯新闻 2025 年 4 月 27 日的报道原文）。报道里写的被告行为是："通过频繁更换用户 ID、加速 IP 更换频率等技术手段，绕过小红书的技术保护措施，非法获取用户账号信息、发布内容、浏览点赞等数据"，加工后对外售卖；法院认定构成不正当竞争 ✔。这个案子针对的是绕过保护措施、批量抓取并售卖的商用爬虫，和个人用小号低频读几条笔记不是一回事；但条款本身不区分这两者。可能涉及的法律法规名称（反不正当竞争法、个人信息保护法、数据安全法、刑法关于非法获取计算机信息系统数据的规定）这里没有逐条核对 ?。

**实务上把风险压低的几件事**（判断）：用小号；只读不写；低频，不并发；不绕验证码；不抓评论里的个人信息，不转存、不转卖；数据只在本机用于个人研究。商业用途、对外提供数据服务，不要用这些工具。

## 14. 未能核实

- 所有工具现在是否还能取到数据。没有安装、没有运行，"能取什么"全部来自 README。
- 小红书有没有面向企业的官方数据接口（例如开放平台里的内容类接口）：没有查到，也没有逐一核对它的开放平台文档。
- 小红书用户服务协议的原文是经网页阅读工具渲染后读到的，没有和 App 内的文本逐字比对；英文版和 rednote 的条款没有读。
- 6551.io、TikHub、Just One API、Agent Reach Cloud 的价格。
- XActions、x-post-reader、x-tweet-fetcher 声称的不登录可读范围，只对 FxTwitter 的单条推文接口做了一次实测。
- twikit 的账号密码登录现在是否还能用；存下来的 Cookie 还能不能用。
- snscrape 现在是否完全不能用，只是根据它三年的停更和 X 不登录看不到内容推断。
- "可能涉及的法律法规"只列了名称，没有核对条文和其它判例。

## 15. 搜索词

GitHub 搜索 67 组，原文在 `data/xhs-twitter-fetch-tools/01_queries_input.tsv`。主要的几组：

| 组 | 查询 |
|---|---|
| 小红书（21 组） | 小红书；xiaohongshu；xhs；小红书 爬虫；小红书 采集；小红书 下载；xiaohongshu scraper；xiaohongshu crawler；xiaohongshu mcp；小红书 mcp；xiaohongshu skill；rednote；小红书 笔记；小红书 评论；小红书 搜索；xiaohongshu in:name |
| 推特（25 组） | twitter scraper；x twitter scraper；twitter crawler；twitter api scraper；tweet scraper；twitter scraper no api；twikit；twscrape；nitter；snscrape；twitter scraper python；twitter mcp；x mcp；twitter skill；twitter search api；twitter archive；twitter thread；twitter replies；twitter bookmarks；twitter in:name scraper |
| 多平台（8 组） | social media crawler；social media scraper；media crawler；social media downloader；gallery-dl；sns scraper；agent-reach；opencli browser |
| 只搜 README（6 组） | `"小红书" in:readme mcp`；`"小红书" in:readme skill`；`"xiaohongshu" in:readme "twitter"`；`"小红书" in:readme "twitter"`；`"x.com" in:readme scraper`；`"TweetDetail" in:readme` |
| 代码搜索（4 组） | `filename:SKILL.md` 加 小红书、twitter、xiaohongshu 各一组；`filename:README.md "小红书" "推文"` |

网页搜索 2 次：小红书用户协议里的抓取条款（给出了协议页的地址）；小红书诉数据抓取不正当竞争判例（给出了 490 万元案的报道）。其余事实来自直接读 X 的条款页（两版）、X API 的三个文档页、腾讯新闻的那篇报道、小红书的协议页和社区公约，以及两家的 robots.txt。
