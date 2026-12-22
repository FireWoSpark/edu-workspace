# 24 · Prompt 与 Skill 的管理、调试、评分：完整方案设计

> 调研日：2026-12-20。星数、许可、推送时间经 GitHub 仓库 API 逐个核对（本文点名的 28 个仓库）；Skill 规范与评测方法读的是 `agentskills/agentskills` 源码原文；promptfoo 读的是仓库里的示例配置；Claude Code 无头模式的四个要点读了官方文档原文。没有运行任何评测工具，没有部署任何项目。
> 证据标注：`✔` 主笔直接读到原文（GitHub API 返回的文件、官方文档）；`○` 抓取工具转述的页面内容，未逐字复核；`?` 未核实或没找到。权重、阈值、排期都是判断，出现处标了"判断"。
> 相关：[Prompt→Skill→Agent 教程盘点](./11-prompt-skill-agent-tutorials.md) · [热门作品与高复用 Prompt](./18-model-hot-works-and-prompts.md) · [Skill / Plugin 市场](./13-problem-first-usecases.md) · [UI 设计 Skill](./16-ui-design-skills-and-style-resources.md) · [技术栈](./02-tech-stack.md)
> 本文回应的是一份"Prompt 聚合网站落地实施手册"（下称原手册）：保留它的四关漏斗和静态站思路，把范围扩到 Skill，并把它引用的事实逐条核对（§3）。资源清单的表格版在 [资源清单.xlsx](./data/prompt-skill-hub/资源清单.xlsx)。帮助创建 Skill 的界面工具见 [25 文档](./25-skill-creation-ui-tools.md)。

## 1. 结论先行

1. **原手册只覆盖了 Prompt 一半，引用的事实有 12 处不符或已过时**（§3）。最要紧的三处：它推荐的 `langwatch/prompt-studio` 不存在；prompt-optimizer 的许可是 AGPL-3.0，不能随手并入代码；它说"只借鉴 UI"的 promptfoo 和 Langfuse，现在都已支持 Skill 的评测或管理。
2. **Prompt 和 Skill 放进同一个库，但不能用同一把尺评分。** Prompt 的评测单位是一次模型调用；Skill 的评测单位是一次带工具的 agent 运行，多出四类失败（§4）。所以 Skill 的分必须对着"不装它"的基线来算，这也是 Skill 规范官方评测指南的核心模式 ✔。
3. **不要从零造：复用引擎，自建胶水和门面。** 评分引擎用 promptfoo（MIT，官方示例已有 `skill-used` 断言和两个 Skill 版本的对比）✔；Skill 的规范校验和安全扫描用 NVIDIA/SkillEvaluator（Apache-2.0，三层结构）✔；评测用例的格式直接用 agentskills.io 的 `evals/evals.json` ✔。自己写的只有三块：多源采集与归一化、统一数据模型、展示和调试用的工作台。
4. **存储用"Git 仓库为真相、SQLite 为索引、静态 JSON 为出口"**，不上 Postgres 和 ClickHouse。版本靠 Git，检索靠 SQLite，公开展示零服务器。等到确实需要多人协作或线上追踪，再接 Langfuse。
5. **评分分两层：安全和许可是闸门，不过就不上架；质量是 0–100 的记分卡，分项可见。** Prompt 是格式 30、语义 50、稳健 20；Skill 是规范 15、触发 25、效果 40、开销 10、可复现 10（权重是判断，§8 §9）。Prompt 的耗时和 token 只展示不计分。
6. **Skill 调试的本质，是把一次无头运行变成一条可读的时间线**：读没读 `SKILL.md`、调了哪些脚本、退出码、产物、token，再叠加"装与不装、v1 与 v2、模型 A 与 B"三种对照（§10）。
7. **安全底线：第三方 Skill 带可执行脚本，不在日常环境里直接跑。** 一律进一次性沙盒目录，只放 Skill 文件夹本身。Claude Code 官方文档写明：不加 `--bare` 时，`claude -p` 会执行项目 `.claude/settings.json` 里的钩子、连接 `.mcp.json` 里的 MCP，哪怕那是一个从没信任过的目录 ✔。
8. **分六期，前两期不写前端**（§13）：先打通采集与归一化，再让 Prompt 评出第一批分，然后做 Skill 的静态校验和触发评测，第 4 期才做调试工作台。

## 2. 口径

| 项 | 说明 |
|---|---|
| Prompt | 一段可复用的模板文本加变量，直接发给模型 |
| Skill | Agent Skills 开放标准里的技能：一个文件夹，必须有带 YAML frontmatter 的 `SKILL.md`，可选 `scripts/`、`references/`、`assets/` ✔ |
| 管理 | 存放、版本、分类、检索、许可、生命周期 |
| 调试 | 给定输入跑一次，看到中间过程，定位错在哪一步；换版本、换模型做对照 |
| 评分 | 闸门（过不过）加记分卡（多少分）。每个分数都要能追到一次具体运行和一条具体证据 |
| 条目 | 库里的一个对象，`kind` 取 `prompt` 或 `skill`，两者共用一套元数据 |
| harness | 加载并执行 Skill 的 agent 宿主，例如 Claude Code、Codex、OpenCode |
| 方法 | 仓库数字走 `gh api`；规范与评测指南读源码仓库；promptfoo 读示例配置。原计划的两个后台调研子代理因账号额度上限失败、没有产出，本文全部由主笔直接核对 |

## 3. 对原手册的更正

