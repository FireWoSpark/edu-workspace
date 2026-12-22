# 12 · "解决自己的问题"：AI 能做什么的开源 Use Case 盘点

> 调研日：2026-12-18。星数经 GitHub 仓库 API 逐个核对；仓库定位以仓库描述和 README 开头为准，没有安装运行任何一个仓库。
> 证据标注：`✔` 主笔直接读到（GitHub API、README、页面全文或页面标题）；`○` 抓取工具转述的页面内容或检索摘要，未逐字复核；`?` 未核实或没找到。
> 相关：[Prompt → Skill → Agent 教程盘点](./11-prompt-skill-agent-tutorials.md) · [GitHub 榜单](./01-github-top-repos.md) · [可行性](./10-feasibility-entry-points.md)

## 1. 结论先行

1. **有，而且按关注度看比教程类高一个量级。** OpenClaw 39.6 万星、Hermes Agent 27.4 万星；教程类第一名（微软生成式 AI 入门课）是 12.6 万星 ✔。
2. **"solve your own problem" 是 AI 圈的共识性建议，但没有一个以此命名的权威仓库或榜单。** GitHub 上直接搜这句话，出来的都是 4 星以下的个人仓库 ✔。所以本榜是按"仓库的核心用途是让个人解决自己的具体问题"这个口径自己筛的，换口径结果会变。
3. **这类仓库天然落在三种形态上，和 11 文档的三段一一对应**：提示词库（prompts.chat 18.0 万）→ 个人技能（archify 11.2 万、last30days 8.5 万、humanizer 8.2 万）→ 个人 agent（OpenClaw、Hermes、Paperclip、career-ops）✔。
4. **个人技能是 2026 年最典型的形态**：一个人把自己的一个工作流写成一个文件夹，别人一行命令装上就能用。humanizer 的 README 写明"没有终端就把 SKILL.md 里的提示词复制进聊天框"，同一个东西既能当提示词也能当技能 ✔。
5. **use case 的粒度很细、很生活化。** awesome-llm-apps 的目录里有"找出你放弃的副业项目并告诉你为什么死掉"、"把智能电视的广告首页换成自己的照片"、"模拟真实读者读你的草稿"、"分手恢复 agent" ✔。
6. **中文圈已有一批同类型仓库**：个人 agent 有 CowAgent（4.8 万）、WeClone（1.8 万，用聊天记录做"像你"的分身）、OpenBiliClaw（0.4 万，跨 14 个平台替你找内容）；个人技能有归藏的 PPT 技能（3.1 万）；教你动手的有 easy-vibe（2.1 万）和鱼皮 ai-guide（2.3 万）✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 什么算"解决自己的问题" | 仓库的核心用途是让**个人**把自己的具体问题交给 AI。收三类：use case 合集、个人技能、个人 agent |
| 排除什么 | 让编程 agent 写代码写得更好的技能（superpowers 33.9 万、ponytail 21.6 万、gstack 14.5 万、taste-skill 13.1 万，见 11 文档）；通用自动化平台 n8n（21.5 万，fair-code 许可）✔ |
| 怎么排 | 按星数。星数是关注度，不是质量或适用性 |
| 方法 | GitHub 搜索约 25 组（关键词 + topic），候选逐一取星数，读了 20 个仓库的 README 开头 |

## 3. Top 10 仓库（按星数）

