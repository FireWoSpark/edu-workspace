# 18 · 按模型收集热门作品与高复用 Prompt：Claude、GPT‑6.3 Astra、MiniMax H3（附 50 条真实样本与取数脚本）

> 调研日：2026-12-18。起因是一份"三层收集策略"（官方与社区画廊 + GitHub 仓库 + 社交检索）。本次做了三件事：把策略里引用的来源逐条核实；按策略实际取数；把取数过程整理成可重跑的脚本。
> 取证方式：没有派子代理。三个模型的官方页面、官方仓库文件、聚合仓库的数据文件由主笔直接抓取和解析；GitHub 星数、fork 数、推送时间来自仓库 API；X 播放与点赞数来自聚合仓库 2026‑12‑14 的快照。脚本 8 个，全部只读，在 [playbook-prompt-collection/](./playbook-prompt-collection/README.md)；落盘数据在 `data/prompt-collection/`（429 条结构化条目 + 134 个仓库的元数据）。
> 证据标注：`✔` 主笔亲自读到（页面正文、仓库文件、数据文件、接口返回）；`○` 只见检索工具的摘要，主笔没打开原文；`?` 未核实或没找到。
> 相关：[从 Prompt 到 Skill 到 Agent 的教程盘点](./11-prompt-skill-agent-tutorials.md) · [做 UI 设计的 Skill 与风格参考](./16-ui-design-skills-and-style-resources.md) · [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [通用调研脚本](./playbook/README.md)

## 1. 结论先行

1. **三个模型都是真的，策略的骨架也成立；但原文引用的 15 个来源里，有 6 个描述不准或已经过时（§3）。** GPT‑6.3 Astra 于 2026‑12‑11 发布 ✔；MiniMax H3 的官方仓库建于 2026‑07‑30，"海螺 3.0"是产品侧的叫法 ✔。
2. **每个模型都有一个"结构化的一手源"，比逛画廊、搜社交省事得多。** Claude：官方 Prompt Library 页面内嵌 52 条 prompt，43 条带可替换槽位，每条带一句 "Why this works" 和出处 ✔。H3：官方仓库自带 `h3-prompt-writing` skill，写明 5 种输入模式、3 个核心字段或 6 段式，以及 `[Shot N]`、`At 00:03.500`、`(S1)`、`<d>[语言]…</d>` 的写法，附 5 个完整案例 ✔。Astra：OpenAI 官方指南直接公开了 5 段 Codex 系统提示词 ✔。
3. **"Astra 公开的视觉作品画廊较少"不成立。** `flowith-ai/awesome-gpt-6.3-astra` 收录 2,896 条 X 上的 Astra 作品，全部带成片和原帖链接，28 条播放破百万；音视频、3D、游戏三类合计占 62% ✔。
4. **"热门作品"和"可复用 prompt"是两拨东西。** Astra 那 2,896 条里只有 224 条（7.7%）作者公开了 prompt，长度中位数 42 个字符——313.7 万播放的那条，prompt 是 "make my favorite cat." ✔。复用价值在"作品 + 做法"，不在 prompt 文本。
5. **H3 的官方语法和社区实际写法是脱节的。** 我取回的 75 条第三方 H3 prompt 里，只有 5 条用了官方字段式，其余是自由文本 ✔。收藏时要分清"官方规范"和"跑得通的民间写法"。
6. **GitHub 上 H3 的生态比原文描述的大，但要认版本。** 共发现 134 个仓库（Claude 56、Astra 33、H3 45），其中 12 个是旧版本的（GPT‑6 Astra 时代 8 个、Hailuo 02 时代 4 个）✔。原文推荐的 `EliFuzz/awesome-system-prompts` 最后推送是 2026‑03‑06，比 Astra 发布早 9 个月 ✔。
7. **社交检索这一层，本机走不通，但有替代。** X 和 Reddit 渠道都没添加，X 站内检索和 `min_faves` 过滤要登录；替代路径是聚合仓库，X 帖子连同互动数、采样日都在里面 ✔。EvoLink 是地区屏蔽，OpenAI 开发者文档对脚本返回 403 ✔。
8. **50 条样本已落盘**：Claude 17、Astra 16、H3 17；按证据等级 A 23、B 20、C 7，其中 21 条带成片（§4）✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 热门作品 | 作者公开分享、带可看成品（视频、可打开的页面或仓库）的东西。"热"按各平台自己的数字：X 的播放与点赞、GitHub 星数、画廊投票；没有数字的记"—" |
| 高复用 Prompt | 换成自己的主体还能用的指令：官方 prompt 库的条目、系统提示词节选、官方 skill 里的案例、作者公开的原始 prompt |
| 三层渠道 | 官方与社区作品画廊、GitHub 工程化仓库、社交平台检索。本次每一层都实际取过数 |
| 证据等级 | A 官方一手；B 有成片可核对（成片地址已写入数据，主笔没有逐条观看）；C 只有文本，或只核对了仓库的元数据 |
| 样本 | 从取回的条目里按"每个模型约三分之一、官方优先、带成片优先"挑 50 条。选哪几条写死在脚本里，源数据变了会在终端报出来 |
| 互动数 | 全部是聚合仓库在 2026‑12‑14 读到的 X 数字，比调研日早 4 天 |

## 3. 原文来源逐条核实

| # | 原文说法 | 核实结果 | 依据 |
|---|---|---|---|
| 1 | Artifact Hall of Fame：按 X 真实浏览量和投票排序 | ✔ 属实，但原文没给网址：[artifacthof.com](https://artifacthof.com/)。现有 60 个作品；"Trending on X" 按曝光量排；每周三人工选 1 个入选，附作者自述的做法；2026 年 10 月起。原文配的 Reddit 链接本机打不开，另一个链接 claudeable.co 只是目录条目，不是榜单 | 站点首页正文 |
| 2 | Made with Claude：分类归档，适合找 UI 灵感与一键 Remix | ✔ 存在，但全站只有 10 个作品（首页加 11 个分类页合计），不公开 prompt、浏览量和日期，页脚链的 GitHub 仓库 404。排不出"热门" | 首页与分类页、仓库 API |
| 3 | Simon Willison's Tools Collection：百余个单页工具 | ✔ 存在，现在是 248 个（2024 年 59、2025 年 111、2026 年 78），有公开索引 `tools.json`；工具页不附当时的 prompt | `tools.json` |
| 4 | Claude Code 官方 Prompt Library：按角色和任务分类，附 Why this works | ✔ 属实。52 条，分 Discover 7、Design 6、Build 22、Ship 5、Operate 12 五个阶段，可按角色筛（产品、设计、文档、市场、安全、运维、数据）；43 条带可填槽位；页面有简体中文版 | 页面内嵌数据 |
| 5 | `ai-boost/awesome-prompts` 里的 `claude_artifacts_prompt.md`：Artifacts 生成模板 | ⚠ 文件在，但它是 2024‑07‑09 从一条推文抄来的 Claude 3.5 Sonnet 系统提示词"泄露版"，不是生成模板，也不是现在的版本 | 文件开头注释、提交日期 |
| 6 | `awesome-claude-code`：CLAUDE.md 规范、子代理提示词、Artifacts 模板 | ⚠ 仓库在（60,280★），但它是资源目录（20 多个分类：Skills、Status Lines、Mods、Memory、Observability 等），不是 prompt 集。子代理提示词在另一个仓库 `VoltAgent/awesome-claude-code-subagents`（27,392★） | README 目录、仓库 API |
| 7 | `awesome-system-prompts`：提取适配新版编码模型的系统级约束 | ⚠ 仓库在（292★），但最后推送是 2026‑03‑06，比 GPT‑6.3 Astra 发布早 9 个月，不会有它的内容。Astra 的系统提示词节选，OpenAI 官方指南自己公开了 5 段 | 仓库 API、官方指南 |
| 8 | EvoLink MiniMax H3 指南：40+ 实测提示词及对应视频 | ? 本机地区屏蔽（403，标题 "We're not available here yet"），内容未核实 | 抓取状态码 |
| 9 | MaxVideoAI Hailuo 案例库：逐个点击看原始提示词及参数 | ✔ 属实。每条详情页有原始 prompt、渲染参数（引擎、模式、时长、画幅、分辨率、音频）、成片和当前报价。两页共 25 条（H3 与 H3 Max），2 条版式不同没解析出来。是站点自测，不是官方 | 详情页正文 |
| 10 | Pixara Hailuo 指南：百余个实操模板 | ○ 页面在，110 个编号示例；页面自述只在站内实际生成过 4 条测试片，其余是模板而不是实测 | 检索工具摘要 |
| 11 | 搜索 `awesome-minimax-h3-prompts`、`awesome-minimax-h3-skills` | ✔ 都有同名仓库：前者有多个（BeatAPI 231★、AtlasCloudAI 80★ 等），后者是 `gordonlu/awesome-minimax-h3-skills`（10★）。最该先看的其实是官方仓库 `MiniMax-AI/MiniMax-H3`（12,829★）自带的写 prompt skill | 仓库 API |
| 12 | Astra 偏重 Terminal-Bench，公开的视觉作品画廊较少 | 一半对。Terminal-Bench 4.1 是发布页的头条 ✔；"画廊少"不对，见结论 3 | OpenAI 发布页、聚合仓库数据 |
| 13 | 关注 Simon Willison 等开发者博客与 Artificial Analysis 榜单 | ○ 检索到：Simon Willison 的《GPT‑6.3 Astra is a beast at video creation and 3D modeling》；@ArtificialAnlys 称 Astra 在 Intelligence Index 排第 2，落后 Claude Fable 5.2 一分。主笔没打开原文 | 检索摘要 |
| 14 | `yixinkejilimited.com/cases/info-radar` | ⚠ 页面在，但它是"懿信情报雷达"的产品案例页，只在一份日报摘录里提到 Astra 的 Terminal-Bench 成绩，不是 prompt 或评测来源 | 检索工具摘要 |
| 15 | X 检索公式（`min_faves:100`、`min_faves:200`） | ? 没测。本机 X 渠道未添加。可参考的现成门槛：聚合仓库收录 Astra 作品的规则是"至少 200 播放或 10 赞"，且原帖或作者回复要写明是 GPT‑6.3 Astra 做的 ✔ | 聚合仓库 README |

## 4. 50 条样本

构成：Claude 17（官方 prompt 12、作品 1、仓库 4），GPT‑6.3 Astra 16（官方系统提示词节选 5、作者公开 prompt 的作品 7、热门作品 2、仓库 2），MiniMax H3 17（官方案例 4、官方 skill 2、官方展示柜搬运 4、带 X 出处的词库 4、案例站 2、仓库 1）。每条的完整字段（适用模式、成片地址、可替换变量、prompt 节选、备注）在 [sample-50.jsonl](./data/prompt-collection/sample-50.jsonl)，宽表在 [sample-50.md](./data/prompt-collection/sample-50.md)。

怎么读下表：热度里的播放与点赞是 2026‑12‑14 的 X 快照，星数是调研日的 GitHub API 值。证据 A 官方一手，B 有成片可核对，C 只有文本或只核对了仓库元数据。"结构骨架"是从 prompt 正文里按规则认出来的控制语法，"自由文本"表示没用官方字段式。

**Claude**

| # | 类型 | 名称 | 热度 | 输入：模式 / 触发 | 结构骨架 | 证据 |
|---|---|---|---|---|---|---|
| 1 | 提示词 | [Get oriented in a new repository](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 2 | 提示词 | [Find where something happens](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 3 | 提示词 | [Find and fix a failing test](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 | A |
| 4 | 提示词 | [Write tests, run them, fix failures](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 | A |
| 5 | 提示词 | [Review your changes before you commit](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 6 | 提示词 | [Implement from a screenshot and self-check](https://code.claude.com/docs/en/prompt-library) | — | 粘贴设计图后发送 | 带自检 + 直接给材料 | A |
| 7 | 提示词 | [Build a small internal tool from scratch](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 8 | 提示词 | [Draft a spec by interview](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 9 | 提示词 | [Fix a precise visual bug](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 + 给阈值 | A |
| 10 | 提示词 | [Run a security review with a subagent](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 交给子代理 | A |
| 11 | 提示词 | [Turn a recurring task into a skill](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 固化成 skill / 规则 / 工具 | A |
| 12 | 提示词 | [Migrate a pattern across the codebase](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | A |
| 13 | 作品 | [3D Physics Playground](https://madewithclaude.com/artifact/3d-physics-playground) | — | 单文件交互式 Artifact（可 Remix） | 单文件交互式 Artifact（HTML/CSS/JS，可 Remix） | B |
| 14 | 仓库 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 241,870 ★ | A single CLAUDE.md file to improve Clau… | 见仓库（未逐条读内容） | C |
| 15 | 仓库 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60,280 ★ | A hand-picked collection of the finest … | 见仓库（未逐条读内容） | C |
| 16 | 仓库 | [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | 27,392 ★ | A collection of 100+ specialized Claude… | 见仓库（未逐条读内容） | C |
| 17 | 仓库 | [Piebald-AI/claude-code-system-prompts](https://github.com/Piebald-AI/claude-code-system-prompts) | 13,354 ★ | All parts of Claude Code's system promp… | 见仓库（未逐条读内容） | C |

**GPT‑6.3 Astra**

| # | 类型 | 名称 | 热度 | 输入：模式 / 触发 | 结构骨架 | 证据 |
|---|---|---|---|---|---|---|
| 35 | 提示词 | [Independent judgment](https://developers.openai.com/api/docs/guides/latest-model) | — | 写进系统提示词 / AGENTS.md | 系统提示词规则：情境 → 期望行为 → 例外条件 | A |
| 36 | 提示词 | [Task completion](https://developers.openai.com/api/docs/guides/latest-model) | — | 写进系统提示词 / AGENTS.md | 系统提示词规则：情境 → 期望行为 → 例外条件 | A |
| 37 | 提示词 | [Progress updates](https://developers.openai.com/api/docs/guides/latest-model) | — | 写进系统提示词 / AGENTS.md | 系统提示词规则：情境 → 期望行为 → 例外条件 | A |
| 38 | 提示词 | [Writing for others](https://developers.openai.com/api/docs/guides/latest-model) | — | 写进系统提示词 / AGENTS.md | 系统提示词规则：情境 → 期望行为 → 例外条件 | A |
| 39 | 提示词 | [Code-driven animation](https://developers.openai.com/api/docs/guides/latest-model) | — | 写进系统提示词 / AGENTS.md | 系统提示词规则：情境 → 期望行为 → 例外条件 | A |
| 40 | 提示词 | [One cat prompt in Opus 5.6, GPT-6.3 Astra and…](https://x.com/Lumesssss/status/2130421958408044773) | 313.7万播放 · 516 赞 | compare | 一句话任务指令（英语，21 字符） | B |
| 41 | 提示词 | [A pirate-ship cannon battle game in Three.js（…](https://x.com/akakuma0219/status/2131561938668945746) | 93.8万播放 · 3075 赞 | threejs / blender | 一句话任务指令（日语，17 字符） | B |
| 42 | 提示词 | [“Make the most AI-slop video you possibly can…](https://x.com/MatthewBerman/status/2131483662709592168) | 83.8万播放 · 9300 赞 | av | 一句话任务指令（英语，44 字符；提到 video） | B |
| 43 | 提示词 | [200 gummy bears melted into one giant bear: A…](https://x.com/0xRhinoX/status/2131500967778553909) | 51.1万播放 · 651 赞 | compare | 一句话任务指令（英语，61 字符） | B |
| 44 | 提示词 | [A full music video for Jay Chou's Dao Xiang（周…](https://x.com/LanzhiAI/status/2131782281404506400) | 48.6万播放 · 2344 赞 | av | 一句话任务指令（中文，15 字符；提到 mv） | B |
| 45 | 提示词 | [Red supercar on Christmas night: Astra vs Opu…](https://x.com/0chob/status/2130723847787712981) | 42.1万播放 · 974 赞 | threejs | 一句话任务指令（英语，68 字符；提到 three.js） | B |
| 46 | 提示词 | [Guitar tab written from a performance video（看…](https://x.com/TacKn79/status/2131744659064172714) | 39.5万播放 · 3278 赞 | av | 一句话任务指令（日语，9 字符） | B |
| 47 | 作品 | [The launch film 6.3 Astra made itself（6.3 Ast…](https://x.com/OpenAI/status/2131466959531442389) | 1925.0万播放 · 91284 赞 | official | 作品（作者未公开 prompt） | B |
| 48 | 作品 | [A dog that disappears when you pause（一按暂停就消失的…](https://x.com/Elizaveta_ai/status/2131841074440118479) | 1617.2万播放 · 58809 赞 | av | 作品（作者未公开 prompt） | B |
| 49 | 仓库 | [momozi1996/awesome-gpt-6.3-astra-games](https://github.com/momozi1996/awesome-gpt-6.3-astra-games) | 201 ★ | GPT-6.3 Astra 游戏合集 🎮 154+ 款可直接在浏览器体验的 A… | 见仓库（未逐条读内容） | C |
| 50 | 仓库 | [51bodila/101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) | 747 ★ | unlock 101% of GPT-6.3 Astra, set up th… | 见仓库（未逐条读内容） | C |

**MiniMax H3**

| # | 类型 | 名称 | 热度 | 输入：模式 / 触发 | 结构骨架 | 证据 |
|---|---|---|---|---|---|---|
| 18 | 提示词 | [官方案例 1：T2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 文生视频 | 三字段式、镜头 [Shot N]、切点 At 00:0X.XXX、说话人 (S1)、台词 <d>[语言]…</d>、镜头运动术语、切镜动词… | A |
| 19 | 提示词 | [官方案例 2：I2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 首帧图生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、说话人 (S1)、台词 <d>[语言]…</d>、参考标签 <Picture/Vid… | A |
| 20 | 提示词 | [官方案例 3：FL2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 首尾帧生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、镜头运动术语 | A |
| 21 | 提示词 | [官方案例 4：L2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 尾帧图生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、参考标签 <Picture/Video/Audio N>、镜头运动术语 | A |
| 22 | Skill | [h3-prompt-writing](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md) | — | Write MiniMax H3 video generation promp… | 官方 SKILL.md：工作流步骤 + 参考文件（base-en.txt / ref-en.txt） | A |
| 23 | Skill | [brand-promo-video-generator](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/brand-promo-video-generator/SKILL.md) | — | For marketers and creators producing pr… | 官方 SKILL.md：工作流步骤 + 参考文件（base-en.txt / ref-en.txt） | A |
| 24 | 提示词 | [Telescope Peek At MiniMax Fashion](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 4 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | B |
| 25 | 提示词 | [Abstract Tech MG Brand Short For H3](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 2 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | B |
| 26 | 提示词 | [Digital Pet Compendium Interface Animation](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 5 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | B |
| 27 | 提示词 | [Character, Action, And Shot Reference](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 0 张参考图 · 3 段参考视频 | 自由文本（非官方字段式）、一句话任务指令 | B |
| 28 | 提示词 | [Action Film Study 735905（动作短片案例 735905）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/10-second-16-9-photoreal-cinematic-wide-shot-fly-735905.json) | — | text-to-video · 10s · 16:9 | 镜头运动术语 | B |
| 29 | 提示词 | [Made with on（Made with on）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/made-with-on-438174.json) | — | text-to-video · 15s · 16:9 | 镜头运动术语 | B |
| 30 | 提示词 | [Six-character banquet hall battle（六人宴会厅大乱斗）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/created-with-minimax-design-578150.json) | — | text-to-video · 15s · 16:9 | 自由文本（非官方字段式） | B |
| 31 | 提示词 | [Rain stopping fantasy mishap（止雨魔法的意外）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/video-prompt-case-877940-877940.json) | — | reference-to-video · 14s · 16:9 | 六段式、镜头 [Shot N]、切点 At 00:0X.XXX、参考标签 <Picture/Video/Audio N>、主体 <Subj… | B |
| 32 | 提示词 | [MiniMax H3 Dialogue Example & Prompt: Bus Abo…](https://maxvideoai.com/video/652d2223-9c9e-4194-8a53-e71b0e95755a) | — | Text to video · 12s · 16:9 · 768P | 自由文本（非官方字段式） | B |
| 33 | 提示词 | [MiniMax H3 Max AI Short Film & Prompt: Disast…](https://maxvideoai.com/video/e8380225-db8c-4634-bfd6-1c47270dde7f) | — | Text to video · 12s · 16:9 · 768P | 镜头运动术语 | B |
| 34 | 仓库 | [LoveRain1997/h3-prompt-journal](https://github.com/LoveRain1997/h3-prompt-journal) | 615 ★ | Case-study journal of MiniMax H3 prompt… | 见仓库（未逐条读内容） | C |

几点说明：

- Astra 部分的"输入"一栏是聚合仓库给的分类或技术栈（av 即音视频，compare 是多模型对比），因为作者没写适用模式。
- BeatAPI 那条标题 "Made with on" 是源数据本身的问题，原样保留，用来说明结构化数据也要抽检（§9）。
- 仓库行（7 条）只核对了星数、fork 数、推送时间和描述，没有逐条读里面的内容。

## 5. 三个模型分别该看什么

### 5.1 Claude

- **官方库的六大模式**（页面原话）✔：Describe the outcome, not the steps；Give it a way to check its own work；Point at a reference；State the measurable target；Give it the artifact；Say how you want the answer。
- **"先试这五条"** ✔：Get oriented in a new repository；Find where something happens；Find and fix a failing test；Write tests, run them, fix failures；Review your changes before you commit。
- **出处分四路** ✔：Common workflows 23 条，How Anthropic teams use Claude Code 13 条，Best practices 10 条，Scaling agentic coding guide 3 条，Legal 2 条，Cybersecurity 1 条。页面最后修改于 2026‑10‑07。
- **和"交互式 Artifact"最接近的官方条目**只有一条 ✔：`create a {tool} using HTML, CSS, and vanilla JavaScript, then open it in my browser`。官方库里没有专门的 Artifacts 模板。
- **作品画廊三个，热度数据只有半个** ✔：artifacthof.com 有 X 曝光量排序和投票；Made with Claude 和 Simon 工具集都没有热度数字。
- **GitHub 上和 prompt 直接相关的仓库** ✔：`multica-ai/andrej-karpathy-skills`（241,870★，一个 CLAUDE.md）、`VoltAgent/awesome-claude-code-subagents`（27,392★）、`Piebald-AI/claude-code-system-prompts`（13,354★）、`travisvn/awesome-claude-skills`（16,130★）。

### 5.2 MiniMax H3

**官方规格**（官方 README）✔：全模态生成系统；输出 4–15 秒、24 FPS，短边默认 768 像素，2K 要走 H3‑Regenerate‑2K；音频 32 kHz 立体声；对话稳定支持 11 种语言（含中文）。系统分三块：H3‑Context‑IR（托管的预处理，未开源）、H3‑Base（768p）、H3‑Regenerate‑2K。两个输入变体：H3‑Base‑FL2VA（给 0、1、2 张图，对应文生、首帧、尾帧、首尾帧）和 H3‑Base‑Ref2VA（不超过 9 张图、3 段视频，每段 2–15 秒）。

**官方 prompt 语法**（`skills/h3-prompt-writing`）✔：

| 写法 | 规则 | 官方例句 |
|---|---|---|
| 基础模式的三个字段 | 顺序固定：`integrated_multimodal_description`、`overall_soundscape`、`non_diegetic_music` | 第一段写画面、动作、镜头、说话人、台词，后两段写环境音和配乐 |
| 镜头与切点 | 第一镜不带时间；之后的镜头编号递增，切点时间要在时长以内 | `[Shot 2] At 00:03.500, the camera cuts to...` |
| 镜头运动 | 写成句子里自然的动作，由"运动类型 + 幅度 + 速度"组成 | `The camera pushes in with small amplitude at slow speed toward the folded letter in her hands.` |
| 说话人与台词 | 说话人用固定编号 `(S1)` `(S2)`，合唱用 `(S1,S2)`；台词用 `<d>[语言]…</d>` | `The young woman with a quiet, breathy voice (S1) says: <d>[English] I get off at the next station.</d>` |
| 画外音 | 用原话 `says in an off-screen voiceover`，紧跟一句说明嘴唇没动 | `...while his lips remain completely closed.` |
| 跨切点的台词、被截断的话 | 连接点用 `<scenetrans>`，截断用 `<cutoff>` | — |
| 画面里的文字 | 放进英文双引号，保留原文不翻译 | `A red neon sign reading "营业中" glows above the doorway.` |
| 全参考模式 | 六段固定顺序：`subject_definitions`、`summary`、`retention_analysis`、`detailed_description`、`overall_soundscape`、`non_diegetic_music` | 标签写成 `<Subject N>`、`<Picture N>`、`<Video N>`、`<Audio N>`，全文保持一致 |

官方仓库共带 9 个 skill：1 个写 prompt 的（任何 agent 都能用），8 个风格化视频 skill（极简产品广告、3D 动画短片、纸定格讲解、品牌宣传片、MV 字幕、双人游戏开场、纸张拼贴讲解、手绘实拍），后 8 个依赖 MiniMax Hub 画布，各带一张成片 GIF ✔。

**第三方数据的规模与质量** ✔：BeatAPI 551 个 JSON（README 自称 550），文生视频 445、参考生视频 95、图生视频 7；15 秒的 415 条；每条带 X 原帖和提示词出处（在原帖里 341 条、在作者回复里 209 条）；有 1 条缺 source 字段。AtlasCloudAI 180 条里 52 条标注为官方展示柜。MaxVideoAI 23 条带渲染参数和报价。

### 5.3 GPT‑6.3 Astra

**官方页与指南** ✔：接口名 `gpt-6.3-astra`；上下文 1.05M tokens，最大输出 128K；每百万 tokens 输入 8 美元、缓存输入 0.40 美元、输出 40 美元。新增三样：Persistent mode（可持续工作数小时、有时超过一天；接口文档写最长 24 小时）、原生音频理解、视频理解。Persistent mode 下，给到 24 小时，开放式数学研究题得分 78.5%（最高推理档是 67.3%），KernelGen 1P 得 76.5%（最高推理档 60.8%）。855 条建站 prompt 里，评审在近五分之四的对比中更偏好 6.3 的结果。不支持 Pro mode 和 Ultrafast mode。迁移时在 Codex 里用 `$openai-docs migrate this project to gpt-6.3-astra`。

**官方给 prompt 的总则** ✔（原话）："Start with your existing prompt. Try removing broad instructions about formatting, coding style, and frontend design one at a time." 保留的是应用依赖的约定、设计要求和输出格式。指南公开的 5 段 Codex 系统提示词节选分别管：被质疑时怎么办、任务受阻时怎么办、多久汇报一次进度、替人代写时留什么、代码驱动的动画怎么要求。例如受阻那条：`If your chosen approach creates an obstacle causing you to stop or pause work, change your approach within the task scope and continue...`。

**X 上的作品**（聚合仓库，2,896 条，2026‑12‑14 快照）✔：来自 1,761 个作者，发布时间 2026‑12‑05 至 12‑13，其中 273 条是发布前的测试期作品；播放中位数 3,488，28 条破百万。分类：音视频 907、3D 557、多模型对比 382、游戏 343。播放前四：OpenAI 的发布片 1,925 万、"一按暂停就消失的小狗" 1,617 万、"12 小时做成的 Unreal、fal 和 Blender 预览" 1,127 万、"一句话做出的拆楼游戏" 727 万——这四条作者都没公开 prompt。

**作者公开了 prompt 的 224 条** ✔：英语 110、日语 65、中文 46、韩语 3；长度中位数 42 个字符，158 条不超过 60 个字符。按播放量靠前的几条：

| 播放 | 作者 | prompt 原文 | 做出来的东西 |
|---|---|---|---|
| 313.7 万 | @Lumesssss | `make my favorite cat.` | 同一句 prompt 在 Opus 5.6、GPT‑6.3 Astra 和 Neon 上的对比 |
| 93.8 万 | @akakuma0219 | `海賊船で大砲で撃ち合うゲーム作って` | Three.js 海盗船炮战游戏 |
| 83.8 万 | @MatthewBerman | `Make the most AI-slop video you possibly can` | 视频 |
| 48.6 万 | @LanzhiAI | `给我生成一个周杰伦稻香的 MV` | 完整 MV |
| 42.1 万 | @0chob | `a red supercar driving home on christmas night. three.js, 20 seconds` | 20 秒 Three.js 场景 |
| 39.5 万 | @TacKn79 | `TAB譜作ってみて` | 从演出视频写出吉他六线谱 |

**官方资源 10 条**（聚合仓库资源表里官方域名的部分）✔：发布文章、Using GPT‑6.3 指南、API 模型页、Persistent reasoning 指南、视频理解、音频理解、Codex 长任务说明、更新说明、发布说明、系统卡。

## 6. 经核实的渠道与取法

| 模型 | 层 | 渠道 | 实测情况 | 取法 |
|---|---|---|---|---|
| Claude | 官方 | [Claude Code Prompt Library](https://code.claude.com/docs/en/prompt-library) | 52 条，页面内嵌数据，通用抓取工具拿不到 | `03_fetch_claude.py library` |
| Claude | 画廊 | [artifacthof.com](https://artifacthof.com/) | 60 个作品，有 X 曝光量排序和每周入选说明；本次只读了首页 | 人工浏览 |
| Claude | 画廊 | [Made with Claude](https://madewithclaude.com/) | 10 个作品，无热度、无 prompt | `03_fetch_claude.py gallery` |
| Claude | 画廊 | [Simon Willison 工具集](https://tools.simonwillison.net/) | 248 个工具，公开索引 | `03_fetch_claude.py simon` |
| Claude | GitHub | 见 `github-repos.tsv` | 56 个仓库 | `02_discover_repos.sh claude` |
| H3 | 官方 | [MiniMax-AI/MiniMax-H3](https://github.com/MiniMax-AI/MiniMax-H3) | 5 个完整案例、9 个 skill | `04_fetch_h3.py official` 与 `skills` |
| H3 | 画廊 | [MaxVideoAI 案例库](https://maxvideoai.com/examples/hailuo) | 25 条带渲染参数与报价，站点自测 | `04_fetch_h3.py maxvideoai` |
| H3 | GitHub | [BeatAPI 词库](https://github.com/BeatAPI/awesome-minimax-h3-prompts)、[AtlasCloudAI 词库](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts) | 551 条带 X 出处；180 条中 52 条标注官方 | `04_fetch_h3.py beatapi` 与 `atlascloud` |
| H3 | GitHub | 其余 | 45 个仓库（含 4 个旧版） | `02_discover_repos.sh h3` |
| Astra | 官方 | [Using GPT‑6.3 指南](https://developers.openai.com/api/docs/guides/latest-model) | 5 段系统提示词节选；站点对脚本 403，读的是人工存档 | `05_fetch_astra.py guide` |
| Astra | 社交 | [flowith-ai 聚合仓库](https://github.com/flowith-ai/awesome-gpt-6.3-astra) | 2,896 条 X 作品，224 条带 prompt | `05_fetch_astra.py x-cases` |
| Astra | GitHub | 其余 | 33 个仓库（含 8 个旧版） | `02_discover_repos.sh astra` |
| 三个 | 社交 | X、Reddit | 本机未添加渠道，没测 | `06_social_search.sh` |

## 7. 归档模板与更新节奏

每条数据按"输入—输出—结构"三段存，字段如下（就是 `sample-50.jsonl` 的结构）：

| 段 | 字段 | 填什么 |
|---|---|---|
| 输入 | `model`、`kind`、`tier`、`input.source`、`input.url`、`input.trigger`、`input.mode` | 哪个模型、是 prompt 还是作品、来自官方还是社区、适用模式（如 H3 的首帧图生视频、Claude 的粘贴截图后发送） |
| 输出 | `output.has_output`、`output.output_url`、`output.heat` | 有没有成片可看、成片地址、热度（指标名、数值、采样日） |
| 结构 | `structure.skeleton`、`structure.variables`、`structure.prompt_excerpt`、`structure.prompt_chars` | 控制语法骨架、可替换变量、prompt 前 400 字符与原文字数 |
| 另加 | `evidence`、`notes`、`verified_by`、`fetched_at` | 证据等级、备注、怎么核实的、取数日 |

更新节奏（判断，不是实测结论）：官方源变化慢，每月重取一次即可；聚合仓库更新快，每周重取；X 的互动数隔一周就变，重取时连同采样日一起换，不要拿不同采样日的数字互相比较。

## 8. 对流行说法的更正

1. **"Astra 没什么视觉作品画廊"** → 有，而且很大：2,896 条，62% 是音视频、3D、游戏 ✔。
2. **"去 `ai-boost/awesome-prompts` 拿 Artifacts 生成模板"** → 那是 2024 年 7 月的 Claude 3.5 Sonnet 系统提示词泄露版 ✔。
3. **"去 `awesome-system-prompts` 拿适配新模型的系统级约束"** → 该仓库停在 2026 年 3 月；Astra 的系统提示词节选看 OpenAI 官方指南 ✔。
4. **"`awesome-claude-code` 里有子代理提示词和 Artifacts 模板"** → 它是资源目录；子代理提示词在 VoltAgent 的仓库 ✔。
5. **"Made with Claude 适合找灵感和一键 Remix"** → 全站 10 个作品，没有热度也没有 prompt ✔。
6. **"Pixara 有百余个实操模板"** → 110 个示例，页面自述只实测过 4 条 ○。
7. **"EvoLink 有 40+ 实测提示词"** → 未核实，本机被地区屏蔽 ✔。
8. **"Simon Willison 百余个工具"** → 已经 248 个 ✔（数字过时，方向没错）。

## 9. 难点与现实差异

1. **"热门"在各处不是一把尺。** X 看播放和点赞，GitHub 看星数，artifacthof 看曝光量和投票；官方 prompt 库、Made with Claude、Simon 工具集根本没有热度数字 ✔。
2. **官方语法和民间写法并存。** H3 官方 skill 要求字段式，75 条第三方样本里只有 5 条照做，其余自由文本也挂着成片 ✔。哪种效果好，主笔没有比较。
3. **prompt 公开率低且很短。** Astra 公开 prompt 的只有 7.7%，中位数 42 个字符 ✔。
4. **版本漂移到处都是。** GPT‑6 Astra 和 GPT‑6.3 Astra、Hailuo 02 和 H3 的仓库混在同一个搜索结果里；聚合仓库的收录规则第一条就是"GPT‑6、6.1、6.2 或没写型号的不算" ✔。
5. **同一台机器，不同抓取通道结果不同。** developers.openai.com 对 curl 是 403；evolink.ai 是地区屏蔽；Reddit 连接被重置；github.com 网页直连超时但 gh 正常 ✔。另外有一次网页读取工具对 evolink 的请求返回了另一个站的内容，靠页面里的 canonical 地址才发现 ✔。
6. **结构化数据也有脏数据。** BeatAPI 有 1 条缺 source 字段，有标题和描述对不上的条目（动作片的描述写着 horror），有标题是 "Made with on" 的条目；MaxVideoAI 25 条里 2 条版式不同 ✔。
7. **两种 GitHub 搜法结果不重叠。** `gh search repos "几个词"` 是带引号的精确短语搜索，同一个词组最高只搜到 274★；走接口按词搜最高 3,123★ ✔。通用 playbook 的 `01_github_search.sh` 用的正是前一种，这次没有改它。
8. **macOS 自带的 bash 3.2 会吞字节。** 变量后面紧跟中文全角括号时（`$TW）`），多字节字符的首字节被吃掉，输出变成乱码；写成 `${TW}` 就好 ✔。

## 10. 中国特殊情况

- **中文 prompt 就在热门里。** Astra 公开 prompt 的 224 条里中文 46 条，如"给我生成一个周杰伦稻香的 MV"（48.6 万播放）✔。
- **H3 官方支持中文对话**，国内有单独的接口和产品入口：platform.minimaxi.com、hailuoai.com、hub.minimaxi.com ✔。
- **中文的 H3 skill 和短剧流水线已有现成仓库**（只核对了描述）✔：`lixiaoxiao9888-create/forest-laoli-h3`（151★，海螺 3.0 短剧全流程 Skill）、`suihe1/short-drama-production`（192★）、`UnderleveledBuilder/awesome-short-drama-skills`（3,567★）、`10291124jcjc-dotcom/ancient-rap-battle`（270★，用 H3 做对口型）。
- **Claude 官方 Prompt Library 有简体中文版**：把网址里的 `en` 换成 `zh-CN` ✔（只确认了导航里有这个入口，没读内容）。
- **本机连不上或被拦的** ✔：evolink.ai（地区屏蔽）、developers.openai.com（403）、Reddit（连接重置）、github.com 网页（超时）、X 和 Reddit 的读取渠道（未添加）。

## 11. 未能核实的部分

1. EvoLink 页面的内容（地区屏蔽）。
2. Reddit 帖子的正文和评论；artifacthof.com 与这个帖子的关系只见检索摘要（○）。
3. X 检索公式和 `min_faves` 过滤：渠道没登录，没测。所有 X 数据来自聚合仓库的 2026‑12‑14 快照，没有回原帖逐条核对。
4. Simon Willison 的 Astra 文章、Artificial Analysis 的榜单、Terminal-Bench 4.1 的具体分数：只见检索摘要（○）。OpenAI 发布页正文只写了"高于 Gemini 4 Neon 和 Claude Fable 5.2，单任务成本约为 Fable 的十分之一" ✔。
5. 样本里的 7 个仓库行只核对了元数据；除官方仓库、flowith、BeatAPI 和 `hesreallyhim/awesome-claude-code` 的目录外，其余仓库的 README 没读。
6. MaxVideoAI 有 2 条没解析出来；Pixara 的 110 个模板没逐条看。
7. AtlasCloudAI 的 "official" 标注和 BeatAPI 的 "source-verified" 都是仓库自述，没有逐条回 X 核对。
8. H3 的 8 个风格化 skill 只读了开头的描述，成片 GIF 没看；5 个官方案例的效果也没有生成验证。
9. OpenAI 指南是人工存档后解析的（站点对脚本 403），页面更新后要重新存档。
10. 官方 README 提到的 Hugging Face 版 Prompting Guidance 没读到（本机接口返回空）。
11. artifacthof.com 的 "Trending on X" 标注快照日是 2026‑10‑17，同时写着"每日刷新"，两者对不上，主笔没有深究。
