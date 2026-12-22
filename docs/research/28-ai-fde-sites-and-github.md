# 28 · AI FDE（前线部署工程师）：网站 Top 20 与 GitHub 开源内容 Top 10

> 调研日：2026-12-21。网站逐个发请求打开、读页面正文、核对署名和发布日期；仓库星数、fork 数、建仓日期、许可证由主笔用 GitHub 仓库 API 逐一复核（48 个）；没有派子代理。
> 证据标注：`✔` 主笔亲自读到（页面正文、页面标题、README、仓库 API、Hacker News 接口）；`○` 抓取工具转述的内容、搜索摘要或别人文章里的转述，主笔没有读到出处；`?` 未核实或没找到，**不得当作事实引用**。标"判断"的段落是主笔的意见。
> 相关：[11 · 从 Prompt 到 Skill 到 Agent：教程盘点](./11-prompt-skill-agent-tutorials.md) · [15 · 调研是怎么做出来的](./15-how-the-agent-research-works.md)（本轮搜索工具又限流了，退路见 §12）· 原始数据在 [data/ai-fde/](./data/ai-fde/README.md)

## 1. 结论先行

1. **个人网站里最值得先读的是三篇"从 Palantir 内部讲 FDE"的长文，加一篇行业通讯的深度文。** Nabeel Qureshi《Reflections on Palantir》（2024-10-15，八年 FDE 的回顾）、Ted Mabrey《Sorry, that isn't an FDE》（2024-09-20）、署名 Barry 的《Understanding Forward Deployed Engineering》（2024-11 原发，2026-03 更新，在 Palantir 做了近五年），以及 The Pragmatic Engineer 的深度文（2025-08-12 发表，2026-11 转免费并加了五条更新）✔。前三篇是"这个岗位为什么成立"，第四篇多了"现在变成什么样了"。
2. **"教程"类最成体系的是五处，都能免费读。** Anthropic 官方的 Claude Forward Deployed Engineer 学习路径（约 9.5 小时）✔、fdelab.dev（个人做的交互式学习站，29 个里程碑加一个模拟游戏）✔、范冰的开源全书（5,912 星，中文）✔、GitHub 上的 amitshekhariitbhu 路线图（Step 0–10，每步一篇博客，1,717 星）✔、roadmap.sh 的 FDE 路线图 ✔（节点内容没读到）。
3. **"事实"分两种读法。** 一手口径看三处：OpenAI 自己写的《What FDE means at OpenAI》✔、Anthropic 的 Claude Frontier Academy 公告（2026-10-02，1 亿美元、目标培养 1 万名 FDE）✔、Ramp 讲自家团队怎么建 ○。媒体事实从维基百科词条进，它引了 13 个来源（NYT、WSJ 两篇、Reuters、CNBC 两篇、The Information 等）✔；主笔读到标题或摘要的只有其中 5 个 ○，其余被付费墙拦住。
4. **"能力"类最直接的三处。** Daniel Vaughan《The Forward Deployed Engineer's Handbook》第 3 章就是能力模型（五个能力族加通用技能图），第 4 章讲"诚实的职业"（会不会一直做技术、出差与倦怠）✔（只读了目录）；Bloomberry 分析了 1,000 条招聘启事里的技能要求 ✔；Szymon Paluch 逐条引用 OpenAI、Anthropic、Cohere、Google 招聘原文里的要求 ✔。
5. **"FDE"不是一个岗位。** Bloomberry 说同一个头衔下是三种工作 ✔，FDE Everything 说是七种 ✔，The Agentic Founder 说是三种同名角色 ✔。The Pragmatic Engineer 2026-11 的更新写得更直白："In practice, most FDEs do not seem to contribute back to platforms"，很多公司里这个岗位更像 "AI-pilled solutions architect + product engineer" ✔。读任何一篇之前先问：它讲的是哪一种 FDE。
6. **GitHub 上 FDE 专题仓库的星数不高，但都很新，中文作者占比高。** 星数最高的是范冰的开源全书（5,912 星，2026-07-30 建仓）；两个路线图各约 1,700 星 ✔。Top 10 里有 2 个中文仓库，第 11–20 名里还有 4 个 ✔。星数第二高的 AgnesAI-Labs/agnes-harness（4,837 星）是工具，不是教程，另列在 §4.3 ✔。
7. **中文里，范冰的 fde4.ai 是唯一"作者本人官网 + 开源全书 + 纸质版"的个人站。** 纸质版 2026 年 10 月由人民邮电出版社出版，240 页 ✔。其余中文来源多是社区、公司或匿名文章：FDE 中国社区、OpenFDE、飞地（运营方是一家教育公司）、中国 FDE 名录 ✔。中文译名至少有四种（§9）✔。
8. **要小心的三类。** 一是 forward-deployment-engineer.com 这种博客列表上每篇都是同一天、同样"6 min read"、没有作者的站，疑似批量生成（判断）；二是培训机构的课程销售页（fde.academy 的"8 个月"、Scaler 的"12 个月"、DevOpsSchool 的"42 天"），主笔没有买课，不知道质量；三是单一来源的数字，比如猎头公司 C&T 研报里"需求将增长 2,100%""全美只有约 2,000 名合格工程师"，只见 TechCrunch 转述 ○。
9. **"腾讯云推出了 FDE 认证"没有查到官方依据 `?`。** 只在 CSDN 的自媒体文章里见到，各家文章连 FDE 的全称都写得不一样；腾讯云开发者社区确实有一个专栏《FDE工程师-从AI技术实现到业务落地》✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| FDE 指什么 | Forward Deployed Engineer。维基百科条目名是 Forward deployed engineer，也写 FDSE（forward-deployed software engineer）✔。搜的时候要排掉三种撞名：全盘加密（Full Disk Encryption）、Functional Data Engineering、一个叫 FDE.AI 的文档库 ✔ |
| 中文译名 | 本文档用"前线部署工程师"（范冰、邴越两本书的书名用法）。其他写法见 §9 |
| 什么算"个人网站" | 署名一个真人，域名或专栏属于本人：个人域名、个人 Substack、个人 GitHub Pages。公司博客上署名个人的长文也算，但在"谁写的"一栏标明"公司博客"。公司、社区、机构运营的站不进"个人网站"的比较，放进 §3.2 和 §9 |
| 教程 / 事实 / 能力 | 教 = 有步骤、可以照着学；事 = 岗位定义、起源、招聘、薪资、公司动向这类可以核对的事实；能 = 能力模型、技能清单、面试考察什么。每栏 ● 是主要内容，○ 是涉及，— 是没有 |
| 网站怎么排 | 四件事的判断：是不是第一手（作者自己做过 FDE、或自己建过 FDE 团队）× 覆盖三类里的几类 × 更新到什么时候 × 能不能核对（有出处、有数据）。没有公开的流量数据，排序是主笔的判断 |
| Top 20 与第 21–30 | Top 20 按"个人网站最好"的优先级排。你说的"可以放宽到 30 个左右"，主笔的做法是 Top 20 之外再给 10 个，单列在 §3.2；两份合起来是 30 个网站 |
| GitHub 怎么选 | 只收"内容"：书、手册、路线图、清单、课程笔记、面试材料。工具另列（§4.3）。按仓库星数排，同一仓库只占一行 |
| 星 / fork 比怎么读 | 课程和路线图仓库的 fork 多是学员自己 Fork 一份跟着做，比值低（1–4）不说明星数有问题。这一轮没有用比例线 |
| 方法 | WebSearch 10 次（前 6 次被限流，后 4 次逐条核对）；Hacker News 的 Algolia 接口 8 组查询（带得分和评论数，可以当热度信号）；GitHub 仓库搜索 16 组；Bing RSS 52 组（15 组返回了对题的结果）；Brave 35 组（只有前 7 组成功，之后被限流）；再顺着维基百科的参考文献和各仓库 README 补候选。候选网址 164 个（去重前）逐个请求，96 个页面读了轮廓（字数、标题层级、主题词次数、署名、日期），重点的 30 多个读了正文；48 个仓库用 API 复核，读了 23 个仓库的 README |
| 没做的 | 没有订阅任何通讯、没有买任何课、没有安装或运行任何仓库；付费墙后面的正文没有读；课程质量没有实测；YouTube 频道和播客没有系统搜 |