| 原手册的说法 | 核实结果 |
|---|---|
| prompts.chat"140k+ stars，CC0-1.0" | 180,396 星。双许可：代码 MIT；`prompts.csv`、`PROMPTS.md` 等提示词内容 CC0 1.0 ✔。CSV 表头是 `act,prompt,for_devs,type,contributor`，没有变量列，也没有稳定 ID ✔ |
| fabric"32k+ stars" | 44,979 星，MIT ✔。268 个 pattern，每个是 `data/patterns/<名称>/system.md` ✔ |
| LangGPT"MIT / CC 协议混用" | 仓库 LICENSE 是 Apache-2.0 ✔。`Prompts/` 下是单篇 .md（多为中文标题）✔。2026-09-11 之后没有推送 ✔ |
| Prompt-Engineering-Guide"69k+，社区持续更新" | 80,929 星，MIT ✔。最后一次推送是 2026-03-11，已 9 个月没动 ✔ |
| nano-banana 仓库只提醒"注意图片版权" | 仓库 LICENSE 是 CC BY 4.0，转载必须署名 ✔。主体是一个 32.5 万字节的 README，另有 15 个语言版本 ✔ |
| ai-boost/awesome-prompts"Markdown 清单" | 仓库级许可 GPL-3.0 ✔。`prompts/` 是 377 个单篇 `.txt`，另有 `library/prompts.csv` ✔；`library/` 里带着各来源自己的许可文件（MIT、Apache-2.0）✔ |
| 两个泄露仓库"无商业开源授权" | x1xhlol 的仓库标的是 GPL-3.0，asgeirtj 的标的是 CC0-1.0 ✔。但仓库作者无权给这些文本授权，版权在原厂商。"只做导航"的结论不变 |
| `langwatch/prompt-studio`"本地轻量单机版，SQLite 存储" | 地址 404；langwatch 组织下没有名字含 prompt 的仓库；全站搜索也没有 ✔。不能当作可用工具 |
| prompt-optimizer"纯前端 SPA / 单容器" | 属实：README 自述 pure frontend，可部署到 Vercel、Cloudflare Pages、Docker ✔。但许可是 AGPL-3.0 ✔，不是可以随手并进闭源项目的 MIT 或 Apache |
| lobehub/lobe-chat | 仓库已更名为 lobehub/lobehub（86,788 星）✔ |
| promptfoo 只是"CLI 跑分引擎" | 低估了。官方示例已有 Skill 评测：`skill-used` 断言、两个 Skill 版本的对比、Claude Agent SDK 与 Codex SDK 两种接入 ✔ |
| Langfuse"自身部署较重，仅借鉴 UI" | 部署重量没变；但它从 2026-09 起有了 skill management（数据库迁移记录、README 描述、技能与追踪的关联表）✔，不再只是观测工具 |

## 4. Prompt 和 Skill 差在哪

| 维度 | Prompt | Skill |
|---|---|---|
| 载体 | 一段文本加变量 | 一个文件夹，正文之外常带脚本和参考文件 |
| 怎么执行 | 直接发给模型 | agent 先判断要不要加载，再照着做，可能调工具、跑脚本 |
| 一次评测 | 一次模型调用 | 多轮对话加若干次工具调用，贵一到两个数量级（判断） |
| 结果稳不稳 | 温度设 0 后比较稳 | 明显不稳定；规范指南建议每条触发查询至少跑 3 次 ✔ |
| 失败方式 | 格式不对、跑题、幻觉、拒答 | 以上全部，再加下面四类 |
| 好不好的参照 | 对照它自己写明的要求 | 还要对照"不装它"的结果 |

Skill 多出的四类失败：

1. **触发失败。** agent 启动时只加载每个技能的 `name` 和 `description`，是否加载全看这一段描述 ✔。写窄了该用不用，写宽了不该用乱用。
2. **资源失败。** 正文引用的脚本、参考文件不存在，或者用了绝对路径，换台机器就断。
3. **环境失败。** 脚本依赖没声明、要联网、要系统包；规范里声明这些要求的 `compatibility` 字段上限只有 500 字符 ✔。
4. **体量与安全。** 正文太长挤占上下文；脚本带危险操作；第三方技能的供应链风险。tech-leads-club/agent-skills 的 README 引 Snyk 报告称 13.4% 的市场技能有严重问题（README ✔，报告原文未读）。

## 5. 资源清单

### 5.1 Prompt 数据源

| 仓库 | Stars | 许可（读了仓库里的 LICENSE） | 数据形态 | 最后推送 | 采集方式与风险 |
|---|---|---|---|---|---|
| f/prompts.chat | 180,396 | 代码 MIT；提示词内容 CC0 1.0 ✔ | `prompts.csv`（12.5 MB）✔ | 2026-12-20 | 首选底库，全文入库不用署名；没有 ID 和变量列，要自己生成 |
| danielmiessler/Fabric | 44,979 | MIT ✔ | 268 个 `system.md` ✔ | 2026-12-20 | 做"高效工作流"专栏；抽样里多数 pattern 不含 `ARGUMENTS` 占位符（§7.4） |
| langgptai/LangGPT | 12,801 | Apache-2.0 ✔ | `Prompts/` 单篇 .md ✔ | 2026-09-11 | 中文专区；4 个月没推送，当静态快照收 |
| dair-ai/Prompt-Engineering-Guide | 80,929 | MIT ✔ | Next.js 站点源码 ✔ | 2026-03-11 | 只做教程板块；9 个月没更新 |
| YouMind-OpenLab/awesome-nano-banana-pro-prompts | 14,111 | CC BY 4.0 ✔ | 单个 32.5 万字节 README + 15 个语言版本 ✔ | 2026-11-28 | 必须署名；图片只存外链 |
| ai-boost/awesome-prompts | 9,501 | 仓库 GPL-3.0；`library/` 内各来源另有 MIT、Apache-2.0 ✔ | 377 个单篇 `.txt`；`library/prompts.csv` ✔ | 2026-12-19 | 按来源逐条看许可；GPL 部分只做索引与摘要 |
| x1xhlol/system-prompts-and-models-of-ai-tools | 145,237 | 仓库标 GPL-3.0 ✔ | 采集的商业工具系统提示词 | 2026-10-12 | 版权在原厂商，只做结构与技巧摘要，原文回链 |
| asgeirtj/system_prompts_leaks | 74,935 | 仓库标 CC0-1.0 ✔ | 同上 | 2026-12-20 | 同上 |

### 5.2 Skill 素材库

