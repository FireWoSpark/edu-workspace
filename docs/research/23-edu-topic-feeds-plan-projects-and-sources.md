# 23 · EDU Topic Feeds：怎么搭、同类项目 Top 10、信息源 Top 10

> 调研日：2026-12-20，分三部分。同日补读了 Edu AI Builders 目录的采集做法，更正了结论第 7 条（见 §4.3）。规划是判断；同类项目的星数、fork 数、最后推送、许可证由主笔用 GitHub 仓库 API 复核（49 个仓库，另加 Edu AI Builders 的两个仓库），"做什么"来自主笔读的 README；信息源是主笔当天用两个新脚本实测的 151 个不重复网址，原始结果在 [data/topic-feeds/](./data/topic-feeds/)。agent-pulse 的结构来自主笔读的本机 skill 文件，它的代码目录在这台机器上没有找到。没有派子代理，也没有部署任何项目。
> 证据标注：`✔` 主笔亲自读到（GitHub API、README、抓取结果、skill 文件）；`○` 只看到检索摘要，主笔没有读原文；`?` 未核实或没找到。§3 整节是主笔的意见，不是读到的事实。
> 相关：[15 · 调研是怎么做出来的](./15-how-the-agent-research-works.md)（规划沿用它总结的三条原则）· [02 · 技术栈](./02-tech-stack.md) · [README](./README.md) 里"还没解决、需要继续验证的"九条（规划的"观察清单"由它起步）· [调研脚本](./playbook/README.md)

## 1. 结论先行

**一、怎么搭（判断，详见 §3）**

1. **不用从零做。** 你本机已经有一套同类流水线：给光互连做情报的 agent-pulse，已经有"信源登记、tier 分层、影子源健康检查、每日自动采集、导出评审队列"这几样，GitHub Actions 每天 12:17 UTC 自动跑 ✔（据 skill 文件）。EDU 只需要给它加一个信源包和一套判读规则。
2. **规划里最要紧的是三条硬规则。** 一是先分层再进门：一手源沾题就收，二手源要两个独立来源同时报才算数（沿用 agent-pulse 的 readiness 门）；二是没打开原文的条目只能进"待核"栏，不进日报正文；三是拿 01–22 号文档里已知的事件做回放测试，看流水线会不会漏。
3. **分六周，每周有验收。** 第 1 周不写代码，先把订阅挂上人工读五天，拿到"每天真正值得看的有几条"这个基线。
4. **角色分工照抄现成项目。** 采集适配学 RSSHub，筛选打分学 AIHOT 和 Horizon，政策页监控学 changedetection.io，阅读用 Folo 或 Miniflux。

**二、同类项目 Top 10**

5. **前六名都是通用工具，六万星到三万七千星**：TrendRadar、huginn、RSSHub、Folo、glance、changedetection.io ✔。
6. **和你想做的事最像的是第 9、10 名。** Horizon（16,069 星）按"编辑规则"给多源内容打分、去重、合并同一事件，出中英日报；AIHOT（12,363 星）的 README 第一句就是"把信源换成你的，把精选标准换成你的 KnowHow，它就是你的行业热点站" ✔。
7. **教育类专做一个"发现目录"的小项目是有的，但不是新闻流。**（2026-12-20 当天更正：原先这里写的是"没有找到"，漏掉了下面这个。）Edu AI Builders 网站仓库的 `/directory` 目录，用一组教育类查询在 GitHub 上持续发现仓库和技能：登记表 3,675 条，默认展示 2,743 条、待复查 1,095 条，另有 68 篇 arXiv 论文 ✔。它只收元数据，没有摘要、没有事件合并；线上数据停在 2026-11-07 ✔。它的查询配置和"登记、刷新、审核"的做法可以直接借来当 GitHub 这一路信源（判断，见 §4.3）。另有一个 1 星的职业教育新闻技能 ○（仓库描述）。

**三、信息源 Top 10（实测）**

8. **能直接订阅、又高相关的集中在四类**：arXiv 检索接口（40 条里 33 条沾题）、AI 教育期刊目录（81 条全部沾题）、HN 的 Algolia 接口（50 条里 25 到 46 条沾题）、芥末堆的订阅（50 条里 36 条沾题）✔。
9. **中文行业媒体里只有芥末堆有订阅。** 多知网要抓网页（只有 http 能通），中国教育新闻网也要抓网页，日期写在网址里；两家当天都有新内容 ✔。
10. **RSSHub 的公共实例在这台机器上全部用不了。** 试了 5 个实例，4 个连接失败或 503、1 个域名在售 ✔。当天晚上带代理重测：主站 rsshub.app 从连接失败变成 403 人机验证，其余实例仍然连不上 ✔。教育部、中国政府网、知乎热榜这些靠它转出来的路由都取不到 ✔。但教育部、中国政府网、网信办的列表页可以直接抓，而且都是近三天内更新的 ✔。所以政策这一类不依赖 RSSHub 也能做。
11. **英文头部媒体抓不到。** EdSurge 没有订阅地址，EdWeek、EdTech Review 返回 403，THE 是人机验证页 ✔。能用的英文教育媒体是 The 74、Hechinger Report、Education Next、K-12 Dive、Higher Ed Dive、Inside Higher Ed、EdTech Hub；eSchool News 要走代理才能用（订阅 200 条，最近一条 2 天前），直连是 403 ✔。
12. **三处实测出来的坑。** Elsevier 的期刊订阅不带日期，要看 HTTP 的 Last-Modified；OpenAlex 会返回未来日期（期刊的期号日期）；主题词粗筛会漏掉标题里没有教育词的源（One Useful Thing 20 条命中 0 条）✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 主题 | "AI 教育相关信息"，范围与 01–22 号文档一致：政策、产品与市场、学习科学与证据、开源项目与工具、观点与教程 |
| Topic Feeds | 围绕一个主题，持续从多个信源取最新内容，做筛选、去重、摘要和告警的应用。本篇只做规划，不实现 |
| 同类项目收什么 | 开源项目，核心功能至少占一条：把多个信源的内容聚到一起；为没有订阅的网站生成订阅；按主题筛选、摘要或告警；监控网页变化 |
| 同类项目排除什么 | 只读不聚合的 RSS 客户端；只做存档的；一次性出报告的深度调研 agent；已归档的。它们列在 §4.4 |
| 信息源收什么 | 中国的政策一手站，中外教育行业媒体，教育类期刊与预印本，开源与讨论社区，厂商与数据机构 |
| 信息源怎么排 | 三条同时满足才进榜：(a) 本机实测取得到，订阅、接口或列表页都算；(b) 近三天内有更新（期刊订阅看 Last-Modified）；(c) 实测样本里过半沾题，或者是必须盯的政策一手站。先排一手（政策、研究、开源与讨论），再排行业媒体；同一层里按沾题比例排 |
| 沾题 | 标题加摘要里同时出现"AI 词"和"教育词"的条目算"AI×教育"，只出现教育词的算"仅教育"。词表在 `09_check_feeds.sh` 里。它只用来粗筛，不等于人工判定的相关度 |
| 方法 | GitHub 搜索 26 组关键词加 3 个 topic；API 复核 49 个仓库；读了 19 个仓库的 README 开头；实测 116 个订阅与接口网址、35 个网页；GitHub 检索接口另做 14 组计数。同日补读 Edu AI Builders 网站仓库的采集脚本、查询配置、登记表和改版文档（已提交版本 ca9fd60），数字用隔离模式的 Python 从登记表里数出来；当天晚上带代理重测了实测中失败的 60 个订阅与接口网址、7 个网页 |
| 没做的 | 没有部署或运行任何项目，包括 Edu AI Builders 的采集脚本；没有打开 agent-pulse 的代码；信源只测了"能不能取到、新不新、沾不沾题"，没有连续多日观察稳定性；公众号、知乎、微博、小红书没有实测（见 §9） |

