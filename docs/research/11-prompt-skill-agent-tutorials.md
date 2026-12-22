# 11 · 从 Prompt 到 Skill 到 Agent：教程与开源资源盘点

> 调研日：2026-12-17。星数经 GitHub 仓库 API 逐个核对；网站入口逐个发 HTTP 请求打开核对。
> 证据标注：`✔` 主笔直接读到（GitHub API、README、页面全文或页面标题）；`○` 抓取工具转述的页面内容或检索摘要，未逐字复核；`?` 未核实或没找到。
> 相关：[GitHub 榜单](./01-github-top-repos.md) · [Agent 与探索式学习](./05-agents-exploratory-learning.md) · [解决自己的问题](./12-solve-own-problem-usecases.md)

## 1. 结论先行

1. **没有一份资源把 Prompt → Skill → Agent 三段讲全，Skill 是最薄的一段。** 系统教 Agent Skills 的只有五处：Anthropic Academy 的 Introduction to Agent Skills ○、DeepLearning.AI 与 Anthropic 合办的 Agent Skills with Anthropic ○、agentskills.io 开放标准文档 ✔、Claude / OpenAI / Google 三家官方文档 ○，以及 AI Engineering from Scratch 的 Phase 13 ✔。
2. **想要一条完整的路径，首选 Anthropic Academy（免费）和 DeepLearning.AI。** 前者从 API 与提示工程一路排到 skills、subagents、MCP；后者用约 2 小时把 skills 接到 Claude API、Claude Code 和 Agent SDK 上。
3. **GitHub 教程类仓库前十名里，只有 1 个把 Skills 单列成课**：rohitg00/ai-engineering-from-scratch（Phase 13 第 22、24、25 课）✔。中文体量最大的 hello-agents（9.0 万星）共 16 章，没有独立的 Skill 章 ✔。
4. **Skill 阶段的高星仓库几乎都是素材库，不是教程**：superpowers 33.9 万、ECC 32.4 万、anthropics/skills 20.9 万 ✔。适合读源码、当案例，不能当课程。
5. **四处流行说法与事实不符**（§10）：Hugging Face Agents Course 没有 Agent Skills 单元 ✔；anthropics/courses 已于 2026-08-28 归档 ✔；Lilian Weng 没有 2025 年那篇 "Agents" ✔；Chip Huyen 文章的常用地址是错的 ✔。
6. **Skill 阶段没有查到成体系的中文教程** `?`。中文学习者可用的组合是：Prompt 段用 llm-cookbook 和 hello-agents 第 3、9 章，Skill 段用英文官方文档，Agent 段用 hello-agents 和微软两门课的中文版。

## 2. 口径

| 项 | 说明 |
|---|---|
| "Skill" 指什么 | Agent Skills 开放标准：一个带 `SKILL.md` 的文件夹，agent 按需加载 ✔。不是泛指"技能" |
| 网站怎么排 | 官方权威度 × 路径覆盖 × 更新活跃度 × 免费程度。没有公开流量数据，排序是主笔的判断 |
| 仓库怎么选 | 只收教程、课程、规范类仓库，按星数排。素材库另列（§6） |
| P / S / A | P = Prompt，S = Skill，A = Agent |
| 方法 | GitHub 搜索约 20 组；候选逐一用仓库 API 取星数和归档状态；读了 12 个仓库的 README 目录；网站入口约 160 个 URL（去重前）逐个请求 |

## 3. Top 20 网站