| 仓库 | Stars | 许可 | 素材形态 | 最后推送 | 用法与风险 |
|---|---|---|---|---|---|
| anthropics/skills | 209,996 | 仓库没有总 LICENSE ✔；许可写在各技能目录里（skill-creator 有 `LICENSE.txt` ✔，其余未逐个核对） | `skills/` 下各技能文件夹，另带 `spec/` 规范文件 ✔ | 2026-12-17 | 官方参考实现；逐个技能读许可 |
| obra/superpowers | 341,019 | MIT ✔ | 可组合的 skills 加初始指令（11 文档） | 2026-12-18 | 素材库；目录结构未逐个看 |
| anthropics/knowledge-work-plugins | 38,474 | Apache-2.0 ✔ | 按职能分目录的插件集（design、engineering、finance、legal、marketing、product-management 等）✔ | 2026-12-18 | 办公场景；按目录拆成单个条目 |
| openai/skills | 30,522 | 没有 LICENSE ✔ | 技能文件夹 | 2026-10-28 | 无许可，只索引不转载 |
| vercel-labs/skills | 44,336 | MIT ✔ | `npx skills` 安装器加 skills.sh 目录（11 文档） | 2026-12-17 | 安装器可借用；目录的数据接口未核对 `?` |
| agentskills/agentskills | 28,278 | Apache-2.0 ✔ | 规范与五篇创作指南的源码 ✔ | 2026-11-04 | 规范、评测方法、触发优化方法的出处 |
| wshobson/agents | 43,965 | MIT ✔ | 面向多种 agent 的 plugins、agents、skills、commands ✔ | 2026-12-14 | 多 harness 技能的样本 |
| davila7/claude-code-templates | 35,136 | MIT ✔ | 开源注册中心加 CLI ✔ | 2026-12-20 | 管理界面的参考 |
| ComposioHQ/awesome-claude-skills | 81,944 | 没有 LICENSE ✔ | 清单（链接索引） | 2026-09-18 | 当"发现来源"用，不当数据源；3 个月没推送 |

另有 affaan-m/ECC（324,114 星）和 addyosmani/agent-skills（125,388 星），数字取自 11 文档（12-17 核对），今天没有重查，许可未核对 `?`。

### 5.3 评测、管理、调试工具

| 项目 | Stars | 许可 | 能做什么 | 在本方案里的位置 |
|---|---|---|---|---|
| promptfoo/promptfoo | 28,643 | MIT ✔ | Prompt 与 agent 的评测引擎；断言覆盖格式、脚本、裁判打分 ○；官方示例含 Skill 评测 ✔ | Prompt 评分、Skill 效果评分的引擎 |
| NVIDIA/SkillEvaluator | 5,057 | Apache-2.0 ✔ | 三层：静态校验与安全扫描、重复检测、真机 agent 评测 ✔ | Skill 的规范校验和安全扫描；真机评测可选 |
| iflytek/skillhub | 5,583 | Apache-2.0 ✔ | 企业内网的自托管 Skill 注册中心：发布、语义化版本、命名空间、评审、REST API、中文文档 ✔ | 将来团队内分发 Skill 时考虑；不做评分 |
| microsoft/SkillOpt | 20,104 | MIT ✔ | 把技能文档当"可训练参数"，只在留出集分数严格提升时接受修改 ✔ | 后期的自动优化选项 |
| langfuse/langfuse | 38,844 | `ee/` 目录单独许可，其余 MIT Expat ✔ | 观测、评测、prompt 与 skill 管理 ✔ | 需要协作和线上追踪时再接 |
| linshenkx/prompt-optimizer | 43,873 | AGPL-3.0 ✔ | 纯前端的 Prompt 优化器，另有 MCP server ✔ | 以独立进程调用，不并入代码 |
| latitude-dev/latitude-llm | 4,776 | MIT ✔ | Prompt 工作台（今天未深入 `?`） | 变量表单与预览的交互参考 |
| Agenta-AI/agenta | 5,004 | GitHub 未识别为标准许可 | 开源 Prompt 与 agent 平台 | 备选，未深入 |
| lobehub/lobehub（原 lobe-chat） | 86,788 | GitHub 未识别为标准许可 | 聊天应用；提示词市场功能今天未核对 `?` | 卡片流界面参考 |
| FrancyJGLisboa/agent-skills-platform | 2,421 | MIT ✔ | 把真实工作流做成带评测、带安全检查的技能包 ✔ | 第 3 期设计评测流程时参考 |
| tech-leads-club/agent-skills | 7,296 | GitHub 未识别为标准许可 | 自称经过验证和加固的技能库 ✔ | 安全检查项的参考 |

## 6. 总体架构与选型

### 6.1 数据流

```
GitHub 上的数据源
   │  sync：锁定 commit，只取需要的目录
   ▼
sources/          上游快照。只读数据，不在这个目录里执行任何命令
   │  normalize：解析 → 统一变量 → 抽元数据 → 去重 → 打标
   ▼
registry/         统一数据模型。每个条目一个文件夹：artifact.yaml + 原文 + evals/
   │  eval：规范校验 → 安全扫描 → promptfoo 跑分 → harness 无头运行
   ▼
runs/             原始结果。按内容哈希缓存；results.json、transcript、timing、grading
   │  score：闸门 + 记分卡
   ▼
index.db          SQLite，本地工作台的检索索引。随时可由 registry/ 和 runs/ 重建
   │  build
   ▼
dist/             静态 JSON 加站点 → Cloudflare Pages / Vercel
```

分两个面：**本地工作台**（管理、调试、跑评测，只在 localhost）和**公开展示**（静态，零服务器）。原手册只有后面这一面。

### 6.2 每个部件复用还是自建

| 部件 | 用什么 | 复用 / 自建 | 依据 |
|---|---|---|---|
| 采集同步 | 自写脚本走 `gh api`，配 `sources.lock.json` | 自建 | [现有 playbook](./playbook-prompt-collection/README.md) 已有同类只读取数脚本可改造 |
| 归一化与去重 | 自写 | 自建 | 各源格式差异大，没有现成工具 |
| Skill 规范校验 | `skillevaluator tier1` | 复用 | 它的第 1 层含 schema、质量、许可、PII 和"Harness Check" ✔ |
| 安全扫描 | SkillEvaluator 接入的 Gitleaks、Bandit、Semgrep、pip-audit | 复用 | README ✔ |
| Prompt 评测 | promptfoo | 复用 | MIT；断言类型齐 ○ |
| Skill 效果评测 | promptfoo 的 Agent SDK 接入加 `skill-used` 断言 | 复用 | 官方示例 ✔ |
| Skill 触发评测 | 自写路由测试，加 harness 观测 | 自建 | 规范指南只给方法，不给工具 |
| Prompt 优化建议 | prompt-optimizer 的 MCP server，独立进程 | 复用（隔离） | AGPL-3.0，不复制其代码进本项目 |
| 存储 | Git + SQLite | 自建（很薄） | §7 |
| 工作台与站点 | Astro + React 岛 + Tailwind + shadcn/ui | 自建 | 内容站默认零 JS，交互局部加载（判断） |
| 协作与追踪（可选） | Langfuse | 复用 | 已有 skill 管理 ✔，触发条件见 §6.3 |

