# 25 · 帮助创建 Skill 的界面工具：官方入口、桌面管理器、构建器与评测界面

> 调研日：2026-12-20。接 [24 文档](./24-prompt-skill-manage-debug-score-plan.md)，只回答一个问题：有没有带图形界面、能帮人创建 Skill 的工具，各自做到哪一步。
> 方法：43 组 GitHub 搜索（接口按词搜）发现候选；入榜的 21 个仓库，星数、许可、建仓与推送日期经仓库 API 逐个复核；README、LICENSE 和目录清单经接口读了原文。官方文档里，VS Code、ChatGPT 帮助中心、Claude Code、Antigravity 四家的页面抓到了；Claude 平台文档、Cursor 文档、learn.chatgpt.com 没抓到。没有安装、没有运行任何工具。
> 证据标注：`✔` 主笔直接读到原文；`○` 抓取工具转述的页面内容或检索摘要，未逐字复核；`?` 未核实。"怎么选""怎么接"是判断。原始数据在 [data/skill-creation-ui/](./data/skill-creation-ui/README.md)。
> 相关：[Prompt→Skill→Agent 教程盘点](./11-prompt-skill-agent-tutorials.md)（skill-creator 与官方课程在那里）

## 1. 结论先行

1. **有，分四类，但没有一类把"创建"和"评测"连成一条线。** 官方产品都带创建入口；桌面管理器只管装、同步、预览；带界面的"构建器"只有一个像样的；评测界面只读到两个。
2. **最好用的创建方式是"对话式，后台走 skill-creator"。** ChatGPT 的"Create with chat"会自动调用内置的 skill-creator，追问几句后提示你安装 ○；Claude Code 的 skill-creator 插件把"写用例、隔离运行、对着断言打分"的比较循环自动化了 ○。skill-creator 的许可是 Apache-2.0 ✔。
3. **两个官方的可视化编辑器：ChatGPT 的 Skills editor 和 VS Code 的 Agent Customizations。** 两份文档都没有写表单校验、实时预览或测试 ○。
4. **管理器不等于编辑器。** 星数最高的 skills-manager（8,176）功能表里只有预览和与上游比对，没有编辑 ✔。读过的管理器里，唯一写了编辑器的是 221 星的 tddworks/SkillsManager，5 月之后没再推送 ✔。
5. **"把刚做成的流程固定成技能"是最被低估的入口。** Claude Code 有 `/run-skill-generator` 和 `/verify`，Antigravity 有 `/learn`，VS Code 可以"把当前对话里的流程变成技能"，三个都是官方文档写的 ○。
6. **带界面的构建器名不副实。** Refly（7,604）自称"Agent Skills Builder"，导出的却是 API 和 webhook，README 写着给 Claude Code 和 Cursor 的原生导出"即将推出" ✔。
7. **评测界面稀缺。** 只读到 skill-creator 的 `eval-viewer` 和 208 星的 opencode-skill-creator 的 HTML 查看器 ✔。其余创建器到"生成"为止。
8. **对 24 号方案：工作台的"新建技能"不必从零造，差异点在把线连起来**（§5）。对话式创建复用 skill-creator，编辑器参考 tddworks 的分栏式和 VS Code 的骨架生成，评测接 24 文档的六层。市面缺的正是"创建 → 校验 → 对基线评测 → 跨 harness"这一条线（判断）。
9. **这些工具都非常新。** 21 个入榜仓库里 13 个是 2026 年建的 ✔；星数最高的管理器 3 月才建仓 ✔。功能和接口还会变。

## 2. 口径