## 3. 规划：EDU Topic Feeds 怎么搭（判断）

### 3.1 定位与三种产出

把 01–22 号文档这种"一次性深度调研"变成"每天自动跑的流水线"。产出三样东西：

| 产出 | 频率 | 内容 | 给谁看 |
|---|---|---|---|
| 每日清单 | 每天 | 昨天新增里值得看的，按重要度排，每条一句话加链接加证据等级，不超过 30 条 | 当天扫一眼 |
| 每周综述 | 每周五 | 把同一事件的多篇报道合成一条，写清"和 01–22 号文档哪条结论有关、是一致还是冲突" | 决定要不要更新文档 |
| 即时告警 | 触发式 | 政策（禁令、放开、新规）、单笔过亿的融资、论文撤稿或更正 | 不想漏的几件事 |

### 3.2 复用 agent-pulse：已有的和要补的

主笔读的是本机 `optical-interconnect-intel` 这个 skill 的说明文件，代码目录没有找到，下面"已有的"一栏都来自那份说明 ✔。

| agent-pulse 已有（据 skill 文件） | EDU 这边要不要 | 要补什么 |
|---|---|---|
| 信源定义写在 `src/catalog/*.ts`，一个领域一个文件 | 要 | 新增一个 `edu-sources` 信源包，先放 §5 的 10 个加备选 |
| 信源分 tier1 到 tier4 | 要 | 分层口径照搬，名字换成 §3.4 的 T1 到 T4 |
| 影子源：观察期通过"7 天 × 20 次健康检查"才自动激活 | 要 | 新源一律先当影子源 |
| 每日自动采集（GitHub Actions）、`sources:audit` 信源健康审计、`export` 导出 | 要 | 不用改 |
| 评审队列：带标签、置信度不低于 60 的事件才进 | 要 | 标签换成 EDU 的分类（§3.3 第四条） |
| keystone 产业链图谱、带源边、`gate.sh` 质检 | 暂时不要 | 换成一张"观察清单"：README 里九条待验证问题，加 01–22 号文档的关键数字 |
| 周报模板（关键事件、进展、变更、待证实、下周关注） | 要 | 五段照用，"图谱变更"一段换成"文档要不要改" |

### 3.3 七个部件

以下七条是判断，每条后面写的是"照哪个现成项目做"。

1. **信源登记表。** 每行一个源：编号、名称、地址、取法（rss、atom、api、html 四种）、层级、语言、栏目、解析器、最低置信度。照 agent-pulse 的 catalog 做。
2. **采集器。** 订阅和接口直接取；没有订阅的列表页，每个源写一个小解析器。实测有四种情况要分别处理（§5.3）：日期在网址里、只有 http 能通、XML 不合规、内容靠脚本加载。采集适配学 RSSHub（自建），政策页的"变了就报"学 changedetection.io。
3. **规范化与去重。** 每条存：标题、规范链接、发布时间、来源、层级、抓取时间、原文快照的哈希。同一事件的不同报道合成一簇，学 Horizon 的做法（每个 profile 内合并重复报道）和 AIHOT 的"按有多少来源在报道排热度"。
4. **相关性与重要度。** 两道：先用主题词表粗筛（省 钱），再让模型打两次分。学 AIHOT："用大模型先筛一遍、再独立打两次分" ✔。分类用 01–10 号文档的章节：政策合规、产品与商业模式、学习科学与证据、开源项目与工具、融资与市场、观点与教程。
5. **摘要与证据。** 每条必须带原文链接和一句原文引语；摘要里的数字必须能在原文里找到。这一条来自 15 号文档的教训（模型记错的 9 个例子）。证据标注沿用这套文档的写法：`✔` 打开过原文，`○` 只读了标题或摘要。
6. **输出。** 每日清单和周报写成 Markdown 放进这个工作区；再反向输出一个 RSS，给 Folo 或 Miniflux 读；告警走你已有的推送渠道。Horizon 的输出方式最全（Markdown、Pages、邮件、微信、webhook）✔。
7. **评测。** 三件事：信源健康（几天没更新就报警）；每周人工标 50 条算准确率；拿回放集测漏报（§3.5 第 4 周）。

### 3.4 条目怎么进门

| 层级 | 是什么 | 例子（都是实测可取的） | 进门规则 |
|---|---|---|---|
| T1 一手 | 发布者本人发的 | 教育部、中国政府网、期刊目录、arXiv、GitHub 仓库、厂商公告 | 过主题词就进候选；模型只写摘要，不打分 |
| T2 行业媒体 | 以教育或 AI 为业的媒体 | 芥末堆、多知网、中国教育新闻网、The 74、EdTech Hub | 模型相关度打分（0 到 3）不低于 2；同一事件被两个 T2 报道就升一级 |
| T3 综合与社区 | 面向大众的媒体和讨论区 | HN、Product Hunt、OpenAI 和 Google 的博客、量子位 | 相关度必须是 3，而且写明用在了什么教育场景 |
| T4 待证实 | 自媒体、转载、个人帖子 | 公众号转载、X 上的传言 | 只进"待核"栏，不进日报正文；一周内没人证实就丢 |

### 3.5 分六周落地