### 6.3 四种搭法对比

| 对比项 | A 只用 promptfoo | B 以 Langfuse 为核心 | C 轻量自建（推荐） | D Skill 注册中心产品 |
|---|---|---|---|---|
| 做法 | promptfooconfig 就是库 | Langfuse 自托管 | Git + SQLite + 两个引擎 + 自建界面 | iflytek/skillhub 一类 |
| 上手成本 | 最低 | 高（多个服务） | 中 | 中（Docker Compose 或 K8s ✔） |
| Prompt 管理 | 弱，只有文件版本 | 强 | 自建，贴合聚合场景 | 无 |
| Skill 管理 | 无 | 有，范围未核对 `?` | 自建 | 强：版本、命名空间、评审 ✔ |
| Prompt 评分 | 强 | 有 | 复用 promptfoo | 无 |
| Skill 评分 | 有示例 ✔ | 未见 `?` | 复用两个引擎 | 无 |
| 调试 | `promptfoo view`，工程视角 | 追踪强 | 自建时间线 | 无 |
| 公开展示 | 另建 | 另建 | 原生静态输出 | 无 |
| 日常运维 | 无 | 重 | 本地零运维加静态托管 | 中 |
| 主要风险 | 归一化、许可、生命周期没人管 | 为 5% 的需求背 100% 的运维 | 胶水代码自己写，估 4–6 周（判断） | 解决的是另一个问题：内网分发 |

### 6.4 推荐

选 C，把 A 的 promptfoo 装进 C 里。B 和 D 等"触发条件"出现再接，不提前上：

- 要多人同时编辑同一个 Prompt，或要看线上用户的真实调用链 → 接 Langfuse。
- 团队内要带评审地分发 Skill → 接 skillhub。

## 7. 管理

### 7.1 统一数据模型

两种条目共用元数据，各自的专有部分分开存。

```yaml
# registry/prompts/<slug>/artifact.yaml
id: prompts-chat-0142-extract-wisdom     # 稳定 ID
kind: prompt
version: 1.2.0                           # 本库内的语义化版本
status: scored                           # new → linted → scored → reviewed → published → archived
source: {repo: f/prompts.chat, path: prompts.csv#142, commit: <sha>, license: CC0-1.0, url: "…"}
title: {zh: 提取智慧, en: Extract Wisdom}
tags: {domain: [learning], task: [summarize], modality: [text], lang: [en]}
template:
  system: "…{{input}}…"
  variables: [{name: input, type: string, required: true, demo: "…"}]
  output: {format: markdown}
content_hash: sha256:…                   # 归一化后正文的哈希：去重与评测缓存都靠它
eval: {tier: T2, cases: evals/cases.yaml, contract: evals/contract.yaml, rubric: evals/rubric.yaml}
score: {gate: {safety: pass, license: pass}, format: 92, semantic: 84, robustness: 78, total: 84.6}
```

```yaml
# registry/skills/<slug>/artifact.yaml
id: skill-anthropics-docx
kind: skill
version: 0.4.0
source: {repo: anthropics/skills, path: skills/docx, commit: <sha>, license: Apache-2.0}
skill:
  spec: {name: docx, description_chars: 412, body_lines: 118, harness_fields: []}
  files: [{path: scripts/unpack.py, kind: script}, {path: references/ooxml.md, kind: reference}]
  requires: {python: ">=3.10", packages: [python-docx], network: false}
  installs_to: {claude-code: .claude/skills/docx, codex: .agents/skills/docx}
eval: {tier: T1, evals: evals/evals.json, eval_origin: synthesized, trigger_queries: evals/eval_queries.json}
score:
  gate: {security: pass, license: pass, secrets: pass}
  spec: 95
  trigger: {precision: 0.9, recall: 0.8, f1: 0.85}
  effectiveness: {with_skill: 0.83, baseline: 0.33, lift: 0.50}
  efficiency: 70
  reliability: 78
  total: 81.2
```

`eval_origin` 取三个值：`upstream`（上游自带）、`authored`（自己写的）、`synthesized`（模型生成的，没经过人工审）。页面上要显示它，因为合成用例只够做初筛（判断）。

### 7.2 生命周期与发布闸门

`new → linted → scored → reviewed → published → archived`；闸门不过的进 `quarantined`，只在内部列表可见。要变成 `published` 必须同时满足：安全与许可闸门通过；总分不低于门槛；评测日期在 90 天内；Skill 的 `eval_origin` 不是 `synthesized`（判断）。

### 7.3 许可策略

| 上游许可 | 怎么处理 | 涉及的来源 |
|---|---|---|
| CC0、MIT、Apache-2.0、BSD | 全文入库，保留来源、作者和许可 | prompts.chat、fabric、LangGPT；anthropics/skills 里逐个核实为宽松许可的技能 |
| CC BY 4.0 | 全文入库，页面显著位置署名并放原链接 | nano-banana |
| GPL-3.0、AGPL-3.0 | 只存标题、摘要、标签和回链（索引模式），不转载正文 | ai-boost 的 GPL 部分 |
| 没有 LICENSE | 索引模式 | openai/skills、各类 awesome 清单 |
| 泄露的系统提示词 | 索引模式，加技巧摘要；版权在原厂商 | 两个泄露仓库 |

"索引模式"是否足够规避风险，上线前要找法律意见（判断）。

### 7.4 归一化规则

原则：**原文永不改写。** 原文存 `raw`，表单和展示用归一化后的变量表。

