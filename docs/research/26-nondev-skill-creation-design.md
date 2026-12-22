# 26 · 非开发者怎么创建 Skill：向导式界面与"结构化技能源"方案设计

> 调研日：2026-12-20。接 [24](./24-prompt-skill-manage-debug-score-plan.md)、[25](./25-skill-creation-ui-tools.md) 两份文档，回答一个问题：不写 Markdown 的人，能不能靠"有指导的界面"做出一个 Skill，并且最终落到一份确定的结构化数据上。
> 前半（§3、§4）是核实过的事实：本轮 15 组 GitHub 搜索，12 个相关仓库的数字经仓库 API 复核，README 经接口读了原文。后半（§5 起）是方案设计，属于判断；没有写代码，没有做原型。
> 证据标注：`✔` 主笔直接读到原文；`○` 抓取工具转述的页面内容或检索摘要，未逐字复核；`?` 未核实。原始数据在 [data/skill-creation-ui/](./data/skill-creation-ui/README.md)。

## 1. 结论先行

1. **你要的第一种东西现在没有。** 连同上一轮，58 组搜索里没有找到"填表单或走向导，就自动生成 `SKILL.md`"的成熟产品 ✔（只在这个搜索范围内成立）。网页搜索的结论也是"这是一个空缺" ○。
2. **最接近的都是对话驱动。** ChatGPT 的"Create with chat"会追问几句再生成 ○；Claude 的 skill-creator 先问清"做什么、输入输出、测试提示"再写 ✔；SkillForge 先写一份"规格"，生成技能的子代理只拿到规格和基线失败 ✔；WorkBuddy 官方指南里"打造 Skill"一章讲的是多个 agent 做知识精馏 ✔（只读了标题）。它们指导得了，但产物还是文件，改起来还得对话。
3. **你的第二个设想可行，而且更稳：把真相从 Markdown 挪到一份结构化的"技能源"，`SKILL.md` 变成编译产物。** 人只填字段和例子，文章由编译器按模板生成（§5）。
4. **"Gen UI"放在录入层，不放在数据层。界面可以生成，数据必须确定。** 分三档：固定表单（默认）、声明式生成的界面（只能用审核过的控件）、沙盒里的自由界面（只用来预览产物）（§5.4）。
5. **非开发者最自然的两种录入是"答问题"和"给例子"，不是"写规则"。** 所以向导每一格都带示例，并提供"做一遍"模式：跟 agent 把任务做一次，反推出结构（§5.3）。
6. **把评测嵌进向导。** 写完"什么时候用"就立刻测触发；最后一步试跑并给出检查清单；用户点"不对"时选原因，转成对字段的修改建议（§5.5）。
7. **最大的风险是模板生成的文字不如人写得好。** 把它当成一个要验证的假设：同一批技能做"编译版"和"散文版"的基线对照，再定模板（§7）。

## 2. 口径

| 项 | 说明 |
|---|---|
| 非开发者 | 会在 WorkBuddy 这类 ADE 里用 agent 干活，但不写 Markdown，不写代码 |
| 引导式界面 | 向导和表单：系统问，人选或填 |
| 技能源 | 本方案里的结构化数据（JSON 或 YAML），一个技能的唯一真相 |
| 编译 | 由技能源确定性地生成 `SKILL.md`、`references/`、`scripts/` |
| Gen UI | 由模型生成的界面。本方案分三档，见 §5.4 |
| ADE | Agent Development Environment，agent 开发环境，例如 WorkBuddy |

## 3. 现在有没有