| 周 | 做什么 | 验收标准 |
|---|---|---|
| 第 1 周 | 不写代码。用 Folo 或 Miniflux 把 §5 主表和 §5.1 里能订阅的源挂上，人工读五天；同时建信源登记表，先放 20 个源 | 有一张五天的记录：每天新增多少条、真正值得看的有几条。这个数就是后面的基线 |
| 第 2 周 | 采集器。订阅和接口类的源跑通，存进 SQLite；要抓网页的源各写一个解析器；接上定时任务 | 连续五天无报错，每天的条数和第 1 周的记录对得上 |
| 第 3–4 周 | 筛选与摘要。主题词粗筛加模型两次打分，套上日报模板，每天出一份 Markdown；第 4 周做回放测试 | 日报每天不超过 30 条，抽 50 条人工看，"值得读"的占六成以上；回放集里的事件八成以上被抓到 |
| 第 5–6 周 | 告警和周报。告警词表、周报模板、"和文档哪条结论有关"的对照 | 连续两周出周报；告警没有连续误报 |

回放集这样建：从 README 的"关键数字速查"里挑有明确日期的事件，比如 2026-04-22 的元分析撤稿、2026-12 中办国办的基础教育意见、2026-07-15 施行的拟人化互动服务管理办法 ✔。把流水线倒回那几天，看这些事会不会被抓到、能不能排进当天前十。

第 6 周之后再考虑：公众号（§9）、X 列表、知识图谱。

### 3.6 技术选型与成本

- **语言**：二选一。直接并进 agent-pulse 就用 TypeScript；独立做就用 Python，和 playbook 的脚本、本机的 uv 环境一致。
- **存储**：SQLite，加全文检索。每天几百条，用不上别的。
- **调度**：GitHub Actions（agent-pulse 已有每日任务）或本机 launchd。
- **模型**：粗筛和打分用便宜模型，只写摘要的用强模型。
- **预算**（估算，没有实测）：每天 300 条、每条 800 个 token 左右，一天约 24 万个 token。
- **阅读端**：Folo（本地、多端、自带 AI）或 Miniflux（有 API、轻）。

### 3.7 风险与现实差异

以下每条都有实测或文档依据，写在括号里。

1. **公共 RSSHub 不可靠。** 这台机器上 5 个公共实例一个都连不上（§5.2）。要么自建，要么像 §5 主表第 1、2、8、9 行那样直接抓列表页。
2. **英文头部媒体抓不到。** EdSurge、EdWeek、THE 都取不到（§5.2）。这几家只能人工读，或者等浏览器通道。
3. **公众号没有稳妥的订阅办法。** 最常用的 wewe-rss 已经归档，最后一次推送是 2026-03-20 ✔；替代品 we-mp-rss 还在更新，但许可证接口没有识别出来 ✔。用之前要自己看条款。
4. **期刊订阅不带日期。** Elsevier 的三个订阅都是这样，要用 HTTP 的 Last-Modified 判断新不新（§5.1）。
5. **主题词粗筛会漏。** 标题里没有教育词的源会被判成零分，One Useful Thing 就是例子（§5.1）。所以要留一道"被筛掉的抽样给人工看"。
6. **模型会记错。** 15 号文档记了 9 个例子。对策是每条带引语、数字必须能在原文里找到。
7. **版权。** 日报只存链接、一句话和引语，不存全文（判断）。
8. **量大的接口要排序而不是全收。** GitHub 近 7 天带 ai-tutor 话题的仓库就有 253 个有推送 ✔，全收没有意义，要按星数和是否新建排。

### 3.8 待你拍板的五件事

1. 范围：只盯"AI 教育"，还是连同教育大盘（政策、招生、双减这类）一起收。
2. 语言：中文和英文各占多少。实测能用的英文源比中文源多（§5.1）。
3. 并进 agent-pulse，还是单独做一个。
4. 推送走哪个渠道。
5. 每周的模型预算上限。

## 4. 同类项目 Top 10