| 来源 | 原始写法 | 入库后 | 备注 |
|---|---|---|---|
| prompts.chat | `{{变量}}`，变量名里可以带点号和空格 ✔ | `{{变量}}` | CSV 没有变量列，变量只能从正文识别 ✔；含这种写法的行约 190 行 ✔，其中混有 GitHub Actions 的 `${{ … }}` 表达式，不能一律当变量 ✔ |
| fabric | 抽样 30 个 `system.md`，只有 1 个出现 `ARGUMENTS` ✔；"输入由 fabric 的命令行传进去"未核对 `?` | 统一补一个 `{{input}}` | 268 个都按此处理 |
| LangGPT 等单篇 .md | 各有各的结构 | 逐篇识别 | 未逐篇统计 `?` |
| 通用 | `[变量]`、`<变量>`、`${变量}`、`{变量}` | 映射为 `{{变量}}` | 括号里是字母、数字、下划线或中文、长度 1–40 才算变量；带属性或以斜杠开头的尖括号按 HTML 标签处理，不动 |
| Claude Code 技能参数 | `$ARGUMENTS`、`$0`、`$1` ○ | 原样保留 | 只在表单层映射 |

### 7.5 上游同步与版本

- `sources.lock.json` 给每个数据源记下仓库、路径、分支、commit、许可、抓取时间。
- 定时比较默认分支的 HEAD。变了就只取锁定的路径，解压用 `tarfile` 的 `filter='data'`（现有 playbook 的做法）。
- 逐条比对：没变的保留分数；正文变了的升次版本号、让评测缓存失效、重新排队；上游删了的标 `archived_upstream`；新来的进 `new`。
- 评测结果按内容哈希缓存。哈希没变、模型版本没变、评分口径没变，就不重跑。

### 7.6 把采集来的内容当不可信输入

采集来的 Prompt 可能本身带着指令，读它的模型会被带偏。三条规则：打标和翻译用的模型不给任何工具；只允许输出结构化 JSON，输出先过 schema 校验再入库；自动生成的评测用例一律标 `synthesized`。

## 8. 评分：Prompt

### 8.1 四关

沿用原手册的四关，把每关的做法写具体。

| 关 | 回答什么 | 怎么做 | 性质与占比 |
|---|---|---|---|
| 第 0 关 安全与许可 | 会不会害到站 | 关键词和正则，加轻量分类器（promptfoo 有 `moderation`、`classifier` 断言 ○）；按 §7.3 查许可；扫密钥 | 闸门 |
| 第 1 关 格式契约 | 它要求的东西做到了没有 | 先做"契约抽取"（§8.2），再给每条要求配检查器；能用代码的不用模型（`is-json`、`regex`、`javascript`、`python`、`word-count` ○） | 30% |
| 第 2 关 语义质量 | 写得好不好 | 裁判模型按五轴打 1–5 分：指令遵循、准确无幻觉、完整性、结构清晰、可直接使用 | 50% |
| 第 3 关 跨模型稳健 | 换个模型还灵不灵 | 3 个模型家族各跑 3 次 | 20% |

### 8.2 两处改进

1. **先抽契约，再打分。** 用一个便宜模型读 Prompt 原文，把它自己写明的硬要求抽成 `contract.yaml`：输出格式、语种、长度上限、必含的字段或小节、角色限制。后面的检查全部锚在这份契约上。好处是评分有了依据，不再凭裁判的口味；原手册的格式关和语义关都因此更稳。
2. **耗时和 token 不计分，只展示。** 原手册把它们并进 20% 的权重。这两个数主要由模型和输出长度决定，计分会让"短而差"的 Prompt 排到前面（判断）。Skill 相反，开销要计分，理由见 §9.2。

### 8.3 裁判偏差的四道防线

- 锚定契约：裁判评的是"契约里的要求满足了没有"，不是"我觉得好不好"。
- 交换位置：给两个候选分高下时，让裁判判两次，第二次调换顺序。
- 裁判和被评的模型尽量不同家族，降低自我偏好。
- 每个分数都存下裁判模型、评分口径版本、采样次数。口径改了，旧分数标"口径已过期"。

### 8.4 分层评测

| 层 | 对谁跑 | 跑什么 | 花费 |
|---|---|---|---|
| T0 静态 | 全部条目，每次同步 | 长度、变量能否解析、有没有残留占位符、语种、许可、内容哈希去重 | 零 |
| T1 快评 | 通过 T0 的 | 一个便宜模型跑 1 次，一个便宜裁判打 1 次分 | 很低 |
| T2 全评 | Prompt 前 500、Skill 前 100，以及自家条目 | 3 个模型 × 3 次采样，双裁判；Skill 加基线对照 | 中 |
| T3 人工 | 被标记的、要上首页的 | 人看证据 | 人的时间 |

"前 500"按来源仓库的热度、上游星数和站内点击来定（判断）。

### 8.5 分数与展示

`总分 = 0.30 × 格式 + 0.50 × 语义 + 0.20 × 稳健`，三项都是 0–100；闸门不过记 0 分并隔离。
`稳健 = 100 × (0.75 × 契约全过的模型比例 + 0.25 × 三次采样的一致率)`（判断）。

页面顶部的胶囊：各模型的通过徽章、格式准确率、p50 耗时、平均 token、评测日期、被评模型、裁判模型、评分口径版本。没有这些的分数不显示。

## 9. 评分：Skill

### 9.1 六层

| 层 | 回答什么 | 怎么做 | 复用什么 | 占比 |
|---|---|---|---|---|
| L0 规范与体量 | 合不合规，会不会撑爆上下文 | frontmatter 校验：`name` 最长 64、只能小写字母数字和连字符、要等于目录名；`description` 最长 1024 ✔。统计描述和正文的 token，列出脚本与参考文件及各自 token；正文引用的路径是否存在；有没有 harness 专有字段 | SkillEvaluator 第 1 层 ✔ | 15% |
| L0′ 安全与许可 | 会不会害人，能不能转载 | 密钥、危险命令、依赖漏洞、参考文件里的注入模式；`license` 字段与仓库许可是否一致 | 第 1 层的 Gitleaks、Bandit、Semgrep、pip-audit ✔ | 闸门 |
| L1 触发质量 | 该用的时候会不会用，不该用的时候会不会乱用 | 约 20 条查询，正负各 8–10 条，负例要取"近似任务" ✔；每条跑 3 次算触发率 ✔ | agentskills.io 的触发优化指南 ✔ | 25% |
| L2 任务效果 | 装了是不是真的更好 | 每个用例跑"装"和"不装"两次 ✔；断言逐条给 PASS 或 FAIL，并附具体证据 ✔；能用代码判的用代码 ✔ | `evals/evals.json` 格式 ✔；promptfoo `skill-used` 加脚本断言 ✔ | 40% |
| L3 开销 | 值不值 | token、时长、轮数，相对基线的比值 | `timing.json` ✔ | 10% |
| L4 可复现与可移植 | 再跑一次、换个 harness 还行不行 | 三次全过的比例和方差；在 2–3 个 harness 上的通过率 | `benchmark.json` 的均值和标准差 ✔ | 10% |