| 项 | 说明 |
|---|---|
| "创建"指什么 | 四种：在对话里说需求让模型生成；在表单或编辑器里手写；把一次会话沉淀成技能；从文档或仓库批量转换 |
| "界面"指什么 | 独立窗口、网页或 IDE 面板。只在终端里跑的命令行不算，另列在 §3.4 |
| 入榜条件 | README 或官方文档写明有创建、编辑或评测的界面 |
| 没有做的 | 没有安装、没有运行任何工具；界面长什么样全部来自文字描述，截图没有逐张核对 |
| 方法 | 43 组搜索得 341 个不同仓库（§9）；前 100 名按星数逐个看描述；读了 21 个仓库的 README；另抓了官方文档和 SkillsMP 首页 |

## 3. 四类入口

### 3.1 官方产品自带的入口

| 产品 | 怎么创建 | 有没有可视化编辑 | 评测与管理 | 核实 |
|---|---|---|---|---|
| VS Code（GitHub Copilot）| 命令面板运行"Chat: Open Customizations"，选 Skills，在 Workspace 或 User 旁点加号新建，起名后改生成的 `SKILL.md`。也可以在对话里让 agent 创建，"把当前对话里的流程变成技能" | 有，Customizations 编辑器。生成骨架后自己改文本；可选的 harness 是 Copilot 和 OpenAI Codex 集成 | 文档只写"保存文件并验证技能"，并提醒"被发现不等于每次都会被选中"。没有表单校验、预览、测试的描述 | ○ |
| ChatGPT | 侧栏 Plugins 的 Skills 标签里点添加，三选一："Create with chat"（自动用内置的 skill-creator，会追问，然后提示安装）、"Create with editor"（chatgpt.com/skills/editor）、从电脑上传 | 有，Skills editor | 上传的技能先扫描：立即可用、待审、被拦截三档。可按人或链接分享。面向符合条件的 Business、Enterprise、Healthcare、Edu 工作区；文档没提测试 | ○ |
| Claude Code | 手建目录加 `SKILL.md`；旧的自定义命令并入了技能；`/run-skill-generator` 和 `/verify` 会把跑通的做法写成技能文件；装 skill-creator 插件后对 Claude 说"评估我的某个技能" | 没有。有的是 `/skills` 菜单，可把某个技能设成开、只留名字、仅手动调用、关 | skill-creator 插件：用例存 `evals/evals.json`，子代理隔离运行，对断言打分。`/skill-doctor` 报告每个技能的开销和使用频率。`claude plugin eval` 低于阈值时非零退出，可做 CI 闸门。claude.ai 的 claude.ai/customize/skills/yours 管同步的技能 | ○ |
| Antigravity（Google）| 手建 `.agents/skills/<技能>/SKILL.md`；在对话里用 `/agy-customizations` 载入定制参考来创建或排错；`/learn` 把会话里啃下来的修复变成技能和规则 | 没有。侧栏有 Customizations 菜单；App 里被调用的技能显示成可点击的标签 | 命令行用 `/skills reload`；`agy plugin list` 列技能；远程 Agent 要在 Customizations > Skills 里上传个人技能 | ○ |
| Cursor | 第三方教程写的是在 Agent 对话里输入 `/create-skill`；设置 → Agents 里可为云端 Agent 同步技能 | 未核对 | 论坛帖：对话里新建的技能要开新对话才能用 | ○ 仅搜索摘要，官方页面三次请求超时 |
| Codex、JetBrains、国内 IDE | 没有查 | `?` | `?` | `?` |

### 3.2 桌面管理器：装、同步、预览