| # | 项目 | Stars | forks | 最后推送 | 许可证 | 类型 | 做什么 | 在 EDU Topic Feeds 里照它做什么 |
|---|---|---|---|---|---|---|---|---|
| 1 | [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | 64,511 | 24,995 | 2026-12-18 | GPL-3.0 | 热点监控 | 聚合多平台热搜，按关键词或自然语言写的兴趣筛选，推送到企业微信、飞书、钉钉、Telegram、邮件 | 告警层：兴趣用自然语言写 |
| 2 | [huginn/huginn](https://github.com/huginn/huginn) | 50,824 | 4,384 | 2026-12-20 | MIT | 自动化 agent | 建 agent 读网页、监听事件、触发动作 | 编排层：老而稳的参照 |
| 3 | [DIYgod/RSSHub](https://github.com/DIYgod/RSSHub) | 47,732 | 10,338 | 2026-12-20 | AGPL-3.0 | 订阅生成 | 给没有订阅的网站生成 RSS，README 自称 5,000 多个实例 | 采集适配层，要自建 |
| 4 | [RSSNext/Folo](https://github.com/RSSNext/Folo) | 39,524 | 2,172 | 2026-12-18 | AGPL-3.0 | AI 阅读器 | 把博客、新闻、播客、社交账号放进一个时间线，能向 AI 提问 | 阅读层 |
| 5 | [glanceapp/glance](https://github.com/glanceapp/glance) | 38,725 | 1,567 | 2026-12-12 | AGPL-3.0 | 自托管仪表盘 | 用小部件把 RSS、Reddit 等放在一屏 | 展示层，可选 |
| 6 | [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | 36,545 | 2,356 | 2026-12-18 | Apache-2.0 | 变更监控 | 监控网页变化，带 LLM 摘要，通知到 Discord、Email、Slack、Telegram、Webhook | 政策列表页的"变了就报" |
| 7 | [dailydotdev/daily](https://github.com/dailydotdev/daily) | 20,193 | 580 | 2026-12-13 | AGPL-3.0 | 个性化资讯流 | 面向开发者的个性化新闻流、社区、搜索 | 参照：单一职业主题的资讯流长什么样 |
| 8 | [FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS) | 16,818 | 1,414 | 2026-12-19 | AGPL-3.0 | 自托管聚合器 | 自托管的订阅聚合器 | 阅读层 |
| 9 | [Thysrael/Horizon](https://github.com/Thysrael/Horizon) | 16,069 | 2,360 | 2026-12-20 | MIT | 新闻雷达 | 收 RSS、HN、Reddit、Telegram、X、GitHub；按 profile 打分、去重、合并同一事件；出中英日报，送到 Markdown、Pages、邮件、微信、webhook | 最接近的参照：筛选和输出 |
| 10 | [KKKKhazix/AIHOT](https://github.com/KKKKhazix/AIHOT) | 12,363 | 2,821 | 2026-12-20 | MIT | 行业热点站框架 | 每天从一批信源收资料，模型先筛一遍、再独立打两次分；把同一件事聚成一个事件，按有多少来源报道排热度；每天出日报。提示词和入选门槛都开源 | 最接近的参照：换行业就能用 |

星 / fork 比：TrendRadar 2.6、RSSHub 4.6、AIHOT 4.4，fork 数接近星数的三到四成。这三家都是"fork 下去自己部署"的用法， fork 多有合理解释，但原因主笔没有查 ?。第 11 名是 miniflux/v2（10,050 星，Apache-2.0，带 API 的轻量阅读器），第 12 名是 RSS-Bridge/rss-bridge（9,414 星，给没有订阅的网站生成订阅）✔。

### 4.1 主笔读原文补充

- **TrendRadar。** README 第一句是"最快 30 秒部署的热点助手"。筛选漏斗按相关性分数、网站权威度、近几天的新鲜度、每个主题最多几条层层把关；兴趣写在 `ai_interests.txt` 里，"用日常语言写下关注方向，无需学习关键词语法" ✔。另有 MCP 服务，可以让 agent 直接查热点 ✔。
- **Horizon。** README 原文："A profile is a reusable set of editorial rules: what belongs, what's worth keeping, and what to write." 一个 profile 可以指定给某个源，也可以让 AI 挑 ✔。架构图说明是"十个源进一条由 profile 驱动的流水线，带历史和联网搜索工具，送到 Markdown、Pages、邮件、微信、webhook" ✔。
- **AIHOT。** README 里写开源的理由是："这半年，很多做法律、做 HR、做金融、做贵金属的朋友问我，能不能也给他们的行业做一个。" ✔。它的站点是 aihot.news ✔。
- **RSSHub 与 Folo。** RSSHub 的 README 写两家是搭配用的 ✔。
- **changedetection.io。** README 标题是 "Detect Website Changes Automatically"，功能里列了 "LLM Change summaries and triggers" ✔。

### 4.2 和"行业主题情报站"最像的小项目

这些星数不大，但和"给一个行业做主题情报"是同一件事，值得读它们的信源表和提示词。按星数排。

| # | 项目 | Stars | 最后推送 | 做什么 |
|---|---|---|---|---|
| 1 | [TideDra/zotero-arxiv-daily](https://github.com/TideDra/zotero-arxiv-daily) | 6,211 | 2026-12-01 | 按你的 Zotero 文献库每天推荐新论文 ✔（仓库描述）。论文流的现成做法 |
| 2 | [plenaryapp/awesome-rss-feeds](https://github.com/plenaryapp/awesome-rss-feeds) | 2,935 | 2026-10-05 | 订阅源清单，带 OPML 文件 ✔（仓库描述） |
| 3 | [Jesseovo/last30days-skill-cn](https://github.com/Jesseovo/last30days-skill-cn) | 2,417 | 2026-12-15 | 技能：检索 8 个平台最近 30 天的讨论，附每日全网热榜 ○（仓库描述） |
| 4 | [wuyoscar/AISafetyHot](https://github.com/wuyoscar/AISafetyHot) | 2,035 | 2026-12-20 | 单一主题（AI 安全）的每日新闻加论文加事件站；README 当天是"今日 5 条" ✔。许可证接口没有识别出来 |
| 5 | [LearnPrompt/ai-news-radar](https://github.com/LearnPrompt/ai-news-radar) | 1,849 | 2026-12-20 | 技能加 GitHub Actions 加在线站；"把分散消息合并成故事线"，对 agent 说"今天 AI 圈有什么" ✔ |
| 6 | [justlovemaki/CloudFlare-AI-Insight-Daily](https://github.com/justlovemaki/CloudFlare-AI-Insight-Daily) | 1,836 | 2026-12-20 | 跑在 Cloudflare Workers 上，收行业新闻、热门开源、论文、大 V 言论，用 Gemini 写摘要，发到 GitHub Pages ✔ |
| 7 | [vigorX777/ai-daily-digest](https://github.com/vigorX777/ai-daily-digest) | 1,659 | 2026-02-15 | 从 90 个技术博客抓文章，AI 评分后出日报；十个月没更新 ○（仓库描述） |
| 8 | [anyant/rssant](https://github.com/anyant/rssant) | 1,655 | 2026-12-01 | 蚁阅，RSS 阅读器 ✔（仓库描述） |
| 9 | [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills) | 1,385 | 2026-10-14 | 14 个采集技能（抖音、B 站、小红书、公众号、X、播客）加每日情报简报 ○（仓库描述） |
| 10 | [cclank/news-aggregator-skill](https://github.com/cclank/news-aggregator-skill) | 1,338 | 2026-05-27 | 全网新闻聚合技能，能读正文再解读 ○（仓库描述） |
| 11 | [finaldie/auto-news](https://github.com/finaldie/auto-news) | 915 | 2025-07-19 | 个人新闻聚合，多源加 LLM；一年多没更新 ✔（README） |
| 12 | [edu-ai-builders/edu-ai-builders-site](https://github.com/edu-ai-builders/edu-ai-builders-site) | 1 | 2026-11-07 | 教育类开源资源的发现目录：按查询在 GitHub 上找仓库、技能、数据集和基准，登记后定期刷新一小部分；另有 68 篇 arXiv 论文 ✔（读了采集脚本、查询配置和登记表，见 §4.3）。没有许可证；线上数据停在 2026-11-07 |
| 13 | [774613608/vocational-education-news-skill](https://github.com/774613608/vocational-education-news-skill) | 1 | 2026-06-17 | 教育类的新闻流只找到这一个：职业教育新闻检索与报告生成技能 ○（仓库描述） |

### 4.3 教育类专做一个的：Edu AI Builders 目录的取法

2026-12-20 补读。Edu AI Builders 是一个教育开源资源的目录站，仓库 1 星、没有许可证。它做的事和 Topic Feeds 里 GitHub 这一路信源是同一件：按教育类的查询持续找仓库和技能，登记下来，定期刷新。现行正本在网站仓库的 `radar/` 目录里；旧的独立仓库 `ywEdAi/eduos-github-radar`（1 星，最后推送 2026-10-11）从 2026-11-06 起只作历史保留 ✔。

主笔读的是网站仓库已提交的版本（ca9fd60，与远端最新提交一致）里的采集脚本、查询配置、登记表和改版文档，没有运行它的任何脚本。下面五步和数字都是读出来的 ✔：

| 步骤 | 怎么做 | 规模 |
|---|---|---|
| 发现 | 全部靠 GitHub 搜索接口，查询写在配置里：仓库搜索 110 个（旧矩阵 56、目录轮换 24、构建者 30），代码搜索 120 个（都是 `filename:SKILL.md` 加教育词，中英各一条）；另有 40 个种子，以及 openai/plugins、anthropics/skills 这类第一方技能合集 | 登记表 3,675 条仓库记录、194 个技能；96% 是 7–8 月攒下的，之后每次运行新增几条到几十条 |
| 登记 | 按 GitHub 的数字仓库 ID 去重，仓库改名也不会重复；每条分开记第一次见到、最后一次见到、最后一次取数的时间，以及是哪个查询发现的 | 3,648 条通过接口核实；27 条未核实或已失效，不进公开目录 |
| 刷新 | 每次运行有上限：最多刷新 30 条最旧的记录、跑 1 个目录查询、轮换 8 个构建者查询；游标存盘，跑不完的下次接着跑。接口说"没变"（304）就跳过；碰到限流按对方给的时间等，要等超过 15 秒就停下 | 10-26 那次用了 133 次接口请求，11-07 那次 217 次；按每周 30 条算，全库轮一遍要 120 周 |
| 审核 | 规则只看仓库自己的名称、简介和 topics，不看是哪个查询搜到的：有明确复用角色的进默认展示，说不清的进"待复查"，确认离题的下架，记录保留、可以撤销 | 默认展示 2,743、待复查 1,095、下架 4 |
| 导出 | 每次运行先存快照；校验不过不替换公开文件；公开文件只放白名单里的字段；导出日期不冒充核实日期 | 线上目录 3,838 条 |

站上别的内容各有各的来路 ✔：论文 68 篇来自 arXiv 接口（3 个查询，每个最多 20 条，按提交日期倒序，请求间隔 3.1 秒）；精选课程资源 13 条是人工写进配置的，脚本只核对许可证文件的哈希、固定的提交号和演示页能不能打开；X 上的线索靠一个每日任务做 6 组 `site:x.com` 网页搜索，目前一条都没采到；`/learn` 的 7 门课 74 节不走采集，`/learning-sciences` 的 180 个条目是从另一个仓库按提交号整份复制的静态快照。

**值得借的（判断）**

- **查询配置可以直接当 GitHub 信源的起手式。** 230 个查询是现成的中英对照，都排除了已归档的仓库。
- **登记表的字段约定。** 稳定 ID 去重、三个时间分开记、每条带来源，和 §3.3 的"信源登记表""规范化与去重"是同一套思路，可以直接定成字段。
- **有界轮换。** 每周固定预算，宁可慢也不失控，对只有一个人维护的项目是现实的做法。
- **失败时的规矩。** 单条失败保留上一次的观察并标出来；整批失败不替换公开文件。

**它的短板，也正是 Topic Feeds 要补的（判断）**

- **只是目录，不是流。** 没有"这段时间新出了什么"的筛选和摘要，没有事件合并，相关度靠正则关键词。
- **噪声大。** 搜索连 README 一起匹配，星数最高的几条是 freeCodeCamp、public-apis 这类通用仓库；1,050 条"看不出复用角色"；1,577 条接口没识别出许可证。
- **新鲜度不够。** 线上目录里 88% 的条目最后一次核实是 2026-09-22，最近一次是 2026-11-07；线上文件到调研日已经 43 天没有换过。
- **自动化挂在本机。** 每周一 09:00 的桌面定时任务，要电脑开着；准备好的云端每日工作流因为令牌缺权限没能发布。
- **没有许可证。** 代码不能直接拿来改，做法和查询配置可以参考。

### 4.4 相邻但不算同类的

| 项目 | Stars | 为什么在这里 |
|---|---|---|
| [karakeep-app/karakeep](https://github.com/karakeep-app/karakeep) | 31,326 | 书签管理，带 AI 自动打标和全文搜索；主业不是订阅流 ✔（仓库描述） |
| [ArchiveBox/ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | 29,235 | 网页存档。可以做"原文快照"那一环 ✔（仓库描述） |
| [Alibaba-NLP/DeepResearch](https://github.com/Alibaba-NLP/DeepResearch)、[dzhng/deep-research](https://github.com/dzhng/deep-research) | 20,224、19,996 | 一次性出报告的深度调研 agent，不是持续跟踪 ✔（仓库描述） |
| [Ranchero-Software/NetNewsWire](https://github.com/Ranchero-Software/NetNewsWire)、[yang991178/fluent-reader](https://github.com/yang991178/fluent-reader) | 10,626、9,840 | 纯 RSS 客户端 ✔（仓库描述） |
| [cooderl/wewe-rss](https://github.com/cooderl/wewe-rss) | 9,605 | 公众号转订阅，基于微信读书；已归档 ✔ |
| [rachelos/we-mp-rss](https://github.com/rachelos/we-mp-rss) | 5,421 | 公众号助手，还在更新；许可证接口没有识别出来 ✔ |
| [vikiboss/60s](https://github.com/vikiboss/60s)、[imsyy/DailyHotApi](https://github.com/imsyy/DailyHotApi)、[tophubs/TopList](https://github.com/tophubs/TopList) | 6,032、4,133、4,720 | 热榜接口与聚合，不分主题 ✔（仓库描述） |
| [simonlin1212/Vibe-Research](https://github.com/simonlin1212/Vibe-Research) | 4,328 | A 股投研工作台，含产业资讯；和 agent-pulse 是同一种做法 ✔（仓库描述） |

## 5. 信息源 Top 10（2026-12-20 实测）

| # | 信息源 | 类别 | 怎么取 | 实测 | 为什么是它 |
|---|---|---|---|---|---|
| 1 | [教育部 · 工作动态](http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/)（另看[中央文件](http://www.moe.gov.cn/jyb_xxgk/moe_1777/moe_1778/)） | 一手 · 政策 | 抓列表页 | 工作动态最新 2026-12-18，页面上 17 条教育类链接；中央文件最新 2026-12-02 ✔ | 教育政策的第一手；没有订阅地址 |
| 2 | [中国政府网 · 最新政策](https://www.gov.cn/zhengce/zuixin/) | 一手 · 政策 | 抓列表页 | 最新 2026-12-15 ✔ | 跨部门的文件在这里先出，比如中办国办那类 |
| 3 | [arXiv 检索接口](http://export.arxiv.org/api/query?search_query=abs:%22intelligent+tutoring%22+OR+abs:%22AI+tutor%22+OR+abs:%22AI+tutoring%22+OR+%28abs:education+AND+abs:%22language+model%22%29&max_results=40&sortBy=submittedDate&sortOrder=descending) | 一手 · 研究 | 接口（Atom） | 40 条，最近一条 2 天前，33 条沾题 ✔ | 检索式可以随时改；预印本比期刊早几个月 |
| 4 | [Computers and Education: Artificial Intelligence 目录](https://rss.sciencedirect.com/publication/science/2666920X) | 一手 · 研究 | 订阅 | 81 条，全部沾题；订阅里不带日期，HTTP 的 Last-Modified 是 2026-12-19 ✔ | 刊名就是主题；同类见 §5.1 |
| 5 | GitHub 检索接口 | 一手 · 开源 | 接口 | 近 7 天有推送的仓库：ai-education 话题 106 个，ai-tutor 话题 253 个，名称或描述里写 AI tutor 的 715 个 ✔ | 01、19、20 号文档的开源榜都从这里来；要按星数排 |
| 6 | HN 的 Algolia 接口 | 一手 · 讨论 | 接口（JSON） | 检索 AI tutoring：50 条，最近一条当天，三次实测分别 46、29、25 条沾题；检索 AI education：38 条沾题 ✔ | 英文圈产品发布和讨论的第一现场 |
| 7 | [芥末堆](https://www.jiemodui.com/rss) | 行业媒体 · 中文 | 订阅 | 50 条，最近一条 2 天前，36 条沾题（22 条 AI×教育，14 条仅教育）✔ | 中文行业媒体里唯一有订阅、又高相关的 |
| 8 | [多知网](http://www.duozhi.com/) | 行业媒体 · 中文 | 抓列表页，只能走 http | 最新 2026-12-20；首页 7 条 AI×教育链接、12 条教育链接 ✔ | 融资和公司报道最密；https 连不上，/feed 是 404 |
| 9 | [中国教育新闻网](http://www.jyb.cn/) | 行业媒体 · 中文 | 抓列表页，日期在网址里 | 最新 2026-12-20；首页 8 条 AI×教育链接、157 条教育链接 ✔ | 中国教育报的官网，一手报道多 |
| 10 | [The 74](https://www.the74million.org/feed/) | 行业媒体 · 英文 | 订阅 | 25 条，最近一条当天，21 条沾题 ✔ | 本机能取到的英文教育媒体里更新最快、沾题最多 |

GitHub 那一行的算法：`gh api -X GET search/repositories -f q='topic:ai-education pushed:>2026-12-13' -f per_page=1 --jq .total_count` ✔。

### 5.1 备选：实测可用，没进前十

| 信息源 | 怎么取 | 实测 | 备注 |
|---|---|---|---|
| [CERNET](https://www.cernet.edu.cn/) | 抓列表页，日期在网址里 | 最新 2026-12-18；首页 9 条 AI×教育链接、31 条教育链接 ✔ | 08 号文档引过；头条多是教育部领导的讲话 |
| [网信办](https://www.cac.gov.cn/) | 抓首页 | 最新 2026-12-18 ✔ | 拟人化互动服务管理办法的发布机关 |
| [北京市教委](https://jw.beijing.gov.cn/) | 抓首页 | 最新 2026-12-18，61 条教育链接 ✔ | 地方落地先看北京（09 号文档的做法） |
| [British Journal of Educational Technology](https://onlinelibrary.wiley.com/action/showFeed?type=etoc&feed=rss&jc=14678535) | 订阅 | 42 条，最近一条 3 天前，全部沾题（19 条 AI×教育）✔ | 教育技术的主刊 |
| [Computers & Education](https://rss.sciencedirect.com/publication/science/03601315)、[Learning and Instruction](https://rss.sciencedirect.com/publication/science/09594752) | 订阅 | 10 条和 49 条，都全部沾题；不带日期 ✔ | 同属 Elsevier，看 Last-Modified |
| [Nature 教育学科](https://www.nature.com/subjects/education.rss) | 订阅 | 30 条，最近一条当天，23 条沾题 ✔ | Nature 旗下各刊的教育类文章 |
| [npj Science of Learning](https://www.nature.com/npjscilearn.rss) | 订阅 | 8 条，最近一条 2 天前，4 条沾题 ✔ | 学习科学，基本不谈 AI |
| [EdTech Hub](https://edtechhub.org/feed) | 订阅 | 12 条，最近一条 3 天前，7 条沾题 ✔ | XML 不合规，要容错解析（`09` 用正则兜底） |
| [OpenAlex](https://api.openalex.org/works?search=large%20language%20model%20tutoring&sort=publication_date:desc&per-page=25) | 接口 | 25 条，20 条沾题；最近一条的日期是"负 285 天" ✔ | 返回了 2027 年的期号日期，不能拿它判新旧，要加日期下限 |
| [Hechinger Report](https://hechingerreport.org/feed/)、[Education Next](https://www.educationnext.org/feed/) | 订阅 | 各 10 条，1 到 2 天前，全部沾题 ✔ | 英文非营利教育媒体 |
| [K-12 Dive](https://www.k12dive.com/feeds/news/)、[Higher Ed Dive](https://www.highereddive.com/feeds/news/)、[Inside Higher Ed](https://www.insidehighered.com/rss.xml) | 订阅 | 各 10 条，1 天前，9、9、7 条沾题 ✔ | 订阅地址从网页的 link 标签里找到的 |
| [英国教育部](https://www.gov.uk/government/organisations/department-for-education.atom) | 订阅（Atom） | 20 条，1 天前，13 条沾题 ✔ | 国际对照用 |
| [OpenAI 新闻](https://openai.com/news/rss.xml) | 订阅 | 1,481 条，当天更新，226 条沾题 ✔ | 整个订阅一次给全，要自己筛；厂商动态 |
| [量子位](https://www.qbitai.com/feed)、[雷峰网](https://www.leiphone.com/feed) | 订阅 | 各 10 条和 20 条，当天更新；标题里沾教育词的是 0 条和 1 条 ✔ | AI 媒体，只适合当背景 |
| [Product Hunt](https://www.producthunt.com/feed) | 订阅（Atom） | 50 条，当天更新，标题里 0 条沾题 ✔ | 全是新产品，要靠模型判 |
| [One Useful Thing](https://www.oneusefulthing.org/feed) | 订阅 | 20 条，最近一条 19 天前；关键词命中 0 条 ✔ | 关键词粗筛的典型漏网：它写 AI 与教学，但标题里没有教育词 |
| [eSchool News](https://www.eschoolnews.com/feed/) | 订阅，要走代理 | 200 条，最近一条 2 天前，42 条 AI×教育、148 条仅教育 ✔ | 直连是 403。XML 不合规，`09` 按正则兜底解析。当天晚上带代理重测时才取到 |
| [wechat2rss](https://wechat2rss.xlab.app/) | 网页 | 首页能打开 ✔ | 公众号订阅服务，要登录；没有实测具体公众号 |

### 5.2 本机取不到，或者已经不更新的

| 情况 | 信息源 |
|---|---|
| 靠 RSSHub 转出来的，全部取不到 | 教育部、国务院最新政策、网信办的 RSSHub 路由；芥末堆、36 氪、中国青年报、虎嗅、极客公园、亿欧、艾瑞、IT 桔子的路由；知乎热榜、微博热搜 ✔。5 个公共实例：4 个连接失败或 503，1 个域名在售 ✔。带代理重测：主站返回 403 人机验证，其余仍然连不上 ✔ |
| 英文媒体反爬或没有订阅 | EdSurge（两个猜测的订阅地址都 404，页面上没有声明订阅）、EdWeek 403、EdTech Review 403、THE 返回人机验证页、美国教育部 403、英国 EEF 403、OECD 403、EdTech Insiders 连接失败、EdTech Digest 连接失败、Brookings 连接失败、UNESCO 404、世界银行教育博客的订阅 404 ✔。eSchool News 原先在这里，带代理重测后能取到，挪到了 §5.1 |
| 研究类接口受限 | Hugging Face 直连失败（带代理能打开论文首页，但它不是订阅）；Semantic Scholar 429（要密钥）；Springer 的 IJAIED 400（带代理是人机验证页）；SAGE 的 Review of Educational Research 连接失败；EdWorkingPapers 404 ✔ |
| 社区 | Reddit 连接失败；hnrss 的关键词查询三次都是 502 或连接失败（首页订阅能取到）✔ |
| 中文站点的具体情况 | 多知网的 https 连不上、/feed 是 404；鲸媒体的 /feed 是 404；机器之心的 /rss 是网页不是订阅；智东西 500；36 氪快讯页靠脚本加载；IT 桔子 412；中国教育信息化网 412；极客公园 403 ✔ |
| 已经不更新 | EdScoop 最近一条 53 天前；J-PAL 的订阅只有 2 条，最近一条 2,098 天前 ✔ |

### 5.3 怎么取：四种取法和四个要点

| 取法 | 用在哪些源 | 要点 |
|---|---|---|
| 订阅（RSS、Atom） | 芥末堆、The 74、期刊目录、Hechinger 等 | 有的 XML 不合规（EdTech Hub），要用容错解析；有的不带日期（Elsevier）；有的一个订阅给一千多条（OpenAI） |
| 接口（JSON、Atom） | arXiv、GitHub、HN、OpenAlex | 都有限速：GitHub 的检索接口约每分钟 30 次；OpenAlex 要加日期下限 |
| 抓列表页 | 教育部、中国政府网、多知网、中国教育新闻网、CERNET | 日期常写在网址里（`…/202612/t20261217_…`）；有的只能走 http；页面上不带日期时要靠网址 |
| 变更监控 | 网信办、北京市教委这类首页 | 不解析条目，只比前后两次的差别，变了就报；changedetection.io 就是这个做法 |

四个要点（判断）：一是每个源先当影子源跑一周再启用；二是解析器要配"最新一条的日期"，超过七天没动就报警；三是 https 不通时不要直接降级到 http 就算完，要记下这是明文连接；四是列表页改版会让解析器静默失效，所以要有"今天的条数和昨天差太多就报警"这一条。

## 6. 三样东西怎么拼起来（判断）

1. **先照 AIHOT 的流程，不要照它的站。** 你要的是日报和周报，不是网站。它"先筛一遍、再独立打两次分、再聚簇"的三步可以原样搬。
2. **信源从 §5 主表的 10 个起步，第 2 周加到 20 个。** 加的顺序：先补政策（网信办、北京市教委），再补研究（BJET、Nature 教育学科），最后补英文媒体。
3. **观察清单从 README 的九条待验证问题起步。** 比如"家长的付费意愿没有专项调查""常态化监测的标准文件尚未出台"。每条日报都标一下和哪条问题有关；对上了就单独列出来。
4. **回放集从"关键数字速查"起步。** 那张表里有日期、有出处，正好当测试用例。

## 7. 难点与现实差异

1. **"能不能取到"和"权威不权威"是两回事。** EdSurge、EdWeek 是英文教育媒体的头部，本机都取不到；能取到的 The 74、K-12 Dive 是第二梯队。实测榜反映的是"这台机器今天能拿到什么"，不是媒体的排名。
2. **RSSHub 在这里是断的。** 它是中文圈最常用的适配层，README 自称 5,000 多个实例 ✔，但公共实例一个都用不了：直连连不上，带代理主站是人机验证。自建是唯一稳妥的路，主笔没有试。
3. **公共实例之外，列表页直接抓反而更稳。** 教育部、中国政府网、网信办、多知网、中国教育新闻网、CERNET 六家都能直接抓，而且都是近三天内的内容 ✔。
4. **订阅源和网页源的质量差别很大。** 订阅一次给几十条、带日期；网页只有首页那几十条链接，日期还要从网址里抠。
5. **关键词粗筛的假阴性很明显。** 英文标题常常不写"教育"（One Useful Thing 0 比 20）；反过来"仅教育"的条目里有大量和 AI 无关的学校新闻（The 74 是 19 比 25）。所以粗筛只能省钱，不能定去留。
6. **同一天的多次实测，数字会变。** HN 那一组三次是 46、29、25 条沾题，因为它是"最新 50 条"，每小时都在换。比较两个源要用同一时刻的快照。
7. **期刊的"新"有两种含义。** 目录订阅的新是"新上线一篇"；OpenAlex 的新是"新一期出版"，日期可能是未来。两种要分开处理。
8. **几个项目的许可证不是代码常用的那几种。** TrendRadar 是 GPL-3.0；RSSHub、Folo、glance、daily.dev、FreshRSS 是 AGPL-3.0；AISafetyHot、we-mp-rss 的许可证接口没有识别出来 ✔。要改它们的代码并对外提供服务之前，先看许可证。
9. **星 / fork 比低的几个**（TrendRadar 2.6、RSSHub 4.6、AIHOT 4.4）只是间接证据，原因没有查。
10. **命令行工具不会自动用系统代理，海外的源容易被误判成"取不到"。** 这台机器的系统代理是开着的（浏览器上得了海外站），但 curl 和 Python 不走它。当天晚上带代理重测了失败的 60 个订阅和 7 个网页：能当订阅用的只多了 eSchool News 一个，RSSHub 主站和 EdTech Review、EEF、OECD 从"连不上"变成 403 人机验证，Hugging Face、Brookings、DeepMind 能打开了但试的地址不是订阅 ✔。所以测海外的源要先带代理，否则"连不上"和"对方拒绝"分不清；长期采集时，每个源该直连还是走代理要逐个记下来。

## 8. 中国特殊情况

1. **政策一手站都能直连**：教育部、中国政府网、网信办、北京市教委 ✔。但没有一家提供订阅地址，只能抓列表页或做变更监控。
2. **中文行业媒体的订阅很少。** 本机测了 9 家（芥末堆、多知网、鲸媒体、机器之心、量子位、智东西、雷峰网、36 氪、极客公园），只有芥末堆、量子位、雷峰网有能用的订阅 ✔；其中沾题的只有芥末堆。
3. **公众号是最大的缺口。** 芥末堆、多知网都有公众号，但自动取公众号文章的工具要么已归档（wewe-rss），要么许可证不明（we-mp-rss）。这一块主笔没有实测。
4. **海外站点直连时通时不通。** 直连时 Hugging Face、Substack 上的 EdTech Insiders、Brookings 连不上；arXiv、Elsevier、Wiley、Nature、Substack 上的 One Useful Thing 能连 ✔。带代理重测后 Hugging Face、Brookings 能打开了，EdTech Insiders 仍然连不上 ✔。原因是命令行工具不走系统代理（§7 第 10 条）。和 22 号文档记的"Hugging Face 连不上、ModelScope 能连"是同一种情况，那次也可以先试代理。
5. **中文站点的编码和跳转要留心。** playbook 里已经记过 GBK 和 HTML 实体的坑；这次又遇到"只能走 http"（多知网）和"412 预检失败"（IT 桔子、中国教育信息化网）✔。
6. **GitHub 上中文命名的教育项目很少。** 近 7 天名称或描述里写"AI教育"的 85 个、"AI 教育"的 88 个，而写 AI tutor 的有 715 个 ✔。搜的时候要中英文都搜，这和 20 号文档的结论一致。

## 9. 未能核实的部分

1. **agent-pulse 的代码没有打开。** skill 文件写的目录在这台机器上不存在，GitHub 上的私有仓库当前账号也取不到 ?。§3.2 "已有"一栏全部来自 skill 的说明。
2. **没有连续多日观察。** 信源只测了 2026-12-20 一天；稳定性、改版频率、限速阈值都不知道。带代理的重测只做了当时失败的那 67 个，直连成功的没有带代理重测，所以每个源该直连还是走代理没有逐个定 ?。
3. **公众号、知乎、微博、小红书、X 没有当作"信源"实测。** 它们都依赖自建 RSSHub 或登录态。X 后来有一小部分实测：在登录了 X 的浏览器里能找出指定账号的视频推文，不登录就能下载，见 [use-cases/01](../../use-cases/01-x-account-videos.md)（2026-12-20）；怎样把 X 当持续跟踪的信源，仍然没有做。
4. **自建 RSSHub 没有试。** §3 的"自建"是建议，不是验证过的方案。
5. **标 ○ 的小项目只读了仓库描述**，没有读它们的信源表和提示词原文。
6. **模型预算是估算。** 每条 800 个 token 是拍的，没有实测。
7. **六个项目低星 / fork 比的原因没有查。**
8. **漏网的可能。** GitHub 搜索只用了英文词和"热榜、热点监控、公众号 rss、新闻聚合、AI日报、资讯订阅"六个中文词；信息源清单是主笔按经验列的 151 个网址，教育行业里更细的分领域（比如特殊教育、职业教育、留学）没有专门去找。
9. **Elsevier 的订阅不带日期**，主笔只给其中两个看了 Last-Modified（都是 2026-12-19），第三个没看；三个都没有核对最新一篇的上线日期。
10. **Edu AI Builders 的定时任务现在是否还在跑，从仓库里看不出来 ?。** 已提交的运行记录停在 2026-11-07；它的任务只更新本机文件，不提交、不部署，所以 11 月 7 日之后本机有没有采到新东西，外部看不到。主笔读的是本机克隆里已提交的版本（那份克隆的工作区和已提交版本对不上，直接打开文件夹读到的是 9 月的旧文件）；线上目录的摘要另外取了一次，和已提交的版本一致。

## 10. 附：用过的搜索词与实测清单

**GitHub 搜索（26 组关键词、3 个 topic）**

- **关键词**：rss reader；rss ai；news aggregator；rss generator；feed reader；ai news；hacker news digest；arxiv daily；paper recommendation；website change detection；deep research agent；热榜；热点监控；公众号 rss；新闻聚合；AI日报；资讯订阅；wechat rss；topic feed；news radar；daily digest；news monitor keyword alert；rss summary；education news；edtech；awesome rss feeds。其中 "news monitor keyword alert" 为空。
- **topic**：rss；rss-reader；news-aggregator。
- **GitHub 计数接口（14 组）**：`topic:ai-education`、`topic:ai-tutor`、`topic:edtech`、`topic:intelligent-tutoring-system`、`topic:education`、`"AI tutor" in:name,description`、`"AI education" in:name,description`、`AI教育 in:name,description`、`AI 教育 in:name,description`、`智能体 教育 in:name,description`，各加 `pushed:>2026-12-13`；另有四个 topic 不限时间的总量。

**信息源实测**：151 个不重复网址，清单和结果都在 [data/topic-feeds/](./data/topic-feeds/)，重跑的方法写在 [playbook](./playbook/README.md) 的 `09` 和 `10`。当天的四个教训：**RSSHub 的公共实例不能当依赖**；**日期常在网址里而不在页面上**；**正则里的 `\bai\b` 在中文旁边不起作用**（汉字也算单词字符，"教育AI"匹配不上），要写成"前后都不是英文字母"；**命令行工具不走系统代理**，海外的源要先带代理测，再下"取不到"的结论。