### 9.2 效果分为什么必须对着基线

同一个任务，不装技能也能做对一半。只看"装了以后对了多少"，会把一个可有可无的技能排到前面。规范指南因此要求每个用例都跑两次 ✔；SkillEvaluator 的第 3 层问的也是"这个技能帮到 agent 了吗" ✔。

开销在这里要计分，而在 Prompt 那里不计：Skill 的 token 是它自己带来的。规范指南的说法是，质量大涨但 token 翻三倍的技能，是另一种取舍 ✔。

### 9.3 评测用例从哪来

- **上游自带**：技能目录里有 `evals/evals.json` 的直接用。格式是 `skill_name` 加一组 `evals`，每条含 `id`、`prompt`、`expected_output`、可选的 `files` 和 `assertions` ✔。
- **自己写**：规范建议从 2–3 个真实用例起步，先不写断言，看完第一轮输出再写 ✔。
- **模型合成**：第三方技能大多没有用例。让模型读 `SKILL.md`，生成 3 个带期望结果和断言的任务、20 条触发查询（负例必须是近似任务）。标 `synthesized`，只用于 T1 初筛；要进 T2，先有人审过（判断）。

每轮评测之后要复核断言本身：有没有"装不装都过"的（不具区分力），有没有"措辞一变就判败"的（太脆）✔。

### 9.4 怎么跑：harness 适配层

每个 harness 写一个适配器，对外是同一个接口：

```ts
interface HarnessAdapter {
  name: string                                   // claude-code、codex、opencode …
  install(skillDir: string, sandbox: string): Promise<void>   // 放进该 harness 认的目录
  run(task: string, sandbox: string, opts: RunOpts): Promise<RunEvent[]>   // 无头运行，返回统一事件流
}
```

| harness | 技能放哪里才会被发现 | 无头运行与事件流 | 核实 |
|---|---|---|---|
| Claude Code | 项目级 `.claude/skills/<名称>/SKILL.md`；可用 `--add-dir` 指定目录 ○ | `claude -p "任务" --output-format stream-json`：`system/init`、`assistant` 与 `user`（含 tool_use、tool_result）、`result` ○；子代理和分叉技能的消息靠 `parent_tool_use_id` 归到各自的运行 ✔ | promptfoo 示例也放在 `.claude/skills/` ✔ |
| Codex | `.agents/skills/<名称>/SKILL.md`（promptfoo 的 Codex 示例这样放 ✔） | 无头参数未核对 `?` | 官方文档拒绝脚本访问 |
| OpenCode | `.opencode/skills`；兼容 `.claude/skills` 和 `.agents/skills`；从当前目录往根目录逐级找 ○ | `opencode run "任务"`；每一步只把技能的 ID、名称、描述列给模型，由 `skill` 工具加载正文 ○ | — |
| Gemini CLI、Cursor 等 | 未核对 `?` | 未核对 `?` | — |

接入 promptfoo 时不用自己拼命令行。它接 Claude Agent SDK 的写法（节选自官方示例，注释已删）：

```yaml
providers:
  - id: anthropic:claude-agent-sdk
    config:
      working_dir: ./sample-project
      setting_sources: ['project']
      skills: ['code-review']
      append_allowed_tools: ['Read', 'Grep', 'Glob']
tests:
  - assert:
      - type: skill-used
        value: code-review
```

`skills` 过滤器只放行点名的技能，并自动允许 Skill 工具 ✔。它对比两个技能版本的示例是：两套 fixtures 各带自己的技能文件夹，其余文件完全相同，这样分数差异只能来自技能文本 ✔。

### 9.5 沙盒与安全五条

1. **只在一次性目录里跑。** 目录里只放技能文件夹本身和用例的输入文件。不要在上游仓库的根目录里启动 harness。
2. **`--bare` 的两难要记清。** `--bare` 会跳过技能的自动发现 ✔，所以技能评测不能靠"`--bare` 加自动发现"。要么不加 `--bare`，那就必须保证目录干净（第 1 条）；要么用 promptfoo 示例的办法，由 SDK 的 `skills` 过滤器点名放行 ✔。
3. **工具用白名单。** 默认只给读文件和列目录；联网要技能自己声明了才开。
4. **设上限。** 单次运行设超时和预算，Claude Code 有 `--max-budget-usd` ✔。
5. **凭据按次给。** 沙盒里不继承你的日常登录、钩子和 MCP 配置。

### 9.6 分数与展示

`总分 = 0.15 × 规范 + 0.25 × 触发 + 0.40 × 效果 + 0.10 × 开销 + 0.10 × 可复现`（权重是判断）。

- 触发 = 100 × F1。正例算召回，负例算精确；每条查询跑 3 次，触发率过半算"触发"。
- 效果 = 100 × 装技能后的断言通过率。另出一个"增益"徽章：装后通过率减基线通过率。增益不超过 5 个百分点的，标"装不装差不多"（判断）。
- 开销 = token 相对基线的比值：不超过 1.5 记 100，到 4 记 40，中间线性（阈值是判断）。
- 可复现 = 100 × (0.5 × 三次全过的比例 + 0.5 × 跨 harness 通过率)。只测了一个 harness 时，后一项记满并标"未测"（判断）。

页面顶部：安全徽章、规范徽章、触发 F1、增益（带正负号）、token 比值、"评测于某日，harness 某某，用例来源某某"。

## 10. 调试

### 10.1 Prompt 调试台

左输入、右结果，沿用原手册的布局，补三样：

- **变量表单**由归一化后的变量表自动生成，预填示例值；缺必填项时按钮变灰，并指出是哪一个。
- **失败定位**：右侧不只给输出，还给"哪条契约没过、裁判给的理由、原始请求和响应"。截断、拒答、超时、残留占位符各自有标记。
- **历史**：每次运行按时间排，任意两次可以并排 diff。

### 10.2 Skill 时间线

把一次无头运行的事件流渲染成一条时间线（示意，数字取自规范指南的示例 ✔）：