| # | 仓库 | Stars | 形态 | 解决什么问题 |
|---|---|---|---|---|
| 1 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,382 | 个人 agent 平台 | README 第一句是 "Your assistant, on your devices, in your chats"：跑在自己设备上、接进聊天软件的个人助手，用 skills 扩展 ✔ |
| 2 | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 274,013 | 个人 agent | 自带学习回路：从经验里生成技能、在使用中改进；可用任意模型或自有端点；有中文 README ✔ |
| 3 | [f/prompts.chat](https://github.com/f/prompts.chat) | 180,253 | 提示词合集 | 原 Awesome ChatGPT Prompts。社区投稿、按场景发现和收藏提示词，可自托管 ✔ |
| 4 | [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 148,409 | 应用合集 | 100+ 个可运行的 agent、技能和 RAG 应用，逐个测过，Apache-2.0 ✔ |
| 5 | [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 122,758 | agent 管理应用 | README 第一句是 "the app people use to manage AI agents for work"：在一个应用里管多个替自己干活的 agent ✔ |
| 6 | [tt-a1i/archify](https://github.com/tt-a1i/archify) | 111,958 | 个人技能 | 把一个想法、计划或代码库变成交互式架构图或一页纸答案，10 种图型；有在线演示和场景指南 ✔ |
| 7 | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | 89,250 | 专用 agent | 开源求职 agent：汇总谁在招人，给每个职位打分；README 有简体中文版 ✔ |
| 8 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 85,459 | 个人技能 | 口号是 "searches people, not editors"：跨 Reddit、X、YouTube、TikTok、HN 等 15+ 来源查近 30 天的真实讨论；README 有简体中文版 ✔ |
| 9 | [blader/humanizer](https://github.com/blader/humanizer) | 81,929 | 个人技能 | 去掉文字里的"AI 味"，让你写的东西像你自己；没终端时可直接当提示词用 ✔ |
| 10 | [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 81,830 | 技能索引 | Claude Skills 的精选索引，相当于技能层的 use case 目录 ✔ |

## 4. "AI 能做什么" × 三种形态

同一件事，可以只用一句提示词，也可以封装成技能，或交给 agent 自动执行。下表按场景列出已核实的例子。

| 场景 | 提示词 | 技能 | Agent | 现成应用 |
|---|---|---|---|---|
| 找资料、做调研 | — | last30days 8.5 万 | OpenBiliClaw 0.4 万（中文） | [khoj](https://github.com/khoj-ai/khoj) 3.8 万 |
| 写作与表达 | humanizer 的 SKILL.md 可直接贴进聊天框 | humanizer 8.2 万 | — | — |
| 做演示与图示 | — | archify 11.2 万；[guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) 3.1 万（中文） | — | — |
| 个人知识管理 | — | [claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) 1.7 万；[book-to-skill](https://github.com/virgiliojr94/book-to-skill) 4.1 万 | — | khoj 3.8 万；[karakeep](https://github.com/karakeep-app/karakeep) 3.1 万；[思源笔记](https://github.com/siyuan-note/siyuan) 4.8 万；[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) 6.9 万 |
| 个人事务自动化 | — | — | OpenClaw 39.6 万；Hermes 27.4 万；Paperclip 12.3 万；[CowAgent](https://github.com/zhayujie/CowAgent) 4.8 万（中文）；[nanobot](https://github.com/HKUDS/nanobot) 5.1 万 | — |
| 求职 | — | — | career-ops 8.9 万 | — |
| 科研 | — | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 6.1 万 | — | — |
| 生活管理与数字分身 | — | — | [LifeOS](https://github.com/danielmiessler/LifeOS) 2.1 万；[WeClone](https://github.com/xming521/WeClone) 1.8 万（中文） | — |
| 自己动手做一个 | — | — | — | 教程：[easy-vibe](https://github.com/datawhalechina/easy-vibe) 2.1 万、[vibe-vibe](https://github.com/datawhalechina/vibe-vibe) 0.6 万、[ai-guide](https://github.com/liyupi/ai-guide) 2.3 万 |

"—" 表示本次没有核实到对应的例子，不代表不存在。

## 5. 按场景的扩展清单

| 仓库 | Stars | 一句话 |
|---|---|---|
| Mintplex-Labs/anything-llm | 69,363 | 本地优先的个人 agent 应用，口号是 "Stop renting your intelligence" |
| K-Dense-AI/scientific-agent-skills | 60,881 | 面向科研人员的 177 个技能 |
| HKUDS/nanobot | 50,847 | 轻量个人 agent，跑在终端、Telegram、Discord、微信等平台上 |
| zhayujie/CowAgent | 48,398 | 开源个人 AI 助手，前身是 chatgpt-on-wechat（GitHub API 重定向可证）；多模型 |
| siyuan-note/siyuan | 47,737 | 自托管知识工作空间，"让人与智能体在此协作" |
| virgiliojr94/book-to-skill | 40,533 | 把书和文档变成可按需调用的技能 |
| khoj-ai/khoj | 38,477 | "你的 AI 第二大脑"，可自托管，回答来自网络和你自己的文档 |
| op7418/guizang-ppt-skill | 31,464 | 归藏从自己线下分享的工作流里沉淀出来的网页 PPT 技能 |
| karakeep-app/karakeep | 31,304 | "什么都收藏"的书签应用，AI 自动打标签 |
| liyupi/ai-guide | 23,016 | 程序员鱼皮的 Vibe Coding 零基础教程，含 OpenClaw 保姆级教程 |
| datawhalechina/easy-vibe | 20,690 | Vibe Coding 实战教程，从零到产品上线，10 种语言 |
| danielmiessler/LifeOS | 20,983 | Daniel Miessler 的 "AI-powered Life Operating System" |
| xming521/WeClone | 18,487 | "让分身更像你"：用聊天记录训练个人数字分身 |
| AgriciDaniel/claude-obsidian | 17,199 | 个人开发者为自己的知识管理做的第二大脑：15 个技能 + 3 个 agent，基于 Karpathy 的 LLM Wiki 模式，支持 ZCode |
| Arindam200/awesome-ai-apps | 17,326 | 155 个可运行的 LLM 应用和 agent |
| whiteguo233/OpenBiliClaw | 3,944 | 你的全网内容推荐 agent，跨 B 站、小红书、抖音、YouTube 等 14 个平台，支持 DeepSeek |

## 6. 对课程的含义（判断，不是事实）

1. **"解决自己的问题"可以当三段课程的作业主线**，三个真实仓库正好构成台阶：从 prompts.chat 找一句能解决自己问题的提示词 → 把它整理成 humanizer 那样的技能文件夹 → 接进 OpenClaw 或 Hermes 让它自动执行。
2. **awesome-llm-apps 可以当选题池**：里面每个应用都是某个人"自己的问题"，粒度小、说明清楚、能直接跑。
3. **低龄学员适合停在技能段以前。** 个人 agent 要常驻设备、连接消息平台、拥有文件和命令权限（OpenClaw "on your devices"、Hermes 的安装脚本是直接装到本机或服务器），与 08、09 文档里"小学阶段禁止学生独自使用开放式内容生成功能"的边界有冲突。

## 7. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 星数不等于可用 | OpenClaw、Hermes 都需要常驻设备和模型 API。本次没有安装运行任何一个仓库 |
| 个人维护，持续性无保证 | last30days、humanizer 近期仍在更新（2026-12-18、12-13）✔；guizang-ppt-skill 最后推送是 2026-10-30 ✔ |
| "自己的问题"不能直接复制 | 技能的价值来自作者自己的流程，拿来用之前必须改 |
| 可迁移性依赖宿主 | agentskills.io 说技能可跨客户端复用 ✔；在不同宿主上的实际表现差异未验证 `?` |
| 敏感数据 | "数字分身"和"生活管理"类要吃个人聊天记录和日程；各仓库的数据处理方式本次未读 `?` |
| 合集更新极快 | awesome-llm-apps 的目录条目引用的是当前一代模型，说明它在持续重写；条目的质量没有逐个验证 |

## 8. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 模型接入 | 多数个人 agent 默认接海外模型。CowAgent 描述写明多模型 ✔；OpenBiliClaw 写明支持 DeepSeek ✔；Hermes 写明可用任意模型或自有端点 ✔ |
| 微信生态 | CowAgent 前身是 chatgpt-on-wechat，README 放了微信群入口 ✔；nanobot 支持微信 ✔ |
| 中文仓库 | 见 §5：CowAgent、OpenBiliClaw、WeClone、guizang-ppt-skill、easy-vibe、vibe-vibe、ai-guide |
| 合规 | 个人 agent 接入微信等平台是否触及平台规则、是否属于需要备案的生成式 AI 服务，本次未核实 `?`。未成年人使用边界见 08、09 文档 |
| 与 01 文档的衔接 | 01 文档已记录 OpenMAIC 的技能包可被 OpenClaw 调用；AI 教育类项目正以"技能包"形态挂到这些个人 agent 上 |

## 9. 未能核实的部分

- 没有安装运行任何一个仓库，"解决什么问题"以仓库描述和 README 开头为准。
- 榜单口径是主笔的判断。如果把"让编程 agent 写代码更好"的技能也算进来，ponytail、gstack、taste-skill 会进前十，榜单会更接近 11 文档的素材库。
- "solve your own problem" 这个提法的出处只见到检索摘要（Peter Yang 的 LinkedIn 帖子、S Anand 的 "AI Advice" 等）○，没有打开原文。
- topic 为 personal-ai 的仓库里，tinyhumansai/openhuman（43,219 星）星数进得了扩展清单，但没读 README，未列入。
- GitHub 搜索对长查询不敏感，可能有漏网的仓库。