| # | 网站 | 覆盖 | 要点 | 核实 |
|---|---|---|---|---|
| 1 | [Anthropic Academy](https://anthropic.skilljar.com/) | P→S→A | 免费官方课：Introduction to Agent Skills（6 模块）、Introduction to subagents、Claude Code 101、Claude Platform 101、Building with the Claude API、MCP 两门 | ✔ 5 个课程页标题；○ 课程模块 |
| 2 | [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) | P→S→A | [Agent Skills with Anthropic](https://www.deeplearning.ai/courses/agent-skills-with-anthropic)（2 小时 19 分，2026-07-17 更新，Elie Schoppik 主讲）、AI Prompting for Everyone、Context Engineering、Agentic AI、Agent Harness Engineering；视频免费，测验和证书要 Pro | ✔ 7 个课程页标题；○ 时长与模块 |
| 3 | [agentskills.io](https://agentskills.io/) | S | Agent Skills 开放标准（LF Projects 托管）：Specification、Quickstart、Best practices、Optimizing descriptions、Evaluating skills、Using scripts；Claude Code、Codex、Gemini CLI、Copilot、Cursor 等通用 | ✔ 页面全文 |
| 4 | [Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) · [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | P、S | 提示工程指南，加 Skills 的 overview、quickstart、best-practices | ○ 仅见检索摘要（国内直连被区域限制，见 §9） |
| 5 | [Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents) | P→A | Building effective agents、[Writing effective tools](https://www.anthropic.com/engineering/writing-tools-for-agents)、[Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)、[Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)；另有 [Skills 完整指南 PDF](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) | ✔ 4 篇标题；PDF 可下载，正文未读 |
| 6 | [Generative AI for Beginners](https://microsoft.github.io/generative-ai-for-beginners/)（Microsoft） | P→A | 21 课；第 4–5 课提示工程、第 11 课 function calling、第 17 课构建 agents；有 zh-CN | ✔ README 课文目录 + 课程站 |
| 7 | [AI Agents for Beginners](https://microsoft.github.io/ai-agents-for-beginners/)（Microsoft） | A | 18 课；设计模式、上下文工程、MCP/A2A、记忆、生产化；有 zh-CN；Learn 有[配套视频课](https://learn.microsoft.com/en-us/shows/ai-agents-for-beginners) | ✔ README 课文目录 + 课程站 |
| 8 | [OpenAI Developers Docs](https://developers.openai.com/api/docs/guides/tools-skills) | P→S→A | Prompt engineering、Agents、Skills、[Codex skills](https://developers.openai.com/codex/skills/)；[A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) | ○ 页面仅见检索摘要；✔ PDF 可下载 |
| 9 | [OpenAI Cookbook](https://cookbook.openai.com) · [Agents SDK](https://openai.github.io/openai-agents-python/) | A | 可运行示例，含[多 agent 编排](https://openai.github.io/openai-agents-python/multi_agent/) | ✔ SDK 文档页；Cookbook 入口拒绝脚本访问 |
| 10 | Google [ADK Tutorials](https://google.github.io/adk-docs/tutorials/) · [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/) | S、A | ADK 官方教程；Kaggle [5-Day AI Agents Intensive](https://www.kaggle.com/learn-guide/5-day-agents) 免费训练营 | ✔ 两个页面标题；训练营 ○ |
| 11 | [Hugging Face Agents Course](https://huggingface.co/learn/agents-course) | A | 免费、可拿证书、有 zh-CN；Unit 0–4 加 3 个 bonus 单元；没有 Skill 单元 | ✔ 页面全文 |
| 12 | [Claude Code Docs – Skills](https://code.claude.com/docs/en/skills) | S | 使用面最广的 skills 宿主文档；配合 [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices) | ✔ 页面标题 |
| 13 | [LangChain Academy](https://academy.langchain.com/) | A | Introduction to LangGraph、[Introduction to Deep Agents](https://academy.langchain.com/courses/foundation-introduction-to-deepagents)、Building and Deploying Managed Agents | ✔ 4 个课程链接 |
| 14 | [Prompt Engineering Guide](https://www.promptingguide.ai/) | P→A | 从提示工程、上下文工程延伸到 [Agents](https://www.promptingguide.ai/agents) 栏目 | ✔ 两个页面标题 + README |
| 15 | [roadmap.sh – Prompt & Context Engineering](https://roadmap.sh/prompt-engineering) | P→A | 路线图形式，另有 [AI Engineer Roadmap](https://roadmap.sh/ai-engineer)；可直接拿来做课程大纲 | ✔ 两个页面标题 |
| 16 | [AI Engineering from Scratch](https://aiengineeringfromscratch.com) | P→S→A | 20 个阶段；Phase 11 LLM 工程、Phase 13 工具与协议（含 skills）、Phase 14 Agent 工程（50 课） | ✔ 站点标题 + 仓库目录 |
| 17 | [Lil'Log（Lilian Weng）](https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/) | P、A | [Prompt Engineering](https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/) 与 [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) 两篇长文 | ✔ 页面标题，正文未读 |
| 18 | [Chip Huyen – Agents](https://huyenchip.com/2025/01/07/agents.html) | A | 规划、工具、记忆与失败模式 | ✔ 页面标题，正文未读 |
| 19 | [Addy Osmani – Agent Skills](https://addyosmani.com/blog/agent-skills) | S | 2026-05-03 发表；20 个 skills 覆盖六个阶段，主张 "workflows over reference" | ○ 抓取转述 |
| 20 | [Datawhale《从零开始构建智能体》](https://datawhalechina.github.io/hello-agents/) | 中文 P→A | 16 章；第 9 章上下文工程、第 10 章通信协议；无独立 Skill 章 | ✔ 站点 + 仓库目录 |

## 4. Top 10 GitHub 仓库（教程 / 课程 / 规范类，按星数）

| # | 仓库 | Stars | 覆盖 | 要点 |
|---|---|---|---|---|
| 1 | [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 125,562 | P→A | 同网站 #6；21 课里用 3 课完成"提示 → function calling → agents" |
| 2 | [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) | 90,118 | 中文 P→A | 同网站 #20；中文体量最大的智能体教程 |
| 3 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85,776 | P→A | 路线图加 Colab notebook；2026-02 后未更新 |
| 4 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 83,442 | P→S→A | 唯一把 Skills 单列成课的大课程：Phase 13 第 22 课 skills 与 agent SDK、第 24 课 skill 发现与渐进披露、第 25 课 skill 调用与路由；有[社区中文翻译版](https://github.com/fancyboi999/ai-engineering-from-scratch-zh)（1,414 星） |
| 5 | [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 83,386 | A | 同网站 #7 |
| 6 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 80,873 | P→A | 同网站 #14；仓库描述已扩展为"prompt engineering, context engineering, RAG, and AI Agents" |
| 7 | [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) | 40,778 | P | Anthropic 交互式提示工程教程；独立于已归档的 anthropics/courses，2026-12-15 仍在更新 |
| 8 | [huggingface/agents-course](https://github.com/huggingface/agents-course) | 36,622 | A | 同网站 #11 |
| 9 | [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28,212 | S | 同网站 #3 的规范与文档源码（specification、skill-creation 五篇、client-implementation） |
| 10 | [NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents) | 25,282 | A | 50+ 个 notebook；同作者 [Prompt_Engineering](https://github.com/NirDiamant/Prompt_Engineering)（7,957 星，22 个技巧）和 [agents-towards-production](https://github.com/NirDiamant/agents-towards-production)（22,087 星）可接成三部曲 |

## 5. 分阶段读法

| 阶段 | 首选 | 备选 | 中文 |
|---|---|---|---|
| Prompt | [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)；微软 GenAI 课第 4–5 课 | Prompt Engineering Guide；NirDiamant/Prompt_Engineering | [llm-cookbook](https://github.com/datawhalechina/llm-cookbook)（2.5 万星，吴恩达课程中文版，含提示工程 ○）；hello-agents 第 3 章 LLM 基础、第 9 章上下文工程；[LangGPT](https://github.com/langgptai/LangGPT)（1.3 万星，结构化提示词框架） |
| Skill | agentskills.io（规范 + 创作者五篇指南）；anthropics/skills 里的 skill-creator；两门官方 skills 课 | Claude Code Skills 文档；Addy Osmani 的文章 | 没有查到成体系的教程 `?` |
| Agent | 微软 AI Agents for Beginners；HF Agents Course；NirDiamant 三部曲 | LangChain Academy；[12-factor-agents](https://github.com/humanlayer/12-factor-agents)（27,734 星）；[PocketFlow](https://github.com/The-Pocket/PocketFlow)（11,428 星） | hello-agents；[deepagents-in-action](https://github.com/datawhalechina/deepagents-in-action)（3,102 星） |
| 把三段串起来 | Anthropic Engineering 四篇文章；AI Engineering from Scratch Phase 11 → 13 → 14 | roadmap.sh 路线图 | — |

## 6. Skill 阶段的高星素材库（不是教程）

| 仓库 | Stars | 性质 |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 339,429 | 一套可组合的 skills 加初始指令，构成完整的软件开发方法论 |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 324,114 | 原 everything-claude-code；现为 "agent harness performance optimization system" |
| [anthropics/skills](https://github.com/anthropics/skills) | 208,892 | Anthropic 官方 skills：docx / pptx / xlsx / pdf、mcp-builder、skill-creator 等 21 个，带规范文件 |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 约 14.8 万 | 100+ 个 agent、skills、RAG 应用（另见 [12 文档](./12-solve-own-problem-usecases.md)） |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 125,388 | Addy Osmani 的 20 个工程 skills，六阶段 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 81,789 | Claude Skills 精选索引 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 43,995 | `npx skills` 安装工具与 [skills.sh](https://skills.sh/) 目录 |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,202 | Copilot 的 instructions、agents、skills 社区集 |

## 7. 备选

- **其他教程仓库**：[anthropics/courses](https://github.com/anthropics/courses)（23,787 星，已归档）、[microsoft/mcp-for-beginners](https://github.com/microsoft/mcp-for-beginners)（17,888 星）、[muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)（18,536 星）、[coleam00/context-engineering-intro](https://github.com/coleam00/context-engineering-intro)（13,936 星）、[FlorianBruniaux/claude-code-ultimate-guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide)（7,724 星）、[langchain-ai/langchain-academy](https://github.com/langchain-ai/langchain-academy)（3,088 星）。
- **补充网站**：[Claude Academy](https://academy.claude.com)（Anthropic 的 AI Fluency 通识中心，偏非技术人群 ○）、[Learn Prompting](https://learnprompting.org/)（免费开源提示工程教程，有 Agents 章节，无 skills ○）、[AI Builder Club 对 Anthropic 300+ skills 的拆解](https://www.aibuilderclub.com/blog/agent-skills-best-practices-guide)、[GitHub Copilot Agent Skills 文档](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)、[VS Code Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)。
- **中文长文**：腾讯云[《零基础指南：从 Prompt 到上下文工程构建 AI Agent》](https://cloud.tencent.com/developer/article/2586420)、JavaGuide[《AI 核心概念总览》](https://javaguide.cn/ai/ai-core-concepts.html)（两者都只确认了页面存在，正文未读）。

## 8. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 标准很新，课程没跟上 | agentskills.io 首页最后修改于 2026-08-09 ✔，规范由 Anthropic 发起、现归 LF Projects ✔。HF、LangChain 的课都按各自框架设计，不讲 SKILL.md |
| 官方文档地址频繁迁移 | Anthropic 文档从 docs.anthropic.com 迁到 docs.claude.com 再到 platform.claude.com，Claude Code 文档独立到 code.claude.com。后者 ✔ 页面存在；迁移过程 ○ 来自检索摘要 |
| 交互式教程绑定了旧模型 | anthropics/courses 的 README 写明"为控制学员成本优先用最低价模型 Claude 3 Haiku" ✔，归档后不再更新 |
| "会写"和"写得好"之间差评测 | agentskills.io 有 Evaluating skills 专页 ✔；两门官方 skills 课的模块里都没有评测（Anthropic Academy 6 个模块 ○、DeepLearning.AI 12 课 ○） |
| 榜单混用会误导 | 教程类和素材库的星数差一个量级（教程第一 12.6 万，素材库第一 33.9 万）。按星数直接选"教程"会选到工具 |

## 9. 中国特殊情况

| 事项 | 说明 |
|---|---|
| Claude 官方文档需要代理 | platform.claude.com 从本机网络直连返回 "App unavailable in region" ✔ |
| 部分站点拒绝脚本访问 | developers.openai.com、cookbook.openai.com 对脚本请求返回 403 ✔；Kaggle 有人机验证 ✔；浏览器能否正常打开未验证 `?` |
| 成体系的中文课程 | hello-agents 9.0 万星（16 章，无 Skill 章）✔；llm-cookbook 2.5 万 ✔；LangGPT 1.3 万 ✔ |
| 中文路线图与索引 | [datawhalechina/Agent-Learning-Hub](https://github.com/datawhalechina/Agent-Learning-Hub) 10,128 星 ✔；[awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 9,295 星（繁中 / 简中 / 英文三语）✔；[awesome-claude-code-skills](https://github.com/helloianneo/awesome-claude-code-skills) 544 星（按场景分类）✔ |
| 英文课的中文翻译 | 微软两门课都有 zh-CN 目录 ✔；HF Agents Course 有 zh-CN ✔；ai-engineering-from-scratch 有社区中文翻译版 1,414 星 ✔（站点 aieng-zh.cn 未打开 `?`） |
| 国产工具对 Agent Skills 标准的支持 | agentskills.io 的客户端列表里有字节 TRAE、Deep Code（DeepSeek 系）、OpenClaw ✔ |
| 国产模型跑交互式教程 | 已归档的 anthropics/courses 默认 Claude 3 Haiku ✔；换成国产模型需要自己改基座，仓库不提供 |

## 10. 对流行说法的更正

| 说法 | 核实结果 |
|---|---|
| "Hugging Face Agents Course 有 Agent Skills 单元"（检索工具给出的背景知识） | 没有。课程是 Unit 0–4 加 3 个 bonus 单元，主目录里没有 skills ✔ |
| "Lilian Weng 2025 年写过一篇 Agents"（凭记忆） | 查无此文，该地址 404。博客里相关的是 2023 年的 Prompt Engineering 和 LLM Powered Autonomous Agents ✔ |
| "Chip Huyen 的文章在 huyenchip.com/2025-01-07/ai-agents.html"（凭记忆） | 地址是 huyenchip.com/2025/01/07/agents.html ✔ |
| "anthropics/courses 是 Anthropic 官方课程仓库" | 是，但 2026-08-28 已归档。内容是 API 基础 → 提示工程 → 提示评估 → tool use，没有 skills ✔ |
| "everything-claude-code / anthropic-cookbook / google/adk-samples" | 已分别更名为 affaan-m/ECC、claude-cookbooks、adk-recipes ✔ |
| "微软 AI Agents for Beginners 在 Microsoft Learn 有学习路径" | Learn 上的两个路径地址都 404；Learn 托管的是配套视频课，18 课正文在 GitHub Pages ✔ |
| "waytoagentic（李钧铸的 Agent 路线图）" | GitHub 与网页检索都没找到该仓库，可能已改名或下线 `?` |

## 11. 未能核实的部分

- `developers.openai.com` 和 `cookbook.openai.com` 拒绝脚本抓取，Kaggle 有人机验证：这些页面只确认了它们出现在检索结果里，没读到正文。
- `12factor.ai`、`learn.chatgpt.com`、`dev.to` 从本机访问超时；12-Factor Agents 可直接看 GitHub 仓库。
- 两门官方 skills 课、Addy Osmani 的文章、Claude Academy、Learn Prompting：内容来自抓取工具的转述，不是逐字原文。
- 腾讯云长文、JavaGuide 文章、Anthropic 的 Skills 指南 PDF、Lilian Weng 和 Chip Huyen 的文章：只确认页面或文件存在，正文都没读。
- 网站排序是主笔的判断，没有流量或引用数据支撑。