```
运行 #12   csv-analyzer · v2 · claude-code · 用例 1          84,852 token · 23.3 s
00.0 s  ▸ 用户任务     "I have a CSV of monthly sales data …"
00.4 s  ● 技能加载     .claude/skills/csv-analyzer/SKILL.md      没有这一行就是触发失败
01.1 s  ⚙ Read         references/chart-style.md                 exit 0
02.0 s  ⚙ Bash         python scripts/summarize.py data/sales.csv  exit 1  ModuleNotFoundError: pandas
23.3 s  ■ 结束         is_error=false · 产物 outputs/chart.png（45 KB）
断言 4 条：3 过 1 败
  "Both axes are labeled"  ✗  证据："Y 轴有 Revenue ($)，X 轴没有标签"
```

### 10.3 三种对照

| 对照 | 回答什么 | 做法 |
|---|---|---|
| 装与不装 | 这个技能有没有用 | 同一用例跑两次，这是规范的基线模式 ✔ |
| v1 与 v2 | 改了之后是变好还是变坏 | 两套 fixtures 只差技能文件夹 ✔；改进中的技能以旧版本为基线 ✔ |
| 模型 A 与 B、harness A 与 B | 换个环境还行不行 | 同一技能同一用例，换 harness 或模型 |

两个版本各断言全过、但质量明显不同时，加做盲比：不告诉裁判哪个是哪个版本，让它按自己的口径打分 ✔。

### 10.4 优化闭环

跑 → 看失败证据 → 改一处 → 用同一组用例重跑 → 只在分数确实提升时保留。SkillOpt 的接受规则是"留出集分数严格提升才接受修改" ✔，借来当人工修改的纪律。改 `description` 时按规范指南的四条：用祈使句写"何时用"、写用户意图而不是实现细节、宁可写得主动一点、保持简短 ✔。

每次运行保存三样，下次比对要用：`timing.json`（token 与时长）、`grading.json`（每条断言的结论和证据）、`benchmark.json`（各配置的均值与标准差）✔。Claude Code 的子代理任务结束时才报告总 token 和时长，要立刻存下来 ✔。

### 10.5 报错速查

| 现象 | 先看哪里 | 常见原因与处理 |
|---|---|---|
| 时间线里没有"技能加载" | `description` | 写窄了，或任务太简单 agent 觉得用不着 ✔；改描述后重跑触发评测 |
| 不该用的时候用了 | 触发评测的负例 | 描述写宽了；补"不适用于……" |
| 技能加载了但没照着做 | 正文 | 太长或指令含糊；把细节挪进 `references/`，正文只留步骤 |
| 脚本退出码非 0 | 脚本与 `requires` | 依赖没声明、路径不对；补声明，并写进 `compatibility` |
| 断言全过，但装不装都一样 | `benchmark.json` 的增益 | 技能没有区分力；断言太松 ✔，或技能确实多余 |
| 同一用例三次结果不同 | 方差 | 多跑几次取均值，标"不稳定" |

## 11. 流水线与目录

### 11.1 目录

```
prompt-skill-hub/
├─ sources.lock.json       每个数据源的仓库、路径、commit、许可
├─ sources/                上游快照。只读数据，不在这里执行命令
├─ registry/
│  ├─ prompts/<slug>/      artifact.yaml、template.md、evals/
│  └─ skills/<slug>/       SKILL.md、scripts/、references/、artifact.yaml、evals/
├─ engine/                 自写胶水：sync、normalize、lint、score、build
├─ eval/
│  ├─ prompts/             由 registry 生成的 promptfoo 配置，不手写
│  └─ harness/             各 harness 的适配器与沙盒模板
├─ runs/<content_hash>/    results.json、transcript.jsonl、timing.json、grading.json
├─ workbench/              本地工作台：一个小服务加 Astro 界面
├─ web/                    公开静态站；构建时只读已发布的条目
└─ .github/workflows/      sync、eval-prompts、eval-skills、publish
```

全链路用 TypeScript（promptfoo、Astro 都是 Node）。现有 playbook 里的 Python 和 bash 取数脚本继续用来抓数据，不重写（判断）。

### 11.2 命令

| 命令 | 做什么 |
|---|---|
| `hub sync` | 按锁文件拉取上游变更，逐条比对 |
| `hub normalize` | 解析、统一变量、去重、打标，写回 `registry/` |
| `hub lint` | 全部条目跑 T0；Skill 再跑 SkillEvaluator 第 1 层 |
| `hub eval --tier T1` | 按层跑评测，默认只跑内容哈希变过的 |
| `hub run <技能> --case 3 --mode both` | 跑一次或一对（装与不装），存下事件流 |
| `hub score` | 闸门加记分卡，汇总进 `artifact.yaml` |
| `hub build` | 生成静态 JSON 和站点 |
| `hub workbench` | 起本地工作台 |

### 11.3 四个定时任务

| 任务 | 频率 | 做什么 | 注意 |
|---|---|---|---|
| sync | 每天 | 拉上游变更 | 只走 `gh api` |
| lint | 每次 sync 之后 | T0，加 Skill 的静态校验与安全扫描 | 零模型花费 |
| eval | 每周，或条目变更时 | 只评哈希变过的；Skill 的真机评测只对前 100 | 跑在带隔离的 runner 上，密钥按任务给，设预算上限 |
| publish | eval 通过之后 | 构建、部署 | 发布前核对闸门 |

### 11.4 省钱省时的五条

按内容哈希缓存；分层，只给头部全评；只评变过的；能用代码判的不用模型；预算到线就停（判断）。

## 12. 成本

单价不写进文档，免得过期；下面给用量，乘当日单价就是钱。

- **Prompt 全评（T2）**：每条 9 次生成（3 模型 × 3 次），每次裁判 1–2 遍。按每次生成 1,000 输入加 800 输出、每次裁判 1,500 输入加 300 输出估：500 条约 450 万输入加 360 万输出生成 token，最多 2,700 万输入加 540 万输出裁判 token。token 数是假设（判断）。
- **Skill 触发评测**：用"只看描述的路由测试"时，每个技能约 20 条 × 3 次 = 60 次小调用。
- **Skill 执行评测**：每个技能 3 个用例 × 2（装、不装）× 3 次 = 18 次 agent 运行，每次是几十次模型调用。订阅制的 harness 花的是额度，不按 token 计费。
- **静态部分免费**：SkillEvaluator 第 1 层不需要模型密钥 ✔。