## 3. 网站 Top 20

### 3.1 Top 20（个人网站优先）

| # | 网站 | 谁写的 | 教程 | 事实 | 能力 | 要点 | 核实 |
|---|---|---|---|---|---|---|---|
| 1 | [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)（Gergely Orosz）· [The Pulse：heats up again](https://blog.pragmaticengineer.com/the-pulse-forward-deployed-engineering-heats-up-again/) | 个人通讯（Gergely Orosz 的软件工程通讯） | ○ | ● | ● | 深度文约 6,200 词，七节加 Takeaways：是什么、起源、OpenAI 的做法、Ramp 的做法、为什么现在火、和解决方案工程师的区别、职业发展。2026-11 转免费（作者给的理由是"过去 12 个月岗位 listing 涨了 4 倍"），并加了五条更新："多数 FDE 似乎并不反哺平台"；不少公司里更像 "AI-pilled solutions architect + product engineer"。Hacker News 106 分、98 条评论，本主题最高。The Pulse（2026-05-24，约 1,700 词）讲三件事：Google Cloud 放量招并把面试从 4–6 轮缩到 2 轮（作者写的是"听说"）；OpenAI 5 月 11 日成立 The OpenAI Deployment Company，收购有 150 名 FDE 的 Tomoro；Anthropic 5 月 4 日宣布另建一家 FDE 咨询公司 | ✔ 两篇正文；✔ 得分来自 Hacker News 接口；The Pulse 里 Google 面试轮数一条是作者的传闻 ○ |
| 2 | [FDE4.AI](https://fde4.ai/)（范冰）· [GitHub 开源全文](https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer) | 个人，作者本人的官网 | ● | ● | ● | 《前线部署工程师：人工智能时代的客户价值交付秘籍》。开源手册全文免费，另有自序、后记《FDE 的职业道德》和三份附录：常用指标清单、FDE 人物与团队名单、案例索引与资料出处。纸质版 2026 年 10 月由人民邮电出版社（异步图书）出版，240 页，微信读书会员可读。官网另有付费课（¥299，6 节正课加答疑，约 2 小时，页面写"与书的重合度不到 20%"）、生态地图、行业名录、案例库。仓库 5,912 星 | ✔ 官网首页、README 开头与版权声明；书稿正文没有读 ○ |
| 3 | [Nabeel Qureshi《Reflections on Palantir》](https://nabeelqu.substack.com/p/reflections-on-palantir) · [Lenny's Podcast 访谈](https://www.lennysnewsletter.com/p/inside-palantir-nabeel-qureshi) | 个人 Substack | — | ● | ○ | 2024-10-15 发表，约 6,300 词，七节：为什么加入、Forward deployed、Secrets、文化、Bat-signals、道德、下一步。2015 年以 FDE 身份加入，干了近八年。播客 2025-05-11 上线，标题是 "How Palantir built the ultimate founder factory"，讲前瞻部署团队、AI 战略和不按常规的招人 | ✔ 长文正文与标题层级；✔ 播客页标题与简介 |
| 4 | [Javi Santana《Forward Deployed Engineers from the trenches》](https://javisantana.com/fde/en/) | 个人网站 | ● | ● | ● | 约 5,200 词，是一份"在 B2B 公司里建、招、训、管 FDE 团队"的实操指南：序、FDE 团队到底做什么、团队该长什么样、招聘与上手、和客户在一起的非技术工作、收尾。作者自述是 Tinybird 创始人（"around 70 million in funding"），公司和产品都是从 FDE 团队起步的 | ✔ 页面正文 |
| 5 | [Szymon Paluch](https://szymonpaluch.com/blog/posts/forward-deployed-ai-engineer) · [dev.to：How to Become an FDE, 5 Steps](https://dev.to/szymonpaluch/how-to-become-a-forward-deployed-engineer-5-steps-4fo4) | 个人网站 | ● | ● | ● | 方法是以雇主自己的话为准。原文："We read these employers' job postings and announcements on 2 October 2026. Every quote below is their own wording, and every number names its source." 讲四个环节（发现定目标、在客户系统里构建、评测决定能不能上线、采用是成绩单）、各家的头衔有什么区别、"Frontier Deployed Engineer"其实是 Anthropic 的培训路径、印度市场的情况、常见问题。2026-10-03 发表，12-16 更新。dev.to 那篇（2026-11-23）数了 8 个在招岗位的要求，给出 5 步 | ✔ 两篇正文 |
| 6 | [Ted Mabrey《Sorry, that isn't an FDE》](https://tedmabrey.substack.com/p/sorry-that-isnt-an-fde) | 个人 Substack | — | ● | ○ | 2024-09-20 发表，约 2,000 词。作者是前 Palantir 员工（"We were criticized for a very long time for this approach"）。论点：别的公司"复制了形式，没复制功能"；FDE 要成立，得和产品战略、商业战略绑在一起，包括选对客户、而不是要所有客户。写到 Karp 从法餐厅得到的启发：服务员是厨房的一部分 | ✔ 正文 |
| 7 | [FDE Hub](https://fdehub.substack.com/p/what-fdes-actually-do-all-week)（Milos Mandic） | 个人 Substack | ○ | ● | ● | 2025-12-09 发表，约 1,600 词，写一线的一周：同时跟十个客户，周一和交付负责人一起排优先级，用 Linear 跟踪，手上两个在做的项目（其中一个是保险公司的单据处理管线），"80% 做完"之后才是难的部分，"The 50/50 Split"，最后一节叫 "The Honest Version" | ✔ 正文 |
| 8 | [Bloomberry](https://bloomberry.com/blog/i-analyzed-1000-forward-deployed-engineer-jobs-what-i-learned/)（Henley Chiu） | 公司博客，署名个人 | — | ● | ● | 2025-11-18 发表，2026-01-25 更新，约 3,300 词。分析了 1,000 条招聘启事，结论之一是同一个头衔描述的是三种工作。下面按问题分节：前十大职责、需求涨了多少、平均薪资、平均经验年限、编程技能、AI/ML 技能、行业。正文引了 Reducto、Intercom、ConductorOne 的招聘原文 | ✔ 正文；文中的薪资等数字主笔没有回查原始数据 ○ |
| 9 | [OpenAI《What FDE means at OpenAI》](https://openai.com/index/forward-deployed-engineering-means/) | 官方，署名 Colin Jarvis，Head of Forward Deployed Engineering at OpenAI | — | ● | ○ | 页面标注的发布日期是 2026-10-22。四节：Start with the outcome、Make success repeatable、Close the intelligence gaps as they appear、Go find the harder problem。作者说这支团队是 2025 年初建的，要补的是 "the deployment gap"。有一句可以当定义读："If we make ourselves obsolete every couple of months, our FDE team is doing its job." 举的例子是 John Deere | ✔ 正文 |
| 10 | [Anthropic：Claude Forward Deployed Engineer 学习路径](https://anthropic-partners.skilljar.com/path/claude-fde) · [Claude Frontier Academy 公告](https://www.anthropic.com/news/claude-frontier-academy) | 官方 | ● | ● | ○ | 学习路径页面写着 Register 和 FREE，"About 9.5 hours in all"；前提是"你会写软件，并且直接和客户团队打过交道"；和 Claude Developer 路径共用 9 门课，学完那条只剩 2 门、约 100 分钟；目标是 "Take a customer from a first use case to a working pilot, on site."。公告（2026-10-02）：1 亿美元，目标培养 1 万名 "Frontier Deployed Engineers"，首批学员来自 Accenture、Bain、Capgemini 等机构 | ✔ 两页正文；课程内容本身没有学 |
| 11 | [Latent Space《The Rise of the Forward Deployed Engineer — and How To Do the Job Right》](https://www.latent.space/p/forward-deployed-engineer-best-practices) | 从业者通讯，客座作者 Vinoo Ganesh（Kepler 的 CEO；此前在 Palantir 带 Spark，建了 Project Frontline） | ○ | ● | ● | 2026-09-12，17 分钟读，约 3,800 词。开头就说各家对 FDE 该做什么"几乎达不成一致"。节：FDE misunderstandings、Project Frontline 的历史、今天的 FDE、产出必须是产品、"The fork"、我们在 Kepler 怎么做、护城河在哪 | ✔ 正文 |
| 12 | [FDEOps](https://fdeops.substack.com/)（Subash）· [GitHub 同名仓库](https://github.com/suboss87/FDEOps) | 个人通讯，配一个开源仓库 | ● | ○ | ● | 通讯存档是 2026-09 到 12 月，最近四篇：《The Forward Deployed Engineering Playbook》（12-03）、《How FDEs Should Use Evals》（12-08）、《How to Scope and Price an FDE Engagement》（12-09）、《Who to meet, what to test by day 10…》（12-17）。仓库（787 星）是给 AI 编程 agent 用的技能包，README 说 "They come from my own field work"，列了客户工作出错的五种方式（做的是被要求的不是被需要的、把请求当成了约定、把演示报成交付、双方用的词不一样、项目没有记录） | ✔ 存档页的标题与摘要、README；单篇正文没有读 ○ |
| 13 | [FDE Lab](https://fdelab.dev/)（Illia S. Hrybko） | 个人 | ● | ○ | ● | 交互式学习站。口号是 "Learn one idea, apply it to your project, and show the evidence"；29 个里程碑；有一个模拟游戏 "Deployment Run: the FDE learning game"；另有 The Northstar case、Practice lab、Manager desk。页脚提醒："Figures reflect sources dated through September 2026. This field is moving monthly" | ✔ 首页正文；没有注册、没有做题 |
| 14 | [Leanpub《The Forward Deployed Engineer's Handbook》](https://leanpub.com/fde-handbook)（Daniel Vaughan） | 个人写的书，页面可看目录 | ● | ● | ● | 目录分三大块：The Role（第 1–4 章）、The Method（第 5 章起）。第 3 章 "The Capability Model and the Common Skills Map" 讲 T 型现场工程师、五个能力族、通用技能图、判断力、成熟度。第 4 章 "The Honest Career and Evidencing Your Capability" 讲：会不会一直做技术、真实的一周、出差与倦怠、职业路径、怎么读招聘广告、面试。作者在英国，近三十年横跨企业、创业公司和学术界 | ✔ 目录与作者简介；正文没有读 |
| 15 | [barry.ooo《Understanding Forward Deployed Engineering》](https://www.barry.ooo/posts/fde-culture) | 个人网站（署名 Barry，在 Hex 工作） | — | ● | ○ | 2024-11 原发，2026-03 更新，约 1,650 词。作者在 Palantir 近五年做 "Forward Deployed"（对外叫 Deployment Strategist，内部叫 Echo）。讲 Foundry 的核心是怎么从苏黎世、休斯顿、圣保罗这些现场长出来的、"R&D vs. COGS"、这套文化为什么大多数创业公司学不了；结尾说 Hex 自己不设 FDE | ✔ 正文 |
| 16 | [FDE Everything](https://www.fdeverything.com/p/how-you-can-determine-what-the-fde)（Sanjay Saraf） | 个人 Substack，每周写 | — | ● | ● | 2026-07-01。副标题："Forward-deployed engineering isn't one role. It's seven. Here's how to tell them apart." 用三个问题判断一家公司说的 FDE 是哪一种：在销售周期的哪个位置干活、技术有多复杂、平台是什么；另有一节"我在建团队，该选哪种" | ✔ 正文 |
| 17 | [roadmap.sh – Forward Deployed Engineer](https://roadmap.sh/forward-deployed-engineer) | 社区维护的开源路线图，源码在 [nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap)（374,206 星） | ● | — | ● | 页面标题是 "Step-by-step guide to becoming a Forward Deployed Engineer in 2026"。节点内容靠脚本加载 | ✔ 页面标题与仓库数字；○ 节点内容没有读到 |
| 18 | [Ramp Builders《Forward Deployed Engineering》](https://builders.ramp.com/post/forward-deployed-engineering) | 公司工程博客，署名 Leo Mehr | ○ | ● | ● | 2025-08-05 前后。节：What is FDE?、Why has it grown so much?、FDE at Ramp、团队按客户生命周期来配、FDE Principles、How we hire FDEs。团队一年半从 2 人到 16 人。四条原则：Always be scoping、Generalize our work、Do more、We win when our customers win | ○ 正文由抓取工具转述（页面靠脚本渲染）；✔ 署名与日期来自页面元信息 |
| 19 | [VanGong1999《FDE 知识库：把 AI 真正交付到业务现场》](https://vangong1999.github.io/FDE/) · [仓库](https://github.com/VanGong1999/FDE) | 个人（GitHub Pages 加仓库），中文 | ● | ○ | ● | 流程一句话："理解业务 → 建模与拆解 → 交付 AI 系统 → 验证结果 → 让客户持续使用"。有"四周转岗路径"和面试题库。内容地图：核心必读、技术与工程、能力补强、行业案例、外文精读、工具箱与清单、概念课程（README 自称"200+ 篇原创中文 AI 工程与客户面课程"）。仓库 547 星 | ✔ README；○ 站点首页靠脚本渲染，主笔只读到标题 |
| 20 | [Wikipedia：Forward deployed engineer](https://en.wikipedia.org/wiki/Forward_Deployed_Engineer) | 百科词条 | — | ● | — | 定义、和解决方案架构师等岗位的重叠、词源（美军术语）、"Palantir by 2009"、2026 年 Anthropic、OpenAI、AWS、微软、Google Cloud 新设相关部门、有些工程师认为出差多而不愿做。参考文献 13 个，见 §6 | ✔ 词条全文与参考文献；○ 引用的报道主笔只读到 5 篇的标题或摘要 |

### 3.2 第 21–30（放宽后的补充：机构口径、媒体、中文社区、招聘板）

| # | 网站 | 谁写的 | 教程 | 事实 | 能力 | 要点 | 核实 |
|---|---|---|---|---|---|---|---|
| 21 | [a16z《Trading Margin for Moat》](https://a16z.com/services-led-growth/)（Joe Schmidt） | 风险投资机构 | — | ● | ○ | 2025-06-04，约 3,400 词。讲为什么 PLG 之外的"实施型"打法在 AI 时代回来了：ServiceNow 上市时毛利率 63.2%，Workday 是 54.1%。有两节给建团队的人看：Best practices for teams building their FDE function、Addressing the counterarguments。a16z 另在 2026-05-28 发了 [FDE Fellowship](https://www.a16z.news/p/introducing-the-a16z-fde-fellowship)（8 周，页面写报名已截止） | ✔ 两篇正文 |
| 22 | [SVPG《Forward Deployed Engineers》](https://www.svpg.com/forward-deployed-engineers/)（Marty Cagan） | 产品咨询机构 | — | ● | ○ | 2025-09-17，"product creator" 系列之一。页面描述是：FDE 怎么通过驻场加快产品发现 | ✔ 标题、日期与开头一句；○ 正文没有完整读到 |
| 23 | [Evil Martians](https://evilmartians.com/chronicles/forward-deployed-engineers-hire-contract-or-firm)（Irina Nazarova） | 公司博客，作者是 CEO | ○ | ● | — | 2026-11-30，约 1,300 词。开头给了一个数：美国 FDE 岗位 2026 年前九个月超过 7,300 条。三种获取方式（自招、合同工、交给公司）各自怎么出错；结论是 "Rent the first deployments, hire for the pattern" | ✔ 正文 |
| 24 | [The Agentic Founder《The Forward Deployed Engineer》](https://theagenticfounder.com/fde-guide)（Peter Idah） | 个人 | — | ● | ● | 2026-07，约 3,000 词。两步：Deploy and deliver、Bring it back；"the pain is the moat"。三种同名的角色、没人提前说的职业风险、怎么招。文中引了"2026 上半年 70 亿美元"和 BCG 2026-02 对 800 家上市公司的研究 | ✔ 正文；这两个数字主笔没有回查出处 ○ |
| 25 | [GTM Engineering《Rise of the Forward Deployed Engineer》](https://newsletter.gtmengineering.ai/p/forward-deployed-engineering-101)（Alex Lindahl） | 个人通讯（Clay 最早的 GTM 工程师之一） | — | ● | ○ | 2026-05-31。Palantir 的起源故事、"四波"、一张 2026 年美国 FDE 岗位增长图、Clay 自己怎么建这支团队 | ✔ 正文 |
| 26 | [dev.to《The Forward-Deployed Engineer Playbook》](https://dev.to/truongpx396/the-forward-deployed-engineer-playbook-23d9)（Truong Phung） | 个人，社区平台 | ● | ● | ● | 2026-06-21，约 3,500 词，九部分：是什么、为什么火、五阶段部署法、时间怎么花、技能栈、30/60/90 入行、面试、给创始人，最后一部分叫 The Honest Caveats。把 FDE 和顾问、解决方案架构师、销售工程师逐项对比 | ✔ 正文；文中"只有约 8% 的岗位提到 OTE"等数字没有回查 ○ |
| 27 | [博客园 · 小白跃升坊《年薪128万美元：FDE 究竟是 AI 落地的船票，还是一张更贵的外包工牌？》](https://www.cnblogs.com/xiaobaiysf/p/23037239) | 个人博客，中文 | ○ | ● | ● | 2026-09-19，约 6,200 字，九节：一个军事术语的商业漂流、一句话区分三种"交付"、一次真实的交付长什么样、能力"三叉戟"、薪酬地图、三盆冷水（"这个岗位可能活不过五年"）、三条标准看清一份 offer 值不值得干、谁适合谁别来、结语 | ✔ 标题层级与开头；引的"Indeed 上相关岗位一年里从 643 个涨到 5,330 个""1,500 名 FDE 的调查里每周只有 31% 的时间在写代码"没有回查出处 ○ |
| 28 | [飞地 fdesky.com](https://fdesky.com/library.html) | 公司（北京常温教育科技有限公司），中文 | ● | ○ | — | "FDE 前沿部署工程师信息站"。资料库 17 篇速通：命令行、Git、Web/API/JSON、数据库、部署、LLM 白话原理、Prompt 基础十条、上下文工程、Agent、怎么测效果、AI 需求能不能做、上线后看得见、AI 应用的账怎么算、把工作流做成 Skill。页面自己写明"这些是基础概念铺垫，不是 FDE 专属内容" | ✔ 资料库页正文 |
| 29 | [FDE 中国社区 fdechina.ai](https://fdechina.ai/) · [OpenFDE](https://open-fde.com/) | 社区与公司，中文 | ○ | ● | — | FDE 中国社区是邴越著《FDE前线部署工程师：企业AI转型与智能体工程化交付》（清华大学出版社）的配套社区，有开源项目 [fdeopen/awesome-fde](https://github.com/fdeopen/awesome-fde)（22 星），办"FDE转型实战训练营"，首页写截至 2026-11-27 全平台粉丝 10 万多、社群成员 1 万多、图书销量 5,000 多册。OpenFDE 是另一个社区，仓库 [FDEInfra/FDEBook](https://github.com/FDEInfra/FDEBook)（62 星） | ✔ 两个首页正文与两份 README |
| 30 | 招聘板：[topfdejobs.com](https://topfdejobs.com/) · [forwarddeployed.fun](https://www.forwarddeployed.fun/) · [中国 FDE 名录 fde.dropleap.cn](https://fde.dropleap.cn/) | 小团队或个人 | — | ● | ○ | topfdejobs 首页写 1,307 个岗位、本周新增 85 个，分四类：AI 实验室 112、AI 创业公司 454、企业 409、国防与政府 305。forwarddeployed.fun 写 "Refreshed hourly from public job boards"。中国 FDE 名录收人物、案例、公司、政策，自称"条条附证据链接，每日更新"，自称"中国最权威" | ✔ 两个招聘板首页；✔ 名录首页 |

## 4. GitHub 开源内容

### 4.1 Top 10（内容类，按星数）

| # | 仓库 | Stars | forks | 建仓 | 最后推送 | 许可证 | 做什么 |
|---|---|---|---|---|---|---|---|
| 1 | [xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer](https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer) | 5,912 | 710 | 2026-07-30 | 2026-11-02 | 无许可文件 | 同 §3 的第 2 名。范冰的开源全书，中文。README 的版权声明：著作权归作者，授权"免费阅读与非商业性分享"，商用须书面许可 |
| 2 | [pierpaolo28/Awesome-FDE-Roadmap](https://github.com/pierpaolo28/Awesome-FDE-Roadmap) | 1,747 | 300 | 2026-01-14 | 2026-09-13 | MIT | 三阶段课程：Data Engineering、Cloud Architecture（以 GCP 为例）、The Consulting Mindset；另有 Applied AI 与技术手册、行业情报、用 Google ADK 做多 agent 编排。偏 Google 生态 |
| 3 | [amitshekhariitbhu/forward-deployed-engineer-roadmap](https://github.com/amitshekhariitbhu/forward-deployed-engineer-roadmap) | 1,717 | 258 | 2026-10-30 | 2026-12-21 | Apache-2.0 | Step 0 到 Step 10，每个主题配一篇博客：AI/ML 基础、LLM 怎么工作、给客户选模型、提示与上下文工程、在客户数据上做 RAG、agent 与工具集成、agentic engineering、评测与可观测、安全与信任、线上的延迟与成本。另有一节 "The FDE Engagement Lifecycle" |
| 4 | [guocong-bincai/ai-interview-guide](https://github.com/guocong-bincai/ai-interview-guide) | 1,126 | 109 | 2026-03-02 | 2026-12-17 | MIT | 中文为主，有 7 种语言版本。仓库描述写的是"AI 应用开发、Agent开发、RAG开发、FDE开发岗位面试宝典"。内容是大模型通识：Prompt 与思维链、知识编辑、数学推理、水印、越狱与防御、GUI Agent 等。**FDE 只是它覆盖的方向之一**，不是 FDE 专题 |
| 5 | [calmrocks/ai-engineer-notebooks](https://github.com/calmrocks/ai-engineer-notebooks) | 796 | 88 | 2026-08-11 | 2026-12-18 | MIT | 12 个 Colab notebook（00 到 11），不用框架、直接写 agent loop、RAG 和评测。顺序：Setup、Model APIs、Evals I、RAG、Evals II、Agents、Adapting the model、Security、Operations、Serving、ML system design，最后一个是 "Customer craft (the FDE differentiator)" |
| 6 | [suboss87/FDEOps](https://github.com/suboss87/FDEOps) | 787 | 89 | 2026-06-25 | 2026-12-21 | MIT | 同 §3 的第 12 名。给 AI 编程 agent 用的 FDE 技能包，来自作者自己的现场工作；安装 `npx skills add suboss87/fdeops --skill fde` |
| 7 | [VanGong1999/FDE](https://github.com/VanGong1999/FDE) | 547 | 86 | 2026-09-22 | 2026-12-16 | 接口显示未识别；README 写原创内容采用 MIT | 同 §3 的第 19 名。中文知识库：四周转岗路径、面试题库、行业案例、外文精读、工具箱与清单 |
| 8 | [YagyanshB/google-fde-interview-guide](https://github.com/YagyanshB/google-fde-interview-guide) | 440 | 87 | 2026-05-02 | 2026-06-09 | MIT | 作者准备 Google Forward Deployed Engineering 面试的笔记：时间线与初筛、数据结构与算法、Vibe Coding、Googleyness 面试、Agentic 与 ML 设计 |
| 9 | [global-fde/awesome-fde-resources](https://github.com/global-fde/awesome-fde-resources) | 378 | 63 | 2026-08-02 | 2026-08-04 | CC-BY-4.0 | 中英双语清单：Getting started 19 条、Best practices 15 条、Cases and reference implementations 8 条、Tools 17 条，另有 FDE 成员网络和 4 条中文资源 |
| 10 | [priyankavergadia/fde-cookbook](https://github.com/priyankavergadia/fde-cookbook) | 346 | 99 | 2026-12-11 | 2026-12-20 | 无许可文件 | 30 个 AI 系统设计"菜谱"，每个配一个能跑的应用，另有软技能和面试准备。作者 Priyanka Vergadia 自述"为 GitHub Copilot 建了 outcomes-based FDE 职能"，此前在 Google、微软带客户团队近 15 年。调研日时建仓才 10 天 |

第 8 名有一个并列：[Liyuk/Interview-Book](https://github.com/Liyuk/Interview-Book) 也是 440 星（76 个 fork，MIT，2018 年建的老仓库），面向全栈、AI 系统工程和 FDE 三类人，有六大能力域、9 个可运行机试、10 个端到端系统设计和[在线站](https://liyuk.github.io/Interview-Book/) ✔。因为 FDE 只是三类人之一，排在 YagyanshB 之后。

### 4.2 第 11 名以后（内容类）

| # | 仓库 | Stars | forks | 语言 | 做什么 |
|---|---|---|---|---|---|
| 11 | [adityatandon15/Forward-Deployed-Engineer-Full-Course](https://github.com/adityatandon15/Forward-Deployed-Engineer-Full-Course) | 246 | 144 | 英文 | YouTube 频道 Coder Army 的 FDE 系列课的全部笔记和代码，README 只有这两行 |
| 12 | [RichardXu001/the-fde-handbook](https://github.com/RichardXu001/the-fde-handbook) | 148 | 23 | 中文、英文 | 许良著《FDE：企业 AI 落地实战手册》，免费公开，有 PDF。四部：角色与边界、从发现到生产、工程底座、采用与移交。自定义许可：允许学习和非商业分享，禁止商用，必须署名 |
| 13 | [libaice/Awesome-FDE](https://github.com/libaice/Awesome-FDE) | 133 | 22 | 英文、中文 | 清单：2026 年在招 FDE 的公司（AI 实验室、AI 应用公司、传统企业、中国与亚洲）、核心技能、面试材料 |
| 14 | [hamzafarooq/multi-agent-course](https://github.com/hamzafarooq/multi-agent-course) | 101 | 90 | 英文 | 仓库现在叫 "Forward Deployed Engineering Bootcamp"：六周，从第一个 agent 到带评测的多 agent 系统，最后交一个真实问题的项目。课表第 1 周就是 "leading without authority, communication, landing the role" |
| 15 | [thecoder8890/forward-deployed-engineer-roadmap](https://github.com/thecoder8890/forward-deployed-engineer-roadmap) | 101 | 17 | 英文 | 学习与职业路线：选方向、岗位做什么、招人方要什么技能、面试流程、作品集与毕业项目、薪酬与晋升。带 Discovery Brief 和 Design Doc 两个模板 |
| 16 | [yeasy/forward_deployed_engineering_guide](https://github.com/yeasy/forward_deployed_engineering_guide) | 68 | 10 | 中文、英文 | 《前线部署工程实践指南》：从发现客户现场的问题，到交付可运维、可接管的生产系统。有[在线阅读](https://baohua.ai/books/forward_deployed_engineering_guide/)、英文版、GitBook 和 PDF |
| 17 | [dataPro-lgtm/fde-interview-fieldbook](https://github.com/dataPro-lgtm/fde-interview-fieldbook) | 59 | 11 | 中英双语 | 面试手册："The FIELD loop"、7 天和 30 天学习计划、Field Case Lab、评分表 |
| 18 | [JayceHuang/fde-handbook](https://github.com/JayceHuang/fde-handbook) | 58 | 12 | 中文 | 《FDE 现场工程手册》。只读了描述 |
| 19 | [goday-org/FDE-Handbook](https://github.com/goday-org/FDE-Handbook) | 53 | 18 | 英文 | 面向 FDE 的生产手册，含 enterprise landing zones。只读了描述 |
| 20 | [zhixiongbai960-design/zhixiong-fde-guide](https://github.com/zhixiongbai960-design/zhixiong-fde-guide) | 52 | 24 | 中文 | 志雄《FDE 实战指南》：33 篇企业 AI 落地文章和 129 张图卡；个人非商业学习免费，商用须授权 |

更小的还有：[fdeopen/awesome-fde](https://github.com/fdeopen/awesome-fde)（22 星，邴越那本书的配套）、[jiji262/fde-guide](https://github.com/jiji262/fde-guide)（35 星，《从零到 FDE》转型课）、[ai-alchemy-lab/fde-arsenal](https://github.com/ai-alchemy-lab/fde-arsenal)（7 星，任鑫的《中国 FDE 手册》，带他自己的判断）、[lhbzx1984/fde](https://github.com/lhbzx1984/fde)（0 星，但它的[网页版](https://lhbzx1984.github.io/fde)是一份约 9,600 字的《前置部署工程师从零入行完整学习指南》，含六大技能域、16 周学习计划和面试题）✔。

### 4.3 工具类（不是教程）

| 仓库 | Stars | forks | 许可证 | 做什么 |
|---|---|---|---|---|
| [AgnesAI-Labs/agnes-harness](https://github.com/AgnesAI-Labs/agnes-harness) | 4,837 | 718 | Apache-2.0 | "Agnes Harness：a pluggable agent harness for Forward Deployed Engineering"。把 LLM 当大脑、Agnes Sys1 当小脑、Harness 管记忆和身体；每次部署的成果做成可复用的插件；有公开基准和社区黑客松。中英双语 README |
| [wlsdks/ontology-atlas](https://github.com/wlsdks/ontology-atlas) | 184 | 27 | MIT | 桌面应用：人给 AI agent 派活时，两边共用一张 Markdown 地图（代码的，或客户的） |
| [gxfde/fde-workbench](https://github.com/gxfde/fde-workbench) | 117 | 39 | MIT | 开源的 FDE 项目工作台：调研、AI 机会、交付、团队协作 |
| [Dan-Cleary/fdestack](https://github.com/Dan-Cleary/fdestack) | 61 | 8 | MIT | Claude Code 技能包，八个技能一条流程：客户上下文、发现、范围、价值框架、POC；全部存在自己的私有 git 仓库里 |
| [xinnan-tech/xiaozhi-fde-talk](https://github.com/xinnan-tech/xiaozhi-fde-talk) | 44 | 22 | Apache-2.0 | FDE 和产品经理的需求访谈助手：实时转写、辅助提问、导出报告 |

## 5. 三类内容分别读什么（判断）

| 要什么 | 先读 | 再读 | 中文 |
|---|---|---|---|
| 教程 | Anthropic 的 Claude FDE 学习路径（免费、约 9.5 小时）→ amitshekhariitbhu 路线图 → fdelab.dev 练 | pierpaolo28 路线图；calmrocks 的 notebook；priyankavergadia 的 30 个菜谱；Szymon Paluch 的 5 步 | 范冰 fde4.ai → VanGong1999 知识库 → lhbzx1984 的 16 周计划 → 飞地 17 篇补基础 |
| 事实 | 维基百科词条和它引的报道 → The Pragmatic Engineer 两篇 → OpenAI、Anthropic 的官方页 | Bloomberry 的 1,000 条岗位分析；FDE Everything 的七种 FDE；TechCrunch、CNBC 的报道；§6 的时间线 | 博客园那篇；CSDN 的两篇；中国 FDE 名录 |
| 能力 | Daniel Vaughan 手册第 3、4 章 → Szymon Paluch（按招聘原文）→ Bloomberry 的技能统计 | Javi Santana（团队与招人）；Ramp 的四条原则；Latent Space；FDEOps 的现场做法；[SuperML 的面试七类题](https://superml.org/tutorials/fde-interview-questions) | 范冰书的附录 A（常用指标清单）；许良的手册；Liyuk 的六大能力域 |

怎么搭配（判断）：想要"做过的人怎么讲"，读 §3.1 的 3、6、15（三篇前 Palantir 员工）和 4、7、12（三位带团队或正在做的人）；想要"公司自己怎么说"，读 9、10、18；想要"这个岗位到底是什么、值不值"，读 1、8、11、16；想动手，读 10、13、17 加 GitHub 榜的 3、5、10。

## 6. 主笔读原文补充

**时间线：这两年发生了什么。** 每条后面是出处和核实标注。

| 时间 | 事件 | 出处 |
|---|---|---|
| 2009 年以前 | Palantir 已经在用这个头衔 | 维基百科词条 ✔，它引的是 Science 2009 年的一篇报道 ○ |
| 2016 年以前 | Palantir 的 FDE（内部叫 Deltas）人数比软件工程师多 | The Pragmatic Engineer ✔ |
| 2024-09 到 2024-11 | Ted Mabrey、Nabeel Qureshi、署名 Barry 三篇前员工的长文 | ✔ 三篇正文 |
| 2025-06-04 | a16z 发文称它是 startups 里最热的岗位 | a16z ✔ |
| 2025-08-12 | The Pragmatic Engineer 的深度文发表 | ✔ |
| 2025-10-13 | WSJ："AI Startups Have a New (Old) Secret Weapon: Forward Deployed Engineers" | 维基百科的参考文献 ✔，报道本身 ○ |
| 2025-11 | FT："The new hot job in AI: forward-deployed engineers"；Bloomberry 分析 1,000 条岗位 | FT 只见到 Hacker News 上的标题 ○；Bloomberry ✔ |
| 2026-02-26 | Reuters："What's the hottest job in AI right now?" | 维基百科的参考文献 ✔，报道本身 ○ |
| 2026-03-12 | WSJ："The Hottest Job in Tech Isn't Very Glamorous" | 维基百科的参考文献 ✔，报道本身 ○ |
| 2026-05-04、05-11 | Anthropic 宣布另建一家 FDE 咨询公司；OpenAI 成立 The OpenAI Deployment Company | The Pragmatic Engineer 的 The Pulse 转述 ✔ |
| 2026-05-12 | The Information：Google 计划招数百名工程师帮客户用起来 | ✔ 标题与摘要 |
| 2026-06-30 | AWS 投资 10 亿美元新建 Forward Deployed Engineering 部门，首批以"数千名"FDE 起步，5–6 人一组驻场 | [CNBC](https://www.cnbc.com/2026/06/30/aws-amazon-ai-forward-deployed-engineers.html) ✔、[TechCrunch](https://techcrunch.com/2026/06/30/amazon-launches-new-1-billion-fde-org-following-openai-and-anthropic/) ✔ |
| 2026-07-02 | 微软投入 25 亿美元、6,000 名员工，建 AI implementation unit；Fortune 称新部门叫 Microsoft Frontier | [CNBC](https://www.cnbc.com/2026/07/02/microsoft-commits-2point5-billion-6000-employees-ai-implementation-unit.html) ✔ 标题与摘要、[Fortune](https://fortune.com/2026/07/03/microsoft-big-bet-swiss-army-knife-enterprise-ai-frontier/) ✔ 标题与摘要 |
| 2026-07-30 | TechCrunch 转述猎头公司 C&T 的研报：全美约有 17,000 名 FDE，只有约 2,000 人能交出真正的 ROI，需求年内将增长 2,100% | TechCrunch ✔；研报本身 ○ |
| 2026-08-30 | NYT："Help Wanted: 'Forward-Deployed' Humans for the A.I. Era" | 维基百科的参考文献 ✔，报道本身 ○ |
| 2026-09-12 | Latent Space 刊出 Vinoo Ganesh 的长文 | ✔ |
| 2026-10-02 | Anthropic 发布 Claude Frontier Academy：1 亿美元，目标培养 1 万名 Frontier Deployed Engineers | Anthropic ✔ |
| 2026-10-03 | The Register 泼冷水："Embedded consultants … aren't new"；DoiT 告诉 The Register，它从 2011 年就这么做，只是 2025 年四季度才开始用这个词 | The Register ✔ |
| 2026-10-22 | OpenAI 发《What FDE means at OpenAI》 | ✔ |
| 2026-11-30 | Evil Martians：美国 FDE 岗位前九个月超过 7,300 条 | ✔ |

**The Pragmatic Engineer 2026-11 的五条更新**（原文摘三条，都是作者的判断，不是数据）✔：
- "In practice, most FDEs do not seem to contribute back to platforms."
- "The FDE role feels more like an 'AI-pilled solutions architect + product engineer combo' at many other places."
- 招人的公司"with few exceptions"都是在卖 AI 产品的公司，它们需要 FDE 帮客户把 AI 产品接进企业。

**Daniel Vaughan 手册里和"能力"直接对应的目录** ✔：第 3 章下的小节有 The T-Shaped Field Engineer、The Five Capability Families、The Common Skills Map、Judgement: The Dimension That Runs Through All Five。第 4 章下的小节有 Will This Keep Me Technical?、A Realistic Week、Travel and Burnout、Reading the Advert、The Interview。第 5 章起是方法，例如 The Five-Day Discovery Protocol。

**各家说的"FDE 到底有几种"** ✔：Bloomberry 说三种 ✔（第一种是"驻场写生产代码的软件工程师加技术顾问"，并引了 Reducto、Intercom 的招聘原文）；FDE Everything 说七种 ✔；The Agentic Founder 说三种同名的角色 ✔；Szymon Paluch 说要搜的头衔至少三个：Forward Deployed Engineer、Applied AI Engineer，"Frontier Deployed Engineer"则是培训路径 ✔；Barry 一文里 Hex 干脆不设 FDE，用 Software Engineer、Product Manager、Solution Engineer、Product Expert ✔。

**维基百科词条引的 13 个来源** ✔（便于自己往下读）：The New Stack（2026-05-16，Matthew Burns）、MarketWatch（2026-04-04）、NYT（2026-08-30）、WSJ（2025-10-13）、Reuters（2026-02-26）、Science（2009-07-24）、CNBC（2026-06-30，AWS）、CNBC（2026-07-02，微软）、Fortune（2026-07-03）、The Information（2026-05-12）、WSJ（2026-03-12）、Academy of Management Review（2026-09-15，一篇讲"非常规职位头衔"的论文）、Fast Company（2026-05-13）。其中 Fast Company 那篇据词条转述写到 a16z 把这个头衔叫作 "title arbitrage" ✔（词条转述）。

**范冰官网上的两句话** ✔：手册"解决'知道'：岗位全貌、方法论主干、落地框架——全文免费，读到够用就到此为止"；付费课"与书的重合度不到 20%"，并且"默认你有现场经验——我们不从「Token 是什么」讲起"。

**Hacker News 上的讨论** ✔：本主题得分最高的就是 The Pragmatic Engineer 那篇（106 分、98 条评论，2026-07-13 提交）。另有三个 Ask HN 帖子，评分都在 2–4 分，但评论是现场的声音：《What's the Deal with Forward Deployed Engineers?》（2026-03-27，7 条评论，发帖人说自己公司在招但找不到"会写代码加能面对客户"的人）、《Why is the term forward deployed engineer (FDE) popular all of a sudden?》（2026-06-12，4 条评论，最上面的一条说这就像十年前把 Business Analyst 改叫 Data Scientist）、《Are You a Forward Deployed Engineer?》（2026-10-30，3 条评论，正文没读）。

## 7. 落选与要小心的

| 网站 | 为什么不进榜 |
|---|---|
| [forward-deployment-engineer.com](https://forward-deployment-engineer.com/blog)（站名 FDE Guide） | 博客列表 25 个标题，看到日期的都是 July 22, 2026、都是 "6 min read"，没有作者。分类很全（行业手册、薪资、合同工与全职），但疑似批量生成（判断） |
| [thinkwithclaude.com](https://thinkwithclaude.com/blog/fde-beginner-skills-roadmap)、[aicodex.to](https://aicodex.to/learn/forward-deployed-engineer)、[superml.org](https://superml.org/tutorials/fde-interview-questions)、[devopsschool.com](https://devopsschool.com/blog/forward-deployed-engineer-masterclass) | 没有署名（thinkwithclaude 的元信息里有一个名字 Shantanu Anand，superml 有 Bhanu Pratap Singh，devopsschool 有 Rajesh Kumar），站名或文风让人没法判断作者是否做过 FDE。内容对题，可以当线索，不要当依据（判断）。aicodex 那页写 Anthropic 的 FDE 培训是 partner-only，而主笔打开的路径页写着 Register 和 FREE，两边说法不一致 `?` |
| [getperspective.ai](https://getperspective.ai/blog/the-forward-deployed-engineer-playbook-how-to-structure-run-and-scale-an-fde-function-in-2026) 等厂商博客 | 文章一开头就是自家的访谈 agent 模板 |
| [fde.academy](https://fde.academy/)、[Scaler](https://www.scaler.com/ai-forward-deployed-engineer-course)、[Interview Kickstart](https://interviewkickstart.com/courses/forward-deployed-engineering)、[Product School](https://productschool.com/courses/forward-deployed-engineering-certification)、[Great Learning](https://www.mygreatlearning.com/academy/learn-for-free/courses/forward-deployed-engineering)、[Coursera 上的 IBM 证书](https://www.coursera.org/professional-certificates/ibm-forward-deployed-engineer-for-enterprise-ai) | 都是课程销售页。能读到的信息：fde.academy 自称"8-Month FDE Program"、印度首批；Scaler 是 12 个月；IBM 那个是 7 门课，用 watsonx、IBM Z、Terraform、Vault。主笔没有买课，不知道质量。fde.academy 的博客有一篇《How to Become a Forward Deployed Engineer: Complete Roadmap》可以单看 |
| [Kai Rollmann](https://kairollmann.de/2025/11/06/forward-deployed-engineer-the-new-full-stack-frontier/)、[Jay Goel](https://jaygoel.com/posts/building-an-fde-motion/)、[Keith Brown](https://keithbrown.com/forward-deployed-engineers) | 都是个人站，都对题，但各只有一篇短文（800–1,300 词）。Jay Goel 那篇讲怎么算 FDE 的投入产出、要不要向客户收费，值得单独一读。另一个个人通讯 [The VC Corner](https://www.thevccorner.com/) 的 FDE 手册那篇没找到正确地址 |
| [AI Enablement Insider](https://www.aienablementinsider.com/p/do-you-really-need-forward-deployed-engineers)、[Flybridge](https://www.flybridge.com/ideas/the-bow/why-95-of-startups-get-the-forward-deployed-engineer-role-completely-wrong)、[HFS Research](https://www.hfsresearch.com/research/fde-optional-ai-flywheel-spin/)、[Cognizant](https://www.cognizant.com/us/en/glossary/forward-deployed-engineer)、[IDC](https://www.idc.com/resource-center/definitions/what-is-forward-deployed-engineering/)、[Netguru](https://www.netguru.com/blog/forward-deployed-engineer-role-guide)、[GeeksforGeeks](https://www.geeksforgeeks.org/blogs/forward-deployed-engineer-role-skills-salary-roadmap/)、[CIO](https://www.cio.com/article/4259054/whats-a-forward-deployed-engineer-a-hybrid-tech-consulting-role-on-the-rise.html) | 机构或媒体的解释文，互相转述的多。AI Enablement Insider 那篇是少见地泼冷水的："Reddit 上的人说 FDE 就是老部署顾问的新版本" ✔ |
| Amazon 上的[《Forward Deployed Engineer Rule Book》](https://www.amazon.com/dp/B0FXSZW5HB) | 自出版的书，只见到商品页 |
| [arXiv 2610.22350](https://arxiv.org/abs/2610.22350)《FDE-Gym: The Last Mile of AI Delivery》 | 论文，不是网站。2026-10-15 提交，26 位作者，做的是"AI 能不能替 FDE 做最后一公里"的基准。和"学做 FDE"是两件事，但它提的问题值得一读 |
| [wmyskxz.cn 周刊第 192 期](https://wmyskxz.cn/weekly/192)、[odooapp.cn](https://www.odooapp.cn/blog)、[rnc.dev](https://rnc.dev/) | 只是提到 FDE（前者全文出现 5 次）；Odoo 应用商店的博客；rnc.dev 在 Hacker News 上的标题曾是 "AI-Native FDE for the RNC"，现在打开是美国共和党全国委员会的一个门户页 ✔ |
| [fitsuli/FDE.AI-docs](https://github.com/fitsuli/FDE.AI-docs)（707 星） | 和前线部署无关，2020 年建库，说的是另一个 FDE.AI ✔ |

**打不开或读不到的**（本机带代理实测，2026-12-21）：FT、DataCamp、The New Stack、IIT 的博客、Udemy 返回 403；WSJ、Reuters、MarketWatch 返回 401；知乎专栏返回 403；FT 显示 "Security verification"。Palantir 官网的 [forward-deployed-engineering 页面](https://www.palantir.com/offerings/forward-deployed-engineering/)能打开（200），但正文靠脚本加载，主笔和抓取工具都没读到；McKinsey 的解释文请求超时。确实 404 的：learnku 上据搜索结果存在的两篇文章（FDE 实战课、极客时间《FDE 交付实战营》的介绍），以及 Harvard 职业中心博客那篇（搜索引擎给的地址被截断了，没找到正确的）。

## 8. 难点与现实差异

- **写的人多，做过的人少。** 这一轮打开的 96 个页面里，能确认作者亲手做过 FDE 或建过 FDE 团队的不到 15 个；其余是培训机构、厂商博客和没有署名的站（判断）。分辨的办法是看它有没有具体的项目细节：FDE Hub 写到客户送来的扫描件分辨率低到抽取不可靠，Javi Santana 写到团队替客户接管了项目管理，这种细节编不出来。
- **"事实"在快速变化。** Daniel Vaughan 手册的页面日期从 2026-05 到 2026-12，fdelab.dev 的页脚提醒数字只到 2026 年 9 月。半年前的招聘数据、薪资数字现在要重新看。
- **中文内容跟着英文走，但有本地判断。** 阿里云开发者社区那篇把 FDE 分成"技术纵深型"和"场景应用型"两种范式 ✔，任鑫的《中国 FDE 手册》把问题落在"缺人进到业务里去改流程" ✔。这两篇是中文里少见的自己下判断的。
- **榜单是 2026-12-21 的快照。** fde-cookbook 建仓 10 天就 346 星；The Pragmatic Engineer 那篇 2026-11 才转免费。这个话题每个月都有新东西。

## 9. 中国特殊情况

1. **个人站少，社区和公司多。** 中文里能称"个人网站"的只有：范冰的 [fde4.ai](https://fde4.ai/)（作者官网、开源全书、纸质版三样齐全）、VanGong1999 的[知识库站](https://vangong1999.github.io/FDE/)、lhbzx1984 的[学习指南](https://lhbzx1984.github.io/fde)（个人 GitHub Pages，仓库 0 星），以及博客园、CSDN 上的个人文章 ✔。其余是社区或公司：[FDE 中国社区](https://fdechina.ai/)、[OpenFDE](https://open-fde.com/)、[飞地](https://fdesky.com/)、[中国 FDE 名录](https://fde.dropleap.cn/)（水滴跃动做的，创始人著《FDE：AI 的胜负不在于模型》）、[一份行业白皮书站](https://chinafde.goodpoint.top)（只读到标题）✔。
2. **译名不统一，搜的时候要全试。** 前线部署（范冰书名、邴越书名、VanGong1999、许良、yeasy）；前沿部署（xdash 的仓库描述、[阿里云开发者社区](https://developer.aliyun.com/article/1754583)、[CSDN](https://blog.csdn.net/lincats/article/details/162164880)、飞地、志雄）；前置部署（lhbzx1984、中国 FDE 名录、[CSDN 另一篇](https://www.csdn.net/detail/weixin_42628941/295014)）；驻场交付（Liyuk 的 Interview-Book）✔。
3. **三本中文书。** 范冰《前线部署工程师：人工智能时代的客户价值交付秘籍》（人民邮电出版社，2026-10，240 页）✔；邴越《FDE前线部署工程师：企业AI转型与智能体工程化交付》（清华大学出版社，FDE 中国社区首页称销量 5,000 多册）✔；许良《FDE：企业 AI 落地实战手册》（开源，主笔没查到纸质版 `?`）✔。
4. **国内招聘的直接证据很少。** [CSDN 上一篇](https://blog.csdn.net/weixin_46961967/article/details/161236127)（2026-05-19，匿名账号，3.9 千次阅读）的作者说在招聘网站上刷到「豆包 AI 大模型 FDE」，字节火山引擎挂的，在杭州 ✔（作者转述，主笔没有见到原 JD ○）。FDE 中国社区首页写 "OpenAI 正在东京、新加坡、首尔、旧金山、纽约、伦敦等地招聘 FDE 与部署负责人" ✔。[腾讯云开发者社区](https://developer.cloud.tencent.com/article/2742847)有专栏《FDE工程师-从AI技术实现到业务落地》✔。
5. **中文仓库的许可要逐个看，多数不是标准开源许可。** 范冰：没有许可文件，README 写"免费阅读与非商业性分享"，商用须书面许可 ✔。许良：自定义许可，禁商用、须署名 ✔。志雄：个人非商业学习免费，商用须授权 ✔。VanGong1999：README 写原创内容采用 MIT，接口没有识别出来 ✔。Liyuk：MIT ✔。要拿去做课程或产品，先看清这一条。
6. **国内文章最爱用的对比是"是不是换了名字的外包"。** 博客园那篇的标题直接问"是不是一张更贵的外包工牌" ✔；CSDN 上"老金"那篇开头就"泼一盆冷水" ✔；doc.gpt88.cc 上那篇《零基础如何进入 FDE》开头说很多人把它理解成"懂一点技术的售前" ✔。
7. **访问。** 国内站点直连即可；知乎专栏对本机返回 403（需要登录），所以知乎上的"FDE 是什么，为什么 2026 突然爆了？"只见到搜索摘要 ○。

## 10. 对流行说法的更正

| 流行说法 | 核实结果 |
|---|---|
| "FDE 是 AI 时代才有的新岗位" | 维基百科：Palantir 2009 年以前就在用这个头衔 ✔。The Register 采访的人认为"驻场专家"这个做法并不新 ✔ |
| "FDE 做完现场会把东西反哺成产品功能" | 这是 Palantir 的做法，不是普遍情况。The Pragmatic Engineer 2026-11 的更新："most FDEs do not seem to contribute back to platforms" ✔；The Agentic Founder 说多数公司只做了第一步 ✔ |
| "Nabeel Qureshi 那篇叫 The Palantir Philosophy，在 nabeelqu.co" | 搜索模型给的这个标题和地址不对。主笔读到的是《Reflections on Palantir》，在 nabeelqu.substack.com，2024-10-15 ✔；nabeelqu.co 那个猜测的地址返回 429，没有读到 `?` |
| "Zoe Scaman 写过 The Roots of Palantir's Success" | 搜索结果和 AI Enablement Insider 的转述都指向这个名字，但 zoescaman.com 上那个地址能打开、读不到正文 ✔。能读到的是她 Substack 上的《The Palantir Model》（2025-12-08，约 2,950 词），讲的是战略，全文 "FDE" 只出现 5 次 ✔。她开头就写 "I am not a fan of Palantir" ✔ |
| "roadmap.sh 的仓库是 roadmap-sh/roadmap.sh" | 那个地址现在 404。页面上的链接指向 kamranahmedse/developer-roadmap，接口现在解析到 nilbuild/developer-roadmap（374,206 星）✔ |
| "腾讯云推出了 FDE 认证" | 只在 CSDN 的自媒体文章里见到；搜索引擎没有返回腾讯云官方页面，各篇文章里 FDE 的全称分别写成 Frontier Deployment Engineer 和 Forward Deployed Engineer `?` |
| "fdesky.com（飞地）是个人网站" | 页面元信息写的运营方是北京常温教育科技有限公司 ✔ |
| "FDE 在中文里叫某某某" | 至少四种写法并存，见 §9 ✔ |
| "搜索工具够用" | 这轮 WebSearch 6 个并发全部被限流（错误码 1302），改成一次一个之后恢复。Bing 对脚本请求只按第一个词匹配，Brave 第 6 个查询起返回 429，DuckDuckGo、Mojeek、Ecosia、Google 都不返回结果。最后靠的是 WebSearch（单发）、Hacker News 的 Algolia 接口、维基百科的参考文献和 GitHub。脚本和坑都记在 playbook 的 `13_web_search.sh` ✔ |

## 11. 未能核实的部分

1. 所有课程的质量：Anthropic 学习路径里的课、fde.academy、Scaler、IBM 证书，主笔都没有上课。
2. 付费墙后面的正文：FT、WSJ 两篇、NYT、Reuters、MarketWatch、The Information 的全文。
3. 文章里引用、主笔没有回查出处的数字：C&T 研报的"2,100%""2,000 名""17,000 名"；Indeed 的"643 → 5,330"；"1,500 名 FDE 每周 31% 的时间写代码"；BCG 的"800 家公司研究"和"70 亿美元"；Bloomberry 的薪资统计；lhbzx1984 引的"MIT NANDA 研究 300 个项目、95% 没有产生可衡量的利润影响"。
4. 薪资。各文给出的区间差得远：forward-deployment-engineer.com 写"15 万到 50 万美元以上"，Straits Times 写新加坡中期职业"至少 12 万新元"，WSJ 的标题写"150 万美元的薪水"，博客园的标题写"128 万美元"。没有一个被回查 `?`。
5. Palantir 官方对 FDE 的定义（页面内容读不到）；McKinsey 的解释文（超时）；roadmap.sh 的节点内容。
6. Anthropic 的 FDE 学习路径对谁开放（aicodex 说 partner-only，页面写 FREE）。
7. "腾讯云 FDE 认证"和搜索结果里提到的"工信部 FDE"。
8. YouTube 频道（Coder Army、Krish Naik 的 FDE Bootcamp）和播客只见到标题，没有系统搜。

## 12. 用过的搜索词与原始数据

**WebSearch（10 次）**：前 6 次并发发出，全部被限流，没有结果——"forward deployed engineer" AI what it is skills；"AI FDE" forward deployed engineering guide；how to become a forward deployed engineer AI tutorial；forward deployed engineer blog lessons from customer deployments；FDE 前置部署工程师 AI 是什么 岗位 能力；"forward deployed" engineer newsletter substack personal blog ex-Palantir。后 4 次逐条核对过：FDE 前沿部署工程师 前置部署工程师 博客 教程 个人网站；Nabeel Qureshi "The Palantir Philosophy"（结果更正了标题，见 §10）；Zoe Scaman "The Roots of Palantir's Success"；腾讯云 FDE 前沿部署工程师 认证 考试 官方。

**Hacker News（8 组）**、**GitHub（16 组）**、**Brave 与 Bing RSS（87 组）** 的查询原文分别保存在 [hn-queries.txt](./data/ai-fde/hn-queries.txt)、[github-queries.txt](./data/ai-fde/github-queries.txt)、[queries-web.txt](./data/ai-fde/queries-web.txt)。

**怎么从 500 多条搜索结果走到 30 个网站**（判断，供下次复用）：WebSearch 负责中文和"是谁写的"这类事实；Hacker News 接口负责找英文的个人博客和长文，得分直接当热度；维基百科的参考文献负责找权威媒体；GitHub 负责找成体系的手册和路线图，README 里又会带出作者的个人站（范冰的 fde4.ai、VanGong 的知识库站、FDEOps 的通讯都是这么来的）。Bing 和 Brave 两个引擎一共只贡献了十来个别的路没搜到的候选，耗时却占了一大半，下次放在最后再用。