| 名称 | Stars | 许可 | 平台与技术 | 管什么 | 编辑或创建 | 最后推送 |
|---|---|---|---|---|---|---|
| [xingkongliang/skills-manager](https://github.com/xingkongliang/skills-manager) | 8,176 | MIT | Tauri 2；macOS、Windows、Linux | 50 多种编码工具之间一键同步（软链或复制）；从中心库批量添加；标签；跟踪上游更新；和上游版本比对；用私有 Git 仓库备份并同步多台设备；活动日志 | 只读预览 `SKILL.md` 与 README。没有编辑。自带 `manage-skills` 技能，agent 可以借它来装、部署、报告 | 2026-12-20 |
| [qufei1993/skills-hub](https://github.com/qufei1993/skills-hub) | 1,936 | MIT | 桌面应用 | "装一次，同步到各处"。设置里的 AI 管理一键开启后，可以让 coding agent 用同一个库来安装、更新、整理 | 未见 | 2026-12-20 |
| [jiweiyeah/Skills-Manager](https://github.com/jiweiyeah/Skills-Manager) | 1,078 | MIT | Rust 加 Tauri 2.0，React 19 | 管理 Claude Code、Codex、OpenCode 的技能；首次启动有选存储目录的向导；随附命令行 `skm` | 未见 | 2026-09-10 |
| [Dimillian/CodexSkillManager](https://github.com/Dimillian/CodexSkillManager) | 1,376 | MIT | macOS SwiftUI，要求 macOS 26 以上 | 浏览 Codex 与 Claude Code 的本地技能；从文件夹或 zip 导入；浏览 Clawdhub 并下载 | 只渲染 `SKILL.md` 并预览引用文件 | 2026-01-18 |
| [MichengAI/dsh-skills-manager](https://github.com/MichengAI/dsh-skills-manager) | 690 | Apache-2.0 | DeepSeek Harness 的技能管理器 | 从 GitHub 安装、预览更新、备份回退 | 未见 | 2026-12-19 |
| [liuxingqitd/skills-hub](https://github.com/liuxingqitd/skills-hub) | 83 | MIT | Next.js 15 加 Tauri 2 | 一个面板显示每个技能在各 agent 的安装状态 | 有"全局规则编辑器"：在一个界面改各 agent 的指令文件，带实时预览。改的是规则文件，不是技能 | 2026-08-31 |
| [tddworks/SkillsManager](https://github.com/tddworks/SkillsManager) | 221 | 没有 LICENSE | macOS 应用 | 发现、浏览、安装、打标签 | **分栏编辑器：编辑本地技能，实时 Markdown 预览** | 2026-05-28 |

### 3.3 带界面的构建器与工作台

| 名称 | Stars | 许可 | 形态 | 做什么 | 创建能力 | 最后推送 |
|---|---|---|---|---|---|---|
| [refly-ai/refly](https://github.com/refly-ai/refly) | 7,604 | Apache-2.0 加附加条件 | 网页，可 Docker 自部署 | 自称 Agent Skills Builder。由 Copilot 带着描述意图生成技能，运行中可干预、可热修 | 导出的是 API、webhook 和给应用用的状态接口。给 Claude Code 和 Cursor 的原生导出写着"即将推出" | 2026-11-02 |
| [NanmiCoder/cc-haha](https://github.com/NanmiCoder/cc-haha) | 15,889 | 自定的 Community Source License，另售商业授权 | Electron 桌面应用 | Claude Code 桌面工作台：多会话、Worktree、Diff 审阅、图形化权限审批、MCP 与 SubAgent 可视化管理、Agent Teams | 技能市场：发现、预览、安装 ClawHub 与 SkillHub 的第三方技能，来源和安全状态摆在明处。没有创建界面 | 2026-12-19 |
| [OpenCoworkAI/open-cowork](https://github.com/OpenCoworkAI/open-cowork) | 2,315 | MIT | Windows、macOS 桌面应用 | 开源的 Cowork：包着 Claude Code 等模型的沙盒工作区，内置 PPTX、DOCX、PDF、XLSX 技能 | "支持自定义技能的创建与删除"。创建靠内置的 skill-creator 工具，也就是对话式 | 2026-10-20 |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 35,136 | MIT | 命令行加本地面板 | 收了 1,980 多个技能、子代理、命令等；每个 PR 过 Claude Code 的插件校验器，并用 NVIDIA SkillSpector 扫描 | 面板有两个，只监听 127.0.0.1。有没有生成器未核对 `?` | 2026-12-20 |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 38,847 | `ee/` 目录单独许可，其余 MIT | 网页 | 技能的版本、标签与生产指针（见 24 文档）| 仓库里有创建技能版本、导入技能文件的服务端代码，内置 MCP 有创建版本、列出、改标签等工具。界面细节未核对 `?` | 2026-12-20 |

### 3.4 在 agent 里用的创建器（没有独立窗口）

| 名称 | Stars | 许可 | 怎么创建 | 评测 | 最后推送 |
|---|---|---|---|---|---|
| skill-creator（[anthropics/skills](https://github.com/anthropics/skills) 里的一个技能）| 所在仓库 210,048 | Apache-2.0 | Claude Code 插件，也可在 ZCode 等宿主里用：创建、修改、评测、优化描述。规范指南推荐的那套流程就是它的 | `eval-viewer` 里有 `generate_review.py` 和 `viewer.html`；另附评分、分析、盲比三个代理的说明 | 2026-12-17 |
| [tripleyak/SkillForge](https://github.com/tripleyak/SkillForge) | 922 | MIT | "会证明自己的技能有效的创建器"。分流后，由只拿到规格和基线失败的新上下文子代理生成，再过 lint 和一个专门反驳的评审 | 自带健康报告脚本 | 2026-07-29 |
| [alirezarezvani/claude-code-skill-factory](https://github.com/alirezarezvani/claude-code-skill-factory) | 929 | MIT | `/build skill` 交互式构建器，先问需求再分派给专门的向导 | 未见 | 2025-11-12 |
| [YangYuHou/github-skill-forge](https://github.com/YangYuHou/github-skill-forge) | 1,088 | 没有 LICENSE | 中文项目，"技能转换器"：给一个仓库链接，转成 AI 助手能用的技能包 | 未见 | 2026-01-22 |
| [antongulin/opencode-skill-creator](https://github.com/antongulin/opencode-skill-creator) | 208 | Apache-2.0 | 把 skill-creator 的自动化改写成 TypeScript 给 OpenCode 用 | `skill_eval` 量描述的触发准确率；`skill_improve_description` 从失败里提新描述；安装前在 HTML 查看器里对照成对输出 | 2026-12-15 |
| [FrancyJGLisboa/agent-skills-platform](https://github.com/FrancyJGLisboa/agent-skills-platform) | 2,421 | MIT | 给一个提示加证据（表格、报告、邮件、脚本），产出带评测和安全检查的技能包 | 代表性运行记录 | 2026-09-15 |
| [`npx skills init`](https://github.com/vercel-labs/skills) | 44,361 | MIT | 命令行生成 `SKILL.md` 模板；配套文档讲 frontmatter 和发现路径 | 无 | 2026-12-17 |
| [`asm init`](https://github.com/luongnv89/asm) | 980 | MIT | 命令行：初始化、关联、评测、发布四步 | `asm eval` 是静态评分（结构、清晰度、安全、命名），不跑任何提示 | 2026-12-18 |
| [`skills-manager-cli`](https://github.com/shenysun/skills-manager) | 225 | MIT | 命令行加可选的本地网页面板，README 自己写明"不是桌面应用"：装一个管理技能，之后在对话里让 agent 安装、导入、分发 | 有 `check`、`audit`、`trigger test --expect` 三个检查命令；面板里怎么展示没核对 `?` | 2026-11-04 |

## 4. 按需求怎么选（判断）

| 你的需求 | 直接用 | 依据 |
|---|---|---|
| 最快生成一个能用的技能 | ChatGPT 的"Create with chat"；Claude Code 的 skill-creator 插件 | 两者都自动走 skill-creator |
| 想要表单式的编辑器 | ChatGPT 的 Skills editor；VS Code 的 Agent Customizations | 两个官方编辑器 |
| 把刚做成的流程固定下来 | Claude Code 的 `/run-skill-generator`、`/verify`；Antigravity 的 `/learn`；VS Code 的"从当前对话生成技能" | 三个官方入口 |
| 一台机器上管多个 agent 的技能 | skills-manager；要国内模型预设，配 cc-haha | 功能表与 README |
| 让 agent 替你管技能 | skills-manager 的 `manage-skills`；skills-hub 的 AI 管理 | README |
| 想要带评测的创建 | skill-creator 插件（对基线）；opencode-skill-creator（触发评测加 HTML 查看器） | README 与目录清单 |
| 从文档或仓库批量造技能 | claude-code-skill-factory 的 `/build skill`；SkillForge；agent-skills-platform | README |
| 团队里管版本和发布 | Langfuse；iflytek/skillhub（见 24 文档） | 接口定义与 README |

## 5. 和 24 号方案怎么接（判断）

工作台的"新建技能"分四步，每步先看能复用什么：

| 步骤 | 做什么 | 复用什么 | 自己写什么 |
|---|---|---|---|
| 1 起草 | 三条路：对话式（在干净会话里跑 skill-creator）；从会话沉淀（贴一段记录，生成技能）；手写 | skill-creator 的流程和 `evals/evals.json` 格式 | 入口和参数收集 |
| 2 编辑 | frontmatter 表单：名称按规范校验（最长 64、小写字母数字加连字符、等于目录名），描述最长 1024，带"做什么、何时用"两个检查项和实时字数。正文分栏编辑加实时预览。脚本与参考文件用文件树。加一条 token 预算条，显示描述、正文、参考文件各占多少 | 规范的硬限制；tddworks 的分栏式（只有 221 星，当参考实现，不当依赖）；VS Code 的骨架生成 | 整个编辑器 |
| 3 校验 | 规范、安全、许可 | SkillEvaluator 第 1 层 | 结果展示 |
| 4 评测 | 触发评测，装与不装的对照，时间线 | 24 文档 §9 的六层；skill-creator 的评分与分析说明 | 汇总和对比页 |

三点提醒：

- **别在同一个会话里创建和测试。** Cursor 的论坛帖说新技能要开新对话才生效 ○；Claude Code 文档说作者留下的上下文会掩盖缺陷 ○。工作台每次测试都新开干净会话。
- **编辑器要和桌面管理器打通。** 工作台保存后，直接软链或复制到各 agent 的技能目录（skills-manager 的做法），用户马上能在自己的 agent 里试。
- **公开站的发现页可以先出粗版。** 本机已装的 awesome-directory 技能能把 awesome 清单的 README 解析成静态目录站，评分数据再从 24 号方案的静态 JSON 接入。这里只读了技能说明，没有运行。

## 6. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| "Skills Builder"名不副实 | Refly 导出的是 API 与 webhook，给编码工具的原生导出写着"即将推出" ✔ |
| 管理器不等于编辑器 | 8,176 星的 skills-manager 功能表里没有编辑 ✔；读过的管理器里唯一带编辑器的 tddworks 只有 221 星，5 月后停更 ✔ |
| 官方编辑器只做到"生成骨架、改文本" | VS Code 的文档没有表单校验、预览、测试；ChatGPT 的文档没提测试 ○ |
| 评测界面稀缺 | 只读到 skill-creator 的 `eval-viewer` 与 opencode-skill-creator 的 HTML 查看器 ✔ |
| 创建和测试不能在同一个会话 | 见 §5 |
| 有平台门槛 | ChatGPT 的技能面向符合条件的 Business、Enterprise、Healthcare、Edu 工作区 ○ |
| 都很新 | 21 个入榜仓库里 13 个是 2026 年建的 ✔；星数最高的管理器 3 月才建仓 ✔ |
| 同一件事有十几个近似的名字 | skills-manager、skills-hub、Skills Manager 三个名字下至少 10 个仓库，要读 README 才分得清。名字里带 skill 的搜索结果，前 30 名几乎都是技能素材库，界面类工具排在 1,000 到 8,000 星这一段 |
| 许可不统一 | tddworks 和 github-skill-forge 没有 LICENSE；Refly 是 Apache-2.0 加附加条件；cc-haha 是自定许可并另售商业授权 ✔。借代码之前要逐个看 |

## 7. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 官方文档抓不到 | platform.claude.com 两次连接被重置，Cursor 的 docs.grok.com 三次超时，learn.chatgpt.com 超时。VS Code、OpenAI 帮助中心、Claude Code、Antigravity 四家的页面抓到了 |
| 国内模型预设 | cc-haha 的 README 写明 DeepSeek、Kimi、智谱 GLM 有现成预设，LM Studio、Ollama 的本地模型也接得上 ✔ |
| 中文项目 | cc-haha（15,889）、skills-hub（1,936，文档站 aiskillshub.link）、github-skill-forge（1,088）、dsh-skills-manager（690，DeepSeek Harness）✔ |
| 国内 harness | agentskills.io 的客户端列表里有 TRAE、Deep Code（11 文档）；dsh-skills-manager 就是给 DeepSeek Harness 做的 ✔ |
| 网页搜索限流 | WebSearch 中途两次被限流（错误码 1302），Antigravity 的搜索没出结果，最后是直接抓它的文档页 |
| 取数 | 同 24 文档：全程走 `gh api` |

## 8. 未能核实的部分

- 没有安装、没有运行任何工具。界面都来自 README 与文档的文字描述，截图没有逐张看。
- Cursor：`/create-skill` 来自第三方教程和搜索摘要，官方页面没抓到。
- Claude.ai、Cowork、Claude API 的创建入口：平台文档两次抓取失败。只从 Claude Code 文档确认了 claude.ai 技能管理页的地址。
- Codex、JetBrains、国内 IDE 的创建入口没有查。
- ChatGPT 编辑器里具体能做什么（有没有校验、预览）；learn.chatgpt.com 那页没抓到，Codex 的技能目录没核对。
- Langfuse 技能界面的细节；claude-code-templates 的面板有没有生成器。
- shenysun/skills-manager 的对比表提到一个叫 `gh skill` 的 GitHub CLI 扩展，没有找到它的仓库。
- skills-manager 写"50 多种编码工具"，没有逐个数。
- SkillsMP 首页只看到目录和搜索接口，没有创建流程；它有没有别的创建入口没查。
- §4 和 §5 是判断。awesome-directory 技能只读了说明。

## 9. 用过的搜索词与原始数据

两组搜索都走仓库搜索接口、按星数排，每组取前 8 到 12 名。

| 组 | 搜的是 | 搜了多少组 | 返回行 | 去重后 |
|---|---|---|---|---|
| 1 | 用途词：skill creator、skill builder agent、SKILL.md editor、skills manager、agent skills studio、skills gui、skills desktop app agent、skill forge、SKILL.md generator、skills editor、claude skills、agent skills manager、skills workbench、skill creator ui，加两个 topic（agent-skills、claude-skills） | 16 | 192 | 174 |
| 2 | 只搜仓库名：skills-manager、skill-manager、skillsmanager、skillforge、skill-forge、skill-creator、skills-studio、skill-studio、skill-builder、skills-editor、skill-editor、skills-hub、skillshub、skills-workbench、skill-factory、skill-marketplace、skills-marketplace、skills-dev、skill-craft、skillsui，加"skills 加 tauri、electron、raycast、flutter、swift、menu bar、desktop" | 27 | 206 | 187 |

两组合计 43 组、398 行，去掉组间重复是 341 个仓库。原始结果、README 抽读输出和 22 个仓库的复核表（入榜的 21 个加 OpenPackage）都在 [data/skill-creation-ui/](./data/skill-creation-ui/README.md)；抽读 README 用的脚本是 [playbook 的 11 号](./playbook/11_read_readme_features.sh)。