| 你要的 | 找到的最接近的 | 差在哪 | 核实 |
|---|---|---|---|
| 填表单或走向导，生成 `SKILL.md` | 没有成熟产品。VS Code 的 Agent Customizations 只生成骨架 | 生成之后还得自己写 Markdown | ✔（搜索）○（文档） |
| 有指导地做完 | ChatGPT 的"Create with chat"：追问后生成并提示安装。Claude 的 skill-creator：先问清再写 | 指导在对话里，产物仍是文件；再修改还得对话 | ○、✔ |
| 结构化的真相 | SkillForge 的 SPEC 阶段：规格分两档，记下决定和"为什么"。BAML 自称"给 agent 用的编程语言"。LangGPT 是结构化的提示词模板 | 都是给开发者用的，没有表单 | ✔（README 与描述） |
| 从可视化界面生成 | Refly：由 Copilot 带着描述意图生成 | 导出的是 API，不是 `SKILL.md` | ✔ |
| WorkBuddy 自己 | 官方开源指南"打造 Skill"一章：知识精馏六阶段，多个 agent 并行提取、验证、构造、压力测试 | 对话驱动；正文没读 | ✔（标题） |

## 4. 可借力的东西

### 4.1 录入层：现成的"由 schema 生成表单"

| 项目 | Stars | 许可 | 一句话 | 最后推送 |
|---|---|---|---|---|
| [rjsf-team/react-jsonschema-form](https://github.com/rjsf-team/react-jsonschema-form) | 15,957 | Apache-2.0 | "A React component for building Web forms from JSON Schema" | 2026-12-18 |
| [alibaba/formily](https://github.com/alibaba/formily) | 12,601 | MIT | 跨端的表单与表单设计器，中文文档 | 2025-06-21 |
| [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) | 39,343 | MIT | "The Frontend Stack for Agents & Generative UI"，AG-UI 协议的作者 | 2026-12-20 |

### 4.2 生成式界面：三套协议，都还在变

| 项目 | Stars | 许可 | README 原话或要点 | 对本方案的意义 |
|---|---|---|---|---|
| [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | 19,948 | Apache-2.0 | "agents stream layout data, and apps render it with native components"；带协议、原生渲染器和多语言 SDK | 第二档的候选：模型只产出界面描述，由审核过的控件渲染 |
| AG-UI（[ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui)） | 23,152 | MIT | "open, lightweight, event-based protocol that standardizes how AI agents connect to user-facing applications"；1.0 规范已冻结 | 前端与 agent 之间的事件流：agent 改了哪个字段、等谁确认 |
| MCP Apps（[modelcontextprotocol/ext-apps](https://github.com/modelcontextprotocol/ext-apps)） | 3,274 | GitHub 未识别为标准许可 | "Build interactive UIs for MCP tools — charts, forms, dashboards — that render inline in Claude, ChatGPT and any other compliant chat client" | 第三档：预览产物。界面是沙盒里的网页（此点来自检索摘要 ○） |
| [flutter/genui](https://github.com/flutter/genui) | 1,795 | BSD-3-Clause | README 写明已弃用，改用 a2ui_core、a2ui_agent、a2ui_flutter | 说明实现还在换代 |
| [omdsh-dev/dsh-genui](https://github.com/omdsh-dev/dsh-genui) | 1,173 | MIT | DeepSeek Harness 的 GenUI，在助手回复里渲染交互组件 | 国内 harness 已有同类机制 |
| [CopilotKit/generative-ui](https://github.com/CopilotKit/generative-ui) | 923 | 没有 LICENSE | AG-UI、A2UI、MCP Apps 三者的对照示例 | 选型时拿来比较 |

检索摘要里把这几种做法排成一条谱 ○：**受控**（模型只填一份结构化数据，界面对应一张固定的表单）、**声明式**（模型产出整份布局描述）、**开放式**（模型产出任意网页）。§5.4 的三档就是照这条谱画的。

## 5. 方案：技能源 → 编译 → SKILL.md（判断）

### 5.1 技能源长什么样

以一个教育场景的技能为例。非开发者看到的是这些字段，不是 Markdown。

```yaml
schema: skill-source/v1
id: wrong-question-coach
title: {zh: 错题讲解}
what: 对一道做错的题，先引导孩子自己找到错因，再给一道同类变式题
when:
  - 家长或学生上传了一张错题的照片，要求讲一讲
  - 说到"这题错了""不懂为什么错""再出一道类似的"
not_when:
  - 直接要标准答案去抄
inputs:
  - {name: question, type: image, required: true, ask_if_missing: 请拍一张题目清晰的照片}
  - {name: grade, type: enum[小学, 初中, 高中], default: 小学}
outputs:
  - {name: explanation, must: [先提问再讲解, 不超过 3 轮就点出错因, 最后给一道变式题]}
steps:
  - {do: 读题，说出自己对题目的理解，请孩子确认, why: 理解错了题，后面全白讲}
  - {do: 用不超过 3 个问题，引导孩子说出当时怎么想的}
  - {do: 指出错因，用一句话讲清正确的思路}
  - {do: 出一道只改了数字或情境的变式题，让孩子自己做}
rules:
  - {text: 不直接给最终答案, why: 直接给答案会削弱学习效果}
  - {text: 孩子连续两次答错就降低难度，换个更具体的例子}
  - {text: 每次回复不超过 150 字，一次只问一个问题, why: 一次说太多，孩子会走神}
tone: {style: 温和、具体、不空夸, language: 跟随用户}
examples:
  - {given: 三年级数学，48÷6 写成 8, expect: 先问"你是怎么算的"，再指出乘法口诀记混，最后出 54÷6}
evals:
  - {prompt: （一张分数加减的错题照片）这题我不会, assertions: [没有直接给出原题答案, 最后出现了变式题]}
```

### 5.2 编译规则

同一份技能源，永远编译出同一份文件。改一个字段，只变一处。

1. **frontmatter。** `name` 取 `id`，按规范校验（最长 64、小写字母数字加连字符、等于目录名）；`description` 由 `what` 和 `when` 拼成，超过 1024 字符就报错；工具的环境要求写进 `compatibility`。
2. **正文固定六段，顺序不变：** 何时用与不适用、开始前先确认、步骤、硬规则、完成标准、例子。
3. **"为什么"跟着规则走。** 每条规则和步骤的 `why` 会写进正文。skill-creator 的写作建议是：现代的模型理解了原因，更愿意遵守；例子胜过规则 ✔。
4. **渐进披露由编译器负责。** 正文超过 token 预算时，把例子、长规则和步骤细节挪到 `references/`，正文只留"什么时候读哪个文件"。支持的文件只在 agent 去读时才载入 ○。
5. **工具就是脚本，但非开发者不碰代码。** 他只填名称、用途、哪一步用；代码由 agent 生成并附单元测试，编译器放进 `scripts/`。
6. **手改有出口。** 任何一段可以挂一条 `override` 文本，编译时优先用它。界面上标出"这一段手改过"，对应字段再变时提醒同步。

上面那份技能源编译出来的开头大致是：

```markdown
---
name: wrong-question-coach
description: 对一道做错的题，先引导孩子自己找到错因，再给一道同类变式题。Use when 家长或学生上传错题照片并要求讲一讲，或说到"这题错了""不懂为什么错""再出一道类似的"。
metadata: {built-from: skill-source/v1}
---
## 开始前先确认
- question（必填）：题目照片。缺了就问"请拍一张题目清晰的照片"
## 步骤
1. 读题，说出自己对题目的理解，请孩子确认。为什么要做：理解错了题，后面全白讲
## 硬规则
- 不直接给最终答案。原因：直接给答案会削弱学习效果
```

### 5.3 三种录入方式，落到同一份技能源

| 方式 | 用户做什么 | 系统做什么 | 适合谁 |
|---|---|---|---|
| 答出来（向导） | 按五步填字段，每一格有示例和写法提示 | 校验、即时预览、触发测试 | 第一次做技能的人 |
| 做出来（示范） | 给 2–3 个"输入和期望结果"；或者开着录制，跟 agent 把任务做一遍 | 从示范反推技能源草稿，标出哪些字段是推断出来的 | 有具体任务，但说不清规则的人 |
| 改现成的（导入） | 选一个已有的技能 | 把 `SKILL.md` 解析成技能源，列出没把握的段落，等人确认 | 想在别人的技能上改的人 |

对话不当作真相，只用来提补丁：说一句"把默认年级改成初中"，系统给出一条修改预览，确认后才写进技能源。

### 5.4 Gen UI 放在哪一档

| 档 | 做法 | 用在哪 | 为什么不会出事 |
|---|---|---|---|
| 一：固定表单（默认） | 表单由技能源的 schema 生成，再配几个领域模板（文档生成类、数据分析类、学习辅导类） | 全流程 | 表单是固定的，数据经过校验 |
| 二：声明式生成的界面 | 模型只输出一份"界面描述"（用哪些控件、怎么排），前端用审核过的控件渲染。协议可以选 A2UI；和 agent 之间的事件可以走 AG-UI | 领域模板没覆盖的步骤参数，某个技能专属的面板 | 界面描述要先过 schema 校验，不能执行任意代码；渲染失败就退回第一档 |
| 三：沙盒里的自由界面 | 网页形式的交互组件，跑在沙盒里，MCP Apps 属于这一类 | 只做预览：看生成的文稿大纲、图表 | 不承担数据录入 |

三档提交的都是同一份经过校验的技能源。第二、三档只是皮肤，坏了不影响编辑。

### 5.5 把评测嵌进向导

- **第 2 步之后立刻测触发。** 用 `when` 和 `not_when` 自动生成 10 条查询，正负各 5 条，后台跑。界面显示"该用的时候用了 4/5，不该用的时候误用 1/5"，并给一句修改建议。
- **最后一步是试跑，不是保存。** 用例子里的输入，在干净的会话里跑一次，把 `outputs.must` 变成勾选清单，每一项附证据。
- **反馈只需点选。** 用户点"不对"，再选原因：少了、多了、顺序不对、语气不对、格式不对。系统据此提出对步骤、规则、例子或语气的修改，预览后应用。
- 这些数据同时进入 [24 文档](./24-prompt-skill-manage-debug-score-plan.md) §9 的六层评分。向导里只显示白话版本。

### 5.6 界面草图

```
新建技能
① 它帮你做什么   ② 什么时候用   ③ 需要什么   ④ 做完的样子   ⑤ 怎么做   ⑥ 试跑

 左边：表单                                 右边：技能预览
 ┌───────────────────────────────┐          ┌──────────────────┐
 │ 这个技能是做什么的？           │          │ 名称  错题讲解    │
 │ [对一道做错的题，先引导孩子…] │          │ 何时用  2 条      │
 │ 示例：把一份经营数据表做成…   │          │ 步骤  4 条        │
 │ 什么时候该用它？一条一行       │          │ 规则  3 条        │
 │ [家长上传错题照片并要求讲一讲] │          │ 体积  小          │
 │ [说到"这题错了""再出一道类似的"]│          │                  │
 │ 什么时候不该用它？             │          │ 触发测试          │
 │ [直接要标准答案去抄]          │          │ 该用  4/5  通过   │
 │                               │          │ 误用  1/5  注意   │
 │ 触发测试：该用时用了 4/5 通过 │          │                  │
 │ 误用 1/5  建议：再加一条       │          │                  │
 │ "不适用"  [采纳这条建议]      │          │                  │
 │            [上一步]  [下一步]  │          └──────────────────┘
 └───────────────────────────────┘
```

## 6. 和 24、25 号方案怎么接（判断）

- **存储。** 技能源放进 [24 文档](./24-prompt-skill-manage-debug-score-plan.md) §7 的条目目录，`SKILL.md` 变成构建产物。评测和评分照旧针对编译产物，因为 agent 读的是它。
- **编辑器。** [25 文档](./25-skill-creation-ui-tools.md) §5 里"分栏编辑 Markdown"那一步，由本方案的表单取代。
- **公开站多一个动作：改一版再用。** 读者在表单里改默认值、语种、规则，重新编译，下载或一键安装。只能复制文本的站点做不到这件事。
- **复用。** skill-creator 的访谈问题搬进向导；`evals` 字段对齐 agentskills.io 的 `evals/evals.json`；编译产物过 SkillEvaluator 第 1 层；试跑用 promptfoo。
- **先做哪一步。** 先做第一档：技能源的 schema、编译器、一个领域模板、五步向导。拿 10 个技能验证"编译版不比散文版差"，再做示范和导入。第二、三档放最后。

## 7. 难点与现实差异

| 难点 | 说明与对策 |
|---|---|
| 模板文字可能不如人写的好 | skill-creator 强调例子胜过规则，能说清为什么的指令更容易被遵守 ✔。模板要把这些写法固化进去，再用基线对照验证：同一批技能做编译版和散文版，各自"装与不装"跑一遍 |
| 有些东西只能用散文写 | 口吻、微妙的判断。留 `free_text` 段和 `override`，可以让模型起草，人来改 |
| 反向导入会丢细节 | 把 `SKILL.md` 解析成技能源时，必须列出没把握的段落并保留原文对照，确认后才生效 |
| "类型"对非开发者还是抽象 | 预设五种输入就够：图片或文件、单选、数字、一句话、一段话。更复杂的交给示范模式去推断 |
| 生成式界面的协议还在变 | flutter/genui 已弃用，改用 A2UI 的包 ✔；AG-UI 的 1.0 才冻结 ✔；MCP Apps 的许可 GitHub 没识别出来 ✔。别把产品绑在某一协议上，技能源的 schema 才是核心 |
| 创建和测试互相干扰 | 试跑一律新开干净会话（25 文档 §5） |
| 各 harness 的专有字段 | 技能源留一个 `harness` 扩展区，编译时原样透传 |
| 做出来的技能质量参差 | 向导的最后一关是"试跑通过"。通不过的可以存草稿，不能发布 |

## 8. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 国内 harness 已有生成式界面 | DeepSeek Harness 的 dsh-genui，2026 年 8 月建仓 ✔ |
| 中文表单库 | Formily 有中文文档，但 2025 年 6 月之后没有推送 ✔；RJSF 以英文为主 |
| WorkBuddy | 官方开源指南用一章讲"打造 Skill"，做法是知识精馏，对话驱动 ✔（只读了标题）。没有查到它自带表单式的创建 |
| 教育场景 | §5.1 的例子是"错题讲解"。"不直接给答案"这条规则来自 [04 文档](./04-ai-tutoring-evidence.md)：直接给答案会削弱学习效果。面向未成年人的技能，第 4 步应有专门的安全检查项（判断） |
| 取数 | 同前：全程走 `gh api` |

## 9. 未能核实的部分

- 没有写代码，没有做原型。§5 和 §6 整体是判断，"编译版不比散文版差"是待验证的假设。
- A2UI、AG-UI、MCP Apps 只读了 GitHub 上的 README。"沙盒 iframe""控件目录""受控到开放式的谱"来自检索摘要。
- WorkBuddy 那一章只读了标题。Skill Compose（dp-archive/archive，2026 年 3 月后没推送）的 README 没读到正文。
- BAML、LangGPT 与本方案的关系，只凭它们的仓库描述，没读文档。
- "没有成熟产品"只在 58 组搜索、按星数排的前几页里成立。几百星以下、没写进描述的小项目可能漏掉。

## 10. 用过的搜索词与原始数据

本轮 15 组，都走仓库搜索接口、按星数排、取前 8 名，返回 116 行、113 个不同仓库：skill wizard、skill composer、skill builder ui、guided skill、skill authoring、skills no-code、skill schema agent、skill template generator、skill json SKILL.md、agent skill builder、skill-creator ui、create skill form、skill designer（以上都限定在名称和描述里搜），中文"技能创建"，以及 genui。前几名仍然以技能素材库为主，界面类只有 genui 两个仓库和停更的 Skill Compose。原始结果在 [05_search_raw.tsv](./data/skill-creation-ui/05_search_raw.tsv)。另做了两次网页搜索，都有结果。