## 13. 分阶段路线与待拍板

### 13.1 六期

| 期 | 时间 | 做什么 | 完成标志 |
|---|---|---|---|
| 1 | 约 1 周 | 数据模型、锁文件、sync、normalize；接入 prompts.chat 和 fabric | 两条源进库，变量已归一化，重复已合并；随机抽 50 条人工看，变量认错的不过 5 条 |
| 2 | 约 1 周 | 契约抽取、promptfoo T1；前 500 跑 T2 | 看得到高低分的差别，以及每个低分的证据 |
| 3 | 约 2 周 | Skill 接入：规范校验、安全扫描、触发评测、用例合成 | 100 个以上技能有规范分和触发分 |
| 4 | 约 2 周 | 一个 harness 的适配器、沙盒、时间线 | 能回放一次运行；用 promptfoo 自带的技能对比示例，复现已知的版本差异 |
| 5 | 约 2 周 | 公开站：静态构建、发布闸门、详情页 | 上线，零服务器 |
| 6 | 持续 | 优化闭环、第二个 harness、按需接 Langfuse | — |

时间都是判断。前两期不写前端，因为归一化的质量决定后面一切。

### 13.2 和本工作区的关系

自家条目和采集的条目走同一套流程，只是 `source.repo` 指向自己的仓库。可以直接做种子的有三处：[18 文档](./18-model-hot-works-and-prompts.md)已按"输入—输出—结构"归档的 [50 条样本](./data/prompt-collection/sample-50.jsonl)；[05 文档](./05-agents-exploratory-learning.md)里各产品的"学习模式"系统指令；本机在用的技能。教育场景的条目，安全闸门要在通用规则之上再加一层，与[合规矩阵](./08-china-context.md)对齐（判断）。

### 13.3 待拍板

1. 先做公开站，还是先做自用的管理工具。建议先自用，第一期和第二期只服务内部。
2. 首发支持哪两个 harness。建议 Claude Code 和 Codex，两者的技能目录和接入示例都有据可查。
3. 裁判用哪个模型，预算上限多少。
4. GPL 和无许可的内容，做不做索引模式。
5. 要不要开放"访客自带密钥在线试跑"。它会带来防刷和合规问题，建议第 6 期以后再议。

## 14. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 合规范不等于处处一致 | 规范只定义 6 个 frontmatter 字段 ✔。Claude Code 另加 `when_to_use`、`context`、`hooks` 等十多个字段，未知字段静默忽略 ○；它的技能列表到 1,536 字符才截断描述，比规范的 1,024 宽 ○ |
| `.agents/skills` 不是万能钥匙 | OpenCode 读它 ○；Claude Code 的技能文档没有提到它 ○。跨 harness 测试要分别安装 |
| Skill 评测贵且慢 | 一次执行评测是几十次模型调用；全量跑不起，只能分层、只评变更 |
| 评测用例自己会坏 | 断言太松则装不装都过，太紧则换个措辞就判败 ✔。每轮都要复核断言 |
| 结果不稳定 | 同一条查询这次触发、下次不触发 ✔。至少跑 3 次，报均值和标准差 |
| 许可的坑多 | GPL 的清单、没有 LICENSE 的仓库、要署名的 CC BY、版权归原厂商的泄露文本，各有各的处理 |
| 裁判有偏差 | 偏好冗长、偏好先出现的、偏好同家族的输出（判断）。见 §8.3 |
| 采集内容不可信 | 打标模型读到带指令的内容会被带偏。见 §7.6 |

## 15. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 海外模型与文档 | Claude 官方文档从本机直连受限（11 文档 ✔）；developers.openai.com 对脚本返回 403 ✔。裁判和执行模型优先选能直连的国内模型，海外模型放到 CI 的海外 runner 上跑，或走访客自带密钥 |
| 取数 | 本机 git 直连 GitHub 会超时（本机经验），GitHub 操作一律走 `gh api`。现有 playbook 已这样做了 ✔ |
| 国产 harness | agentskills.io 的客户端列表里有字节 TRAE、Deep Code、OpenClaw（11 文档 ✔）。适配器清单要给它们留位置 |
| 国产注册中心 | iflytek/skillhub 是 Apache-2.0，带中文文档，适合内网分发 ✔ |
| 托管 | Cloudflare Pages 和 Vercel 在国内访问不稳。用户主要在国内时考虑国内节点；备案要求上线前确认（判断） |
| 教育场景 | 面向未成年人的条目，安全闸门在通用规则之上加一层，见 §13.2 |
| 模型价格 | 国内模型便宜，T1 和 T2 的花费可控。价格按当日官网核实 |

## 16. 未能核实的部分

- 没有运行任何评测工具。promptfoo、SkillEvaluator、SkillOpt、skillhub 都只读了 README、文档和示例配置。
- Codex、Gemini CLI、Cursor 的无头运行参数：官方文档拒绝脚本访问或请求超时，没有核对。
- Claude Code 技能文档的多数细节、promptfoo 的断言类型清单、OpenCode 的技能文档：来自抓取工具的转述。逐字核对过的只有 Claude Code 的 `--bare`、`--max-budget-usd`、`total_cost_usd`、`parent_tool_use_id`。
- promptfoo 的 `test-agent-skills` 指南正文没有读，只读了仓库里的示例。
- Langfuse 的 skill management 只确认了它存在（迁移记录和 README 描述），功能范围没有读。
- Langfuse 之外的 Agenta、lobehub、tech-leads-club 的许可证，GitHub 没有识别成标准许可，细则没有读。
- prompts.csv 的总行数（下载到的字节数比 API 报告的小，可能不完整）；LangGPT 各篇的结构；superpowers 等技能库的目录结构；anthropics/skills 里除 skill-creator 外各技能的许可；lobehub 的提示词市场与 latitude 的功能；fabric 命令行传入输入的方式。
- affaan-m/ECC 和 addyosmani/agent-skills 的星数是 11 文档 12-17 的数字，今天没有重查。
- 全部权重、阈值、时间估计都是判断；token 用量是假设；Snyk 那份报告的原文没有读。
- 星数只代表热度，不代表质量。
