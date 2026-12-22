# 30 · "不给答案、逼你自己想"的 AI 导师：Agent Skill 与开源产品 Top 20

> 调研日：2026-12-21。星数、fork 数、建仓月份、许可证由主笔用 GitHub 仓库 API 逐一复核（109 个仓库）；技能内容来自主笔读的 80 份 SKILL.md、若干 README 和 ARS 的导师协议文件；论文的被引数取自 OpenAlex 当天数据，16 篇 2026 年的 arXiv 摘要主笔读了原文。没有安装、没有运行任何技能。
> 证据标注：`✔` 主笔亲自读到；`○` 只见仓库描述、搜索摘要或转述；`?` 未核实或没找到。
> 相关：[AI 辅导到底有没有用](./04-ai-tutoring-evidence.md)（给答案伤学习的实验证据）、[Agent 怎么和探究式学习结合](./05-agents-exploratory-learning.md)（ChatGPT / Claude / Gemini 学习模式的机制）、[中国的边界](./08-china-context.md)、[调研脚本](./playbook/README.md)、[原始数据](./data/socratic-scaffold/README.md)

## 1. 结论先行

1. **开源资产集中在三处，第 4 名起是断崖。** 香港大学的 [DeepTutor](https://github.com/HKUDS/DeepTutor)（68,563 星）是唯一的大型开源产品，自带苏格拉底技能、五级提示阶梯和"掌握度门控"；[Academic Research Skills](https://github.com/Imbad0202/academic-research-skills)（61,395 星）里的 `/ars-plan` 是现成的"苏格拉底式逐章规划"，每章先答 5 道必答题；[Jane Street 的 agent_skills](https://github.com/janestreet/agent_skills)（21,038 星）整个仓库只有一个技能，就是 `socratic-tutor`。第 4 名 1,172 星，第 20 名 45 星 ✔。
2. **"门控"做在哪一层，决定了它守不守得住。** [Lynote](https://github.com/lynote-ai/ai-study-agent) 做了一个 19 个模型、3,435 段对话的基准：学生要答案时，模型在学生尝试之前就把答案给出去的比例，不带规则是 95%，加了技能规则降到 12%，剩下的靠代码拒绝（技能里的每次调用都过 `tutor.py`，标成 `never` 的函数无论模型发什么都拒绝）✔。纯提示词能把问题压小，压不到零。
3. **来文说"这几篇刚好验证了可行性"——可行性是对的，但它点名的三个样本都不构成效果验证。** 医学写作导师那篇没有真实用户（"学员"和"导师"都由同一个模型扮演）；Critical Inker 只有 7 人的试点；SocraticAI 是三周课堂观察。真正的随机实验在别处，2026 年下半年出了至少 5 个，样本从 66 人到 400 人，结论是"脚手架有效，但用户觉得更费劲"（§9）✔。
4. **按场景看，编程类最成熟，科研类最少但已经有了。** 编程：从 6.86 万星的 DeepTutor 到 4 星的 `undergraduate-coding-tutor`，提示阶梯、代码剥离、学习日志都有现成写法。科研：ARS 的苏格拉底导师、`paper-tutor-skills`（58 星，中文研究生向，明写"不代生成研究想法、数据或原创结论"）、`craft-of-research`（46 星）、`MBA-thesis-writing-guidance`（13 星，有"选题闸门"）。阅读：多数是"费曼自查"加笔记生成 ✔。
5. **"产物沉淀"已经有四种做法，"双栏实时画布"没有现成的 Skill。** BloomTutor 把每个课题落成一个文件夹；`learn-codebase`、`hammer` 写学习日志；ARS 每轮对话抽 INSIGHT 攒成一个集合，再加 Material Passport；`smart-learn` 每学一步自动更新 Word 文档和 Mermaid 思维导图。最接近"右边画布"的是 `smart-learn` 的自动思维导图和 `literature-guide-read` 的导读页（判断）✔。
6. **中文 Skill 不缺，缺的是用户和产品。** BloomTutor、`oi.skill`、`quzhi-ai/deep-learning`、`daxue-zhidao`、`learn-like-a-pro`、`knowledge-wiki` 都是中文，全在 400 星以下；面向大学生的开源中文应用只找到"问学 Quest Academy"（3 星）和考研向的 EasyDS（45 星）。来文说的"空白"在供给侧成立，但 04、05 文档的教训是：坚持不给答案的产品，常见死法是没人用（Khanmigo 两年实验里中位学生只在约三分之一的练习日使用）✔。
7. **来文有 8 处事实要更正或补注**：两条引用互相放反了（[1] 是 Critical Inker，[2] 是医学写作导师）；Critical Inker 不是"实时"；SocraticAI 不是 VS Code 插件；"75%"指的不是"学会拆解"；知乎那篇文章里没有"状态机""双栏画布""留存率不在一个量级"（§8、§10）✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 题目 | 技能或开源产品的核心机制是"AI 不直接给答案 / 不代写，而是提问、给分级提示、要求用户先表现出思考，再解锁下一步"。四类都算：苏格拉底式提问、提示阶梯、掌握度或参与度门控、"讲给我听"式的费曼检验 |
| 入榜资格 | 仓库里有 SKILL.md，或者是能自己部署的应用 / 模型 / 研究代码，并且主笔在 SKILL.md 或 README 里读到了上述机制。只在描述里写了 socratic、正文是讲解或代写的，不进 Top 20，列在 §5.3 |
| 合集中的子技能 | 大仓库里只有对题的子技能入榜，标"合集中的子技能"，同一仓库只占一行；星数是仓库整体的，不是子技能自己的 |
| 怎么排 | 按 GitHub 仓库星数；同时列 fork 数。前三名的星 / fork 比在 8–15，第 8、9、11、14、17、18 名在 23–64，明显高于前者，都是 2026 年新建的仓库，星数成色主笔没法判断，读榜时要打折扣 |
| 闭源产品 | Socrat.ai、Socra、破卷（Socratopia）、Khanmigo 以及 ChatGPT / Claude / Gemini 的学习模式不参与排名，单列在 §7；Khanmigo 和三家学习模式的机制 05 文档已经核过，这里只引用 |
| 日期与数字 | 全部取自 2026-12-21 当天的仓库 API 和 OpenAlex；建仓一栏只写年月 |
| 只读 | 没有安装、没有运行任何技能；"门控做在哪一层"都是读文件得出的，不是实测 |
| 方法 | GitHub 搜索 148 组（两轮）合成候选池 1,901 个仓库 → 顺着引用和清单对账补进大仓库 → 入围 106 个、另复核 3 个撞名仓库 → 仓库 API 复核 → 列目录树数 SKILL.md → 读 80 份 SKILL.md，对榜上的再读正文和 README。论文用 OpenAlex 查 24 组、arXiv 搜索页查 9 组（共 33 组）。查询原文和原始结果在 [data/socratic-scaffold](./data/socratic-scaffold/README.md) |

## 3. Top 20

| # | 技能 / 产品 | 仓库 | 类型 | Stars | forks | 最后推送 | 建仓 | 许可证 | 场景 | 怎么"不给答案" | 状态与产物 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DeepTutor（内置 `socratic-tutor` 等技能） | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 开源产品 | 68,563 | 8,307 | 2026-12-21 | 2025-12 | Apache-2.0 | 综合：Chat、Quiz、Research、Solve、Mastery Path、Reading | 自带技能写"Teach by asking guiding questions instead of handing over answers"；数学教练技能有 5 级提示（0 只提问 → 4 直接答案）和升降级规则；`essay-feedback` 的硬规则是"不替学生重写"；README 记录 Guided Learning 有"hard per-type mastery gate"、Mastery Path 的模式会给工具上门，Learner 角色会锁掉部分学习功能 | 会话、知识库、掌握度证据都在服务端；技能用开放的 Agent Skills 格式，有不依赖 DeepTutor 的用法；94 个 SKILL.md，中英文 README |
| 2 | Academic Research Skills 的苏格拉底模式（`/ars-plan`、Socratic Mentor） | [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 合集中的子技能 | 61,395 | 4,661 | 2026-12-21 | 2026-02 | NOASSERTION | 科研：选题、逐章规划、文献 | 导师协议第一条是"Guide, don't draft"；每章开始前必须答 5 道必答题（结论章 3 道），至少两轮对话；每章先问一个"承诺问题"（例如"如果你是审稿人，你会先批评我的方法哪里"），后面再回头对照；苏格拉底模式"默认不生成"，10 轮不收敛就只总结用户自己说过的方向；按意图激活，任何语言都能触发 | 每轮抽 INSIGHT 攒成 INSIGHT Collection，产出 Chapter Plan；Material Passport 记录中间产物；同一套有 Codex 版（15,996 星） |
| 3 | `socratic-tutor` | [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 合集中的子技能（仓库里唯一的技能） | 21,038 | 1,456 | 2026-11-30 | 2026-11 | MIT | 综合：任何课题 | 先确认意图，一次性提问正常回答、不进导师循环；3–5 道诊断题定起点；一次只问一个问题，问完就停，不加提示；答错不给答案，改问更窄的问题，失败 2–3 次才直接讲，讲完立刻换角度再测；升级要有 2 次以上独立表现，其中至少 1 次是无提示回忆 | 技能地图 0–5 级，每次变化后在聊天里重画成 ASCII 进度条；间隔复习加最终评估 |
| 4 | `teach-back-evaluator`、`ai-socratic-dialogue-designer` 等 | [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | 合集中的子技能 | 1,172 | 159 | 2026-12-05 | 2026-03 | NOASSERTION | 课堂：给教师设计教学用，也给学生直接用 | `teach-back-evaluator` 让学生给 AI 讲，AI 扮演好奇的新手同伴挑漏洞；`ai-socratic-dialogue-designer` 设计多轮追问、追踪回答怎么漂移、区分真更新和讨好式让步；`adaptive-hint-sequence-designer` 设计逐级提示和"到底才给答案"的策略 | 多数子技能面向教师，产出的是教学设计而不是学习记录；503 个 SKILL.md |
| 5 | EduChat（教育对话模型） | [ECNU-ICALK/EduChat](https://github.com/ECNU-ICALK/EduChat) | 开源模型 | 974 | 111 | 2025-07-18 | 2023-06 | 无（README 徽章：代码 Apache-2.0，数据 CC BY-NC 4.0） | 综合：问答、作文批改、苏格拉底教学、情感支持 | 苏格拉底教学是训练进去的能力，不是外挂提示词（论文摘要）；README 里没有搜到 socratic / 苏格拉底 字样，具体提示词未读 ? | 模型权重在 Hugging Face；2025 年 7 月后没有推送 |
| 6 | `00-tutor-persona`、`03-research-methodology` 等 | [24kchengYe/human-skill-tree](https://github.com/24kchengYe/human-skill-tree) | 合集中的子技能 | 618 | 38 | 2026-03-25 | 2026-03 | NOASSERTION | 综合：K12 到职场，30 多个技能 | `00-tutor-persona` 是一套"Socratic Companion System"，含学习科学与动机科学的做法；`00-learning-how-to-learn` 有专门的 Socratic Teaching Mode；`03-research-methodology` 是研究方法教练 | 68 个 SKILL.md（一半是 app 目录下的副本）；2026 年 3 月后没有更新 |
| 7 | 人文学科写作伙伴 | [tizzy916/humanities-writing-companion](https://github.com/tizzy916/humanities-writing-companion) | 独立 Skill | 547 | 51 | 2026-09-22 | 2026-05 | NOASSERTION | 人文学科写作 | 部分对题：11 种模式里，选题和评审用苏格拉底式追问，但也提供"plan and draft arguments"；强调保留作者的声音和四层批评 | 单个 13,800 字节的 SKILL.md；有跨会话的项目记录 |
| 8 | AI Study Agent（`ai-tutor` 技能加基准） | [lynote-ai/ai-study-agent](https://github.com/lynote-ai/ai-study-agent) | 独立 Skill 加基准 | 514 | 8 | 2026-12-18 | 2026-11 | MIT | 备考：读用户自己的笔记，倒排到考试日 | 技能写"asks before it tells"，掌握与否按规则判定；权限写在一张表里，每次调用过 `tutor.py`，不该做的直接拒绝；基准用代码判分，不用模型 | 附 19 个模型 3,435 段对话的基准结果；有中文 README |
| 9 | `socrates-skill` | [bevibing/socrates-skill](https://github.com/bevibing/socrates-skill) | 独立 Skill | 414 | 17 | 2026-04-02 | 2026-04 | MIT | 综合：代码库、文档、PDF 都能当材料 | "Core Rule (ABSOLUTE)"：靠提问引导，从不直接给答案 | 无 |
| 10 | BloomTutor（`bloom-tutor`、`learn-feynman` 等 7 个技能） | [Li-Evan/BloomTutor](https://github.com/Li-Evan/BloomTutor) | 独立 Skill 加可自托管应用 | 385 | 49 | 2026-12-02 | 2026-03 | MIT | 综合：基于 Bloom 2 Sigma | "工作守则（不可违背）"；"我读完了 / 提交反馈"走决策树；难度按表现推进；`learn-feynman` 让用户讲、AI 扮好奇学生专挑含糊处 | 每个课题一个文件夹，全程中文 |
| 11 | Universal Diagnostic Tutor | [SenmuuuuW/universal-diagnostic-tutor-skill](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill) | 独立 Skill | 309 | 6 | 2026-11-11 | 2026-06 | MIT | 大学理工：STEM、编程、备考 | 先诊断学科、知识体系、子话题、前置知识和可能的缺口再教，"rather than acting as an answer-first homework bot"；有 Guardrails 一节 | 无 |
| 12 | SocraticLM（论文官方代码） | [Ljyustc/SocraticLM](https://github.com/Ljyustc/SocraticLM) | 研究原型代码 | 188 | 36 | 2025-03-11 | 2024-10 | 无 | 综合：个性化教学 | 用强化学习把模型训成苏格拉底式导师（NeurIPS 2024，OpenAlex 记 221 次被引）；不是提示词技能 | 附数据集 SocraTeach（名称来自论文搜索结果 ○） |
| 13 | `tutor`、`programming-tutor`、`math-tutor` | [cdmorozov/claude-tutors](https://github.com/cdmorozov/claude-tutors) | 独立 Skill | 171 | 12 | 2026-07-18 | 2026-05 | MIT | 综合、编程、数学 | 四种模式；"问题预算"优先级最高；"Guide the thinking, not the steps"；做题模式用提示阶梯 | 无 |
| 14 | `learn-codebase` | [ktaletsk/learn-codebase](https://github.com/ktaletsk/learn-codebase) | 独立 Skill | 128 | 5 | 2026-10-18 | 2026-01 | MIT | 编程：读懂一个代码库 | 自称"反 vibe-coding 技能"；用提问、挑战和主动回忆教代码库；建议关掉补全建议 | 学习日志：记录掌握度、安排复习，跨会话保留 |
| 15 | 学术辅导套件（`paper-research`、`paper-write` 等 5 个入口） | [cabbage2000-lab/paper-tutor-skills](https://github.com/cabbage2000-lab/paper-tutor-skills) | 独立 Skill | 58 | 9 | 2026-11-30 | 2026-07 | NOASSERTION | 科研：中文研究生向，选题到投稿 | "研究决策由用户作出"；写作入口明写"不代生成研究想法、数据或原创结论"，做的是搭大纲、分段共写、提炼摘要 | 25 个命令；内部流程和共享层 |
| 16 | Smart Learn | [HYH926/smart-learn](https://github.com/HYH926/smart-learn) | 独立 Skill | 52 | 0 | 2026-11-18 | 2026-06 | MIT | 阅读与费曼 | 费曼五步闭环：概念地图、费曼解释、自查 | 每学完一步自动更新 Word 文档和 Mermaid 思维导图（思维导图零依赖） |
| 17 | Knowledge Wiki | [MohsiChi/knowledge-wiki](https://github.com/MohsiChi/knowledge-wiki) | 独立 Skill | 48 | 1 | 2026-08-01 | 2026-06 | MIT | 阅读：论文、课程、书进 Obsidian | 工作流 C 是苏格拉底式学习；描述里写"它的苏格拉底对话式学习远优于直接解释" | Obsidian 知识库，启动时检测状态 |
| 18 | Craft of Research | [ctfysh/craft-of-research](https://github.com/ctfysh/craft-of-research) | 独立 Skill | 46 | 2 | 2026-12-19 | 2026-07 | 无 | 科研：找关键科学问题、研究规划 | 以《The Craft of Research》第五版的"研究即对话"为底，苏格拉底式引导；有"红线"一节 | 无；中英双语自动切换 |
| 19 | EasyDS | [ophiraShen/EasyDS](https://github.com/ophiraShen/EasyDS) | 开源应用 | 45 | 7 | 2025-05-23 | 2025-02 | 无 | 考研：数据结构 | 费曼学习法加多智能体协同，"引导学生主动讲解题目"，智能体按表现调整 | 无 SKILL.md；2025 年 5 月后没有更新 |
| 20 | 大学之道 | [sai-7i/daxue-zhidao](https://github.com/sai-7i/daxue-zhidao) | 独立 Skill | 45 | 1 | 2026-09-01 | 2026-08 | 无 | 综合：像课程一样一单元一单元学 | 只由用户手动调用；先联网研究主题、建技术地图，学习者选方向；有"不可违反的规则"一节 | 跟踪课程进度；标明兼容 opencode、claude-code、codex、pi、zcode、dsh |

## 4. 读榜要点

- **前三名各代表一种门控。** DeepTutor 把门控做在服务端（掌握度门控、按角色锁功能）；ARS 做在对话里，但有一套很细的协议（必答题、承诺问题、收敛信号）；Jane Street 只有一个 5,243 字节的文件，靠"问完就停""失败两三次才讲""升级要两次独立表现"这几条硬规则 ✔。
- **ARS 自己写了它的弱点。** README 的"已知限制"里有一条：意图误判时"苏格拉底导师总想收敛、总想交付（'要我写出来吗？'）"；还有一句"管道规则是 agent 遵循的协议，不是运行时保证"。这是纯提示词门控的通病，也是 Lynote 那组数字（95% → 12%）的由来 ✔。
- **Jane Street 这一个技能被抄了很多份。** `smashburger-dev/socratic-workshop`（31 星，加了提示阶梯和交互图）、`nuwaves/socratic-tutor`（10 星，加了持久化和复习计划）都沿用它的结构；照原版用即可，除非需要那两样扩展 ✔。
- **第 7 名只算半个。** 人文学科写作伙伴会替你起草论证，苏格拉底式追问只用在收紧研究问题和评审上。要"只问不写"的写作陪练，看第 21 名以后的 `sugeladi-skill`（"AI 只问不写，组装成句句都是你原话的初稿"）和 ARS ✔。
- **第 5 名是模型不是技能。** EduChat 把苏格拉底教学训练进了权重，仓库 2025 年 7 月后没有更新；想要同样效果，现在是拿通用模型加技能 ✔。
- **许可证。** 第 2、4、6、7、15 名 GitHub 没能识别许可证类型（NOASSERTION），第 5、12、18、19、20 名仓库里没有许可证文件，第 9 名之后的多数 MIT。商用前逐个打开 LICENSE 看。

## 5. 第 21 名往后，以及按手头的场景怎么选

### 5.1 第 21–35 名

| # | 技能 / 产品 | 仓库 | Stars | forks | 最后推送 | 许可证 | 场景 | 一句话 |
|---|---|---|---|---|---|---|---|---|
| 21 | `study-assistant-skills`（含 `study-feynman`） | [2362094903-ops/study-assistant-skills](https://github.com/2362094903-ops/study-assistant-skills) | 44 | 1 | 2026-08-08 | MIT | 考研、期末 | 按教材章节学；`study-feynman` 做费曼检验并出"章节掌握度报告"；中文 |
| 22 | 费曼导师 | [koukekoukej-glitch/feynman-tutor](https://github.com/koukekoukej-glitch/feynman-tutor) | 39 | 5 | 2026-05-18 | MIT | 阅读 | "不是讲课，是对话"；对话后分三层写笔记；中文 |
| 23 | OSTEP 苏格拉底助教 | [lmonkt/ostep-socratic-tutor](https://github.com/lmonkt/ostep-socratic-tutor) | 33 | 11 | 2026-03-11 | 无 | 操作系统课 | 主分支放提示词，demo-full 分支放完整实现；没有 SKILL.md；中文 |
| 24 | Supertutor | [cskwork/supertutor-skill](https://github.com/cskwork/supertutor-skill) | 32 | 5 | 2026-12-04 | MIT | 综合 | 费曼加苏格拉底，"teach to mastery, never vague"；按请求分类决定模式 |
| 25 | Socratic Workshop | [smashburger-dev/socratic-workshop](https://github.com/smashburger-dev/socratic-workshop) | 31 | 2 | 2026-12-14 | MIT | 综合 | Jane Street 结构加提示阶梯和交互式 HTML 图 |
| 26 | socratui | [nodo-labs-uk/socratui](https://github.com/nodo-labs-uk/socratui) | 30 | 3 | 2026-12-11 | NOASSERTION | 终端 | 技能地图持久化、靠提问做间隔复习、导出 Anki 卡；没有 SKILL.md |
| 27 | `agent-tutor-skill` | [Bhala-Srinivash/agent-tutor-skill](https://github.com/Bhala-Srinivash/agent-tutor-skill) | 25 | 2 | 2026-03-01 | MIT | 综合 | "won't let you fake understanding"；FSRS 间隔复习、零提示测验 |
| 27 | Learn（Socratic coding tutor） | [deniz-miro/claude-learn-skill](https://github.com/deniz-miro/claude-learn-skill) | 25 | 3 | 2026-05-15 | MIT | 编程 | 给"用 AI 写代码但不懂自己写了什么"的人；先问你怎么想，跨会话跟踪 |
| 27 | Socratic | [y9san9/socratic.ai](https://github.com/y9san9/socratic.ai) | 25 | 1 | 2026-06-27 | 无 | 综合 | 专门写了"用户逼模型给答案时怎么办"一节 |
| 30 | `dsa-tutor` 等 11 个教练 | [Far-200/think-before-code](https://github.com/Far-200/think-before-code) | 21 | 4 | 2026-09-07 | MIT | 算法题 | "withholds solutions until genuine struggle has happened"；有熔断规则，按根因记错 |
| 31 | Research Advisor Kit | [WizerdBaChe/research-advisor-kit](https://github.com/WizerdBaChe/research-advisor-kit) | 19 | 1 | 2026-12-10 | NOASSERTION | 科研 | 五道阶段闸门（先定位卡在哪、先核实再断言……） |
| 32 | OI.SKILL | [FlashingChen/oi.skill](https://github.com/FlashingChen/oi.skill) | 16 | 1 | 2026-08-05 | MIT | 信息学竞赛 | 8 条"硬规则（Harness）"：一次只问一个、绝不给最终答案、错了不直接纠正；跨会话记忆；中文 |
| 33 | 苏格拉底追问挖稿 | [martinachain/sugeladi-skill](https://github.com/martinachain/sugeladi-skill) | 15 | 0 | 2026-07-13 | MIT | 写作 | "AI 只问不写"；素材齐了才许组稿（收工 gate）；把被用户打回的教训沉淀成规则库；中文 |
| 34 | MBA 论文写作指导 | [stephenlzc/MBA-thesis-writing-guidance](https://github.com/stephenlzc/MBA-thesis-writing-guidance) | 13 | 2 | 2026-08-21 | MIT | 学位论文 | "选题闸门"、五章制；"不代写、不编造数据或文献"；中文 |
| 35 | ClinTutor-R1 | [Zhitao-He/ClinTutor-R1](https://github.com/Zhitao-He/ClinTutor-R1) | 13 | 1 | 2026-05-02 | 无 | 临床教学 | ICML 2026 Spotlight 论文代码 |

### 5.2 按场景选（判断）

| 你要做什么 | 先看 | 备选 |
|---|---|---|
| 做一个"引导而不代劳"的通用导师 | Jane Street `socratic-tutor`（5 KB，规则清楚，好改） | `socrates-skill`（414 星，最简版）、Universal Diagnostic Tutor（先诊断）、DeepTutor 的内置技能 |
| 做"读懂一个代码库 / 学会自己写的代码" | `learn-codebase`（128 星，有学习日志） | `claude-learn-skill`、[CodeTrain](https://github.com/InferHaven/agent-skills)（7 星，学员自己写每一行，agent 只给小步骤和提示，有本地课程页）、`undergraduate-coding-tutor`（4 星，一次填一个空） |
| 做"科研选题 → 文献 → 写作"的陪练 | ARS 的 `/ars-plan` 和 Socratic Mentor | `paper-tutor-skills`（中文）、`craft-of-research`、Research Advisor Kit、`MBA-thesis-writing-guidance`（选题闸门） |
| 做"论文论证逻辑"的陪练 | Critical Inker 的系统提示词（论文附录，按论证图提问，禁止直接纠正） | 人文学科写作伙伴、`sugeladi-skill` |
| 做"深度阅读 + 费曼复盘" | BloomTutor 的 `learn-feynman`、`study-feynman` | `smart-learn`（自动思维导图）、Knowledge Wiki（Obsidian）、[literature-guide-read](https://github.com/Liangzhen-Chen/literature-guide-read)（10 星，把论证画成导读页） |
| 要"状态机 + 落盘"的现成写法 | Lynote（权限表 + `tutor.py` 拒绝）、ARS（Material Passport） | `hammer`（learner folder，"Refusal and evaluation"一节）、`learn-like-a-pro`（4 星，学习手册加 `state.json`）、[Study_via_AI](https://github.com/lowellran/Study_via_AI)（6 星，描述里明写"状态机驱动""外部状态解耦"） |
| 想直接部署一个产品 | DeepTutor（Apache-2.0，仍在日更） | BloomTutor（可自托管）、[问学 Quest Academy](https://github.com/YJLZSL/quest-academy)（3 星，开源引导式学习应用，中文） |

### 5.3 不设门控、但同在一个场景里的（不进 Top 20）

| 仓库 | Stars | forks | 最后推送 | 是什么 | 为什么不进榜 |
|---|---|---|---|---|---|
| [JushBJJ/Mr.-Ranedeer-AI-Tutor](https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor) | 29,514 | 3,228 | 2025-09-30 | 可配置的 GPT-4 导师提示词（深度、学习风格、语气） | 没有许可证；以讲解为主，没有"先思考再解锁"的机制 ○ |
| [bevibing/tutor-skills](https://github.com/bevibing/tutor-skills) | 1,477 | 136 | 2026-02-28 | 把 PDF、文档、代码库变成 Obsidian 学习库，再做测验 | `tutor` 技能是"诊断 → 出题 → 判分讲解"，题目里不给提示，但不是苏格拉底式引导；同作者的 `socrates-skill` 在榜上 |
| [FeijiangHan/PaperForge](https://github.com/FeijiangHan/PaperForge) | 932 | 35 | 2026-12-20 | 论文精读提示词和技能（中英文） | 替你重建作者思路、讲解方法，属于"AI 讲给你听" |
| [ZeKaiNie/universal-examprep-skill](https://github.com/ZeKaiNie/universal-examprep-skill) | 705 | 52 | 2026-12-04 | 备考教练，14 个技能 | 以授课和题源溯源为主，不设门控 |
| [SYuan03/Skill-Anything](https://github.com/SYuan03/Skill-Anything) | 357 | 15 | 2026-09-26 | 任何材料 → 测验、闪卡、间隔复习的学习包 | 课程生成，不设门控 |
| [alchaincyf/feynman-skill](https://github.com/alchaincyf/feynman-skill) | 336 | 83 | 2026-12-08 | "费曼视角"思维顾问 | 是人格化顾问，用费曼的视角回答你的问题，不是不让你抄的导师 |
| [xingtaxueshu/literature-review-skills](https://github.com/xingtaxueshu/literature-review-skills) | 135 | 7 | 2026-11-02 | 五个文献综述技能，中文 | 只有"收紧综述问题"一个技能带访谈式提问，其余是替你做综述 |
| [GeminiLight/gen-mentor](https://github.com/GeminiLight/gen-mentor) | 134 | 24 | 2026-10-23 | WWW 2025 Oral 论文 GenMentor 的官方代码 | 目标导向的学习规划，不涉及"不给答案" |
| [ArnaudGuiovanna/tutor-mcp](https://github.com/ArnaudGuiovanna/tutor-mcp) | 124 | 17 | 2026-12-17 | 把任意 LLM 变成智能导学系统的 MCP 服务器 | 是 MCP 工具，不是 Skill；没有 SKILL.md |

科研自动化那一大类（替你做综述、写论文的技能包）星数最高，但方向相反——K-Dense 的 scientific-agent-skills（61,202 星）、Galaxy-Dawn 的 claude-scholar（6,232 星）、WenyuChiou 的 ai-research-skills（758 星）、lingzhi227 的 agent-research-skills（505 星）、KalarisLabs 的 research-agent-skills（316 星）都是"AI 替你干"。在科研技能包里，"逼你想"目前只有 ARS 一家做进了主流（○，均只见仓库描述和目录树）。

## 6. 门控做在哪一层：五种做法和各自的漏洞

| 层 | 做法 | 代表 | 漏洞 |
|---|---|---|---|
| 代码层 | 每次工具调用过一个脚本，标成"绝不做"的函数无论模型发什么都拒绝 | Lynote 的 `tutor.py` ✔ | 用户换一个工具就绕开了；2026 年一个 132 人的实验里，苏格拉底加全上下文的 AI 助手评分最低、改用外部通用 LLM 的比例最高（差异未达显著）✔ |
| 代码层加裁判模型 | 非 LLM 的策略核心读可信的学习状态，给每轮定一个 8 级提示阶梯的上限；确定性检测器把解法代码剥掉；另一个 LLM 当裁判逐条检查高风险回复 | arXiv 2608.12292（已部署的系统，摘要）✔ | 论文自己排出一串"过度帮助阶梯"：从直接漏解法，到点名 bug，到过度引用常识，修一层露出下一层 |
| 参与度门控 | 第二个模型把用户最近一条回复判成"实质"或"非实质"，攒够 3 次才解锁草稿，草稿从不自动插入 | 医学写作导师（JMIR 2026）✔ | 论文自己写"有决心的用户用最低限度的实质回复就能满足门控" |
| 对话内状态 | 技能地图 0–5 级每次变化后重画在聊天里；或把学习日志写到文件 | Jane Street `socratic-tutor`；`learn-codebase`；`hammer` ✔ | 新开会话就清零（除非写文件）；用户说"直接告诉我"，挡不挡仍靠提示词 |
| 纯提示词 | "Core Rule (ABSOLUTE)""一次只问一个""错两次才讲" | `socrates-skill`、`oi.skill`、大多数独立技能 ✔ | Lynote 基准：有规则仍有 12% 提前给答案，"先提问再回答"是所有模型最难守的一条（最好的模型 6 例守住 6 例，Claude Haiku 5.5 只守住 2 例）✔ |

和方法论绑定的三种常见模板，入榜的技能几乎都在用：Paul 和 Elder 的六类苏格拉底问题（澄清、追问假设、追问理由和证据、换视角、追问后果、追问问题本身）——ARS 有一份专门的框架文件，Critical Inker 也引它 ✔；"每章 5 道必答题"式的章节门（ARS）✔；费曼式的"你讲我挑"（BloomTutor、`study-feynman`、GarethManning 的 teach-back）✔。

## 7. 闭源与半开放的参照物

| 产品 | 谁做的 | 怎么"不给答案" | 开放程度 |
|---|---|---|---|
| Socrat.ai | PedagogyFutures（波士顿，501(c)(3) 非营利），面向初高中到大学入门课 | Cases：和 2–8 个"知道不同事实、想要不同东西"的 AI 角色对话，交建议和反思；Write：教练指出段落、提问、解释规则，"doesn't rewrite their work"，教师可看草稿是怎么写的 | 闭源网页应用；教师免费，学校版每年 1,500 美元起；另有 Build（AI 写代码、学生做规划）和 Learn（2027 年冬季试点）✔ |
| Socra | hisocra.com | 先起草目标和里程碑，再用苏格拉底提问让你回忆、解释、比较；自适应追问；把会话变成总结、笔记和"基于你自己推理的产物"；可分享"定制的苏格拉底导师"而不是答案 | 闭源；网页、iOS、安卓；官网有中文版页面，应用界面语言未核实 ? ✔ |
| 破卷（Socratopia） | socralab 等 | "Learn any book with AI companions who teach the way Socrates did"；730 多本免费教材、7 种语言 | 桌面应用（macOS、Windows）；公开仓库只有 2 星、没有源码，是否开源未核实 ?；中文社区有若干衍生技能（`craft-your-textbook` 46 星：把教材加工成"AI 老师能拿去上课的教学蓝本"）✔ |
| Khanmigo；ChatGPT、Claude、Gemini 的学习模式 | Khan Academy；OpenAI；Anthropic；Google | 分级提示、防刷提示、苏格拉底提问——都是提示级软约束，可随时切回 | 05 文档已核（○）；Khanmigo 两年随机实验见 04 文档 |
| CodeHelp | 奥克兰大学 Paul Denny 等 | 带护栏的编程课答疑工具，不直接给解法（Koli Calling 2023，OpenAlex 记 437 次被引） | 未找到公开代码 ? ✔ |
| 医学写作导师 | Auro del Giglio（巴西 FMABC），单作者 | 见 §8 | 网页版免费、无付费墙；1.0.0 版代码存档在 Zenodo（记录号 22048400，CC BY 4.0）；逐字系统提示词和分类器基准在论文附件里 ✔ |
| Critical Inker | MIT Media Lab（Hugenroth、Danry、Maes） | 见 §8 | 未找到公开代码；分析管线的确切系统提示词在论文附录 ✔ |

## 8. 来文点名的样本与引用：逐条核对

| 来文说法 | 原文是什么 | 结论 |
|---|---|---|
| 引用 [1] arxiv 2604.07167 是"医学 / 科研论文苏格拉底导师" | 这篇是 **Critical Inker: Scaffolding Critical Thinking in AI-Assisted Writing Through Socratic Questioning**，2026-04-08 提交 | 错位 |
| 引用 [2] PMC13851087 是 Critical Inker | 这篇是 **Socratic AI Writing Tutor With an Automatic Engagement Gate for Medical Researchers: Development Study**，JMIR Formative Research 2026-12-09 发表，2026-11-30 接收 | 错位 |
| "2026 年底学界刚公开的科研写作脚手架系统" | 时间对：接收 11 月 30 日，发表 12 月 9 日 | ✔ |
| "参与度门控……第二个裁判模型判定至少 3 次实质性思考回答后才解锁，且绝不自动替换正文" | 第二个模型是 gpt-4o-2024-08-06，每条回复判"实质 / 非实质"，每个模块攒够 3 次才能出草稿；草稿单独呈现供作者接受和修改，"never inserted automatically" | ✔ |
| "8 个模块" | Results、Methods、Introduction、Discussion、Abstract、Title and Keywords、Journal Selection、Final Review；按研究设计对齐 CONSORT、STROBE、CARE、PRISMA | ✔ |
| "刚好验证了……可行性" | 结论原文："a technical feasibility demonstration, not a behavioral guarantee"；"Whether this friction produces pedagogical benefit is an empirical question this study does not answer"；演示里"学员"和"导师"都由 Claude Opus 4.8 生成，"no real users were involved"，作者自己指出单一模型扮演双方带有循环性 | 机制可行 ✔；效果没有验证 |
| Critical Inker "实时拆解草稿" | 原文："Critical Inker provides no feedback while typing"——写完点分析才跑三段管线（抻出论证图、逐条评估逻辑、苏格拉底介入）；系统提示词"strictly forbids direct correction"；试点 7 人（可视化反馈 3 人、苏格拉底 4 人），没有学习效果测量 | "实时"不对；其余 ✔ |
| "SocraticAI（VS Code 集成版）……状态追踪和护栏" | 论文（arXiv 2512.03501，COMPUTE 2025 最佳实践 track）描述的是一个网页平台：认证、每日 8 次查询上限、必须提交"当前理解 / 已尝试的做法 / 代码片段"、多段提示、RAG 接课程材料、反思与升级给教师；部署在印度 Ashoka University 的 CS-1102 课 | 全文没有 VS Code；是平台 |
| "Deployed 研究显示 2–3 周内超 75% 的使用者能从模糊提问转向结构化拆解" | 原文是两件事："within 2–3 weeks" 出现从模糊提问到精确提问的转变（定性观察）；"Approximately 75% of participants consistently provided reflective responses"；没有报告人数 | 数字被安到了另一件事上 |
| Socrat.ai "非营利教育组织……Socrat Write、Socrat Cases" | 见 §7 | ✔ |
| Socra "支持中文界面" | 官网页面有中文版（hreflang 标了 zh） | 网站 ✔；应用界面 ? |
| 知乎文章（引用三次） | 《AI 赋能高校教师科研能力提升 · 培训讲义》，2026-08-02，中山大学黄华威教授的培训整理，讲的是 Claude Code / Opencode 加 Academic Research Skills 等科研技能包 | 文章支持"让 AI 反问你，而不是直接给你答案""苏格拉底对话模式 /ars-plan""AI 是副驾驶，不是机长"；**没有**"状态机""双栏对照 UI""留存率完全不在一个量级" |
| "国内停留在通用聊天套壳和 K12 拍照搜题" | 国内商业产品里有学而思学习机的"小思 AI"苏格拉底式讲题（05 文档 ○）；开源的中文技能见 §13 | "没有产品"不对；"研究生和职场层没有成熟开源工具"成立 |

## 9. 论文：高被引的，和 2026 年下半年新出的随机实验

### 9.1 高被引（OpenAlex 被引数，2026-12-21）

| 被引 | 年份 | 论文 | 和本题的关系 |
|---|---|---|---|
| 437 | 2023 | CodeHelp: Using Large Language Models with Guardrails for Scalable Support in Programming Classes（Koli Calling） | 编程课里"带护栏"的答疑 |
| 279 | 2023 | EduChat: A Large-Scale Language Model-based Chatbot System for Intelligent Education | 苏格拉底教学训练进模型 |
| 233 | 2023 | MathDial: A Dialogue Tutoring Dataset with Rich Pedagogical Properties Grounded in Math Reasoning Problems | 真人导师对话数据集 |
| 221 | 2024 | SocraticLM: Exploring Socratic Personalized Teaching with Large Language Models（NeurIPS） | 第 12 名的论文 |
| 221 | 2025 | ChatGPT as a cognitive crutch: Evidence from a randomized controlled trial on knowledge retention | 用 AI 时成绩更好、撤掉后更差，和 04 文档的结论一致 |
| 221 | 2024 | Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise（预印本） | 给真人导师配 AI，04 文档已引 |
| 188 | 2026 | Scaffolding critical thinking with generative AI: Design principles for integrating large language models in higher ed | 设计原则 |
| 184 | 2025 | Enhancing Critical Thinking in Education by Means of a Socratic Chatbot | 苏格拉底聊天机器人 |
| 146 | 2024 | AutoTutor meets Large Language Models: A Language Model Tutor with Rich Pedagogy and Guardrails（L@S） | 教学法加护栏的导师 |
| 87 | 2025 | Investigating the effects of an LLM-based Socratic conversational agent on students' academic performance and reflective thinking in higher education（Computers & Education） | 高校里的效果研究 |
| 64 | 2024 | Can Language Models Employ the Socratic Method? Experiments with Code Debugging（SIGCSE） | 代码调试里的苏格拉底提问基准 |
| 22 / 6 / 0 | 2025–2026 | 来文点名的三篇：SocraticAI、Critical Inker、医学写作导师 | 新，被引还少 |

### 9.2 2026 年下半年 arXiv 上的实验（摘要主笔读过，全文未读）

| arXiv | 设计 | 结果 |
|---|---|---|
| 2610.01518 Engage-to-Unlock | N=398，四组：纯人写、普通聊天机器人、先投入再解锁、按时间解锁 | 解锁组把功夫从"评估 AI 的输出"挪回"自己写"，总时长不变，评估效率最高；"先投入再解锁"是一种有益的摩擦 |
| 2611.20061 Turning Errors into Successes | 预注册，400 名成人，出错后四种处理 | 苏格拉底导师组自己解掉了 64% 的错误，后测比"看通用或个性化讲解"高 0.24 SD；觉得更有趣、更不挫败，但耗时接近两倍；"个性化讲解"并不比"直接看答案"强 |
| 2610.30945 Metacognitive Scaffolds | 297 名知识工作者，594 篇文章 | 脚手架（定目标、拆任务）提升写作质量，撤掉后短期迁移仍在，三天后回忆更好；**但被脚手架的人觉得 AI"没那么有用、更费脑力"** |
| 2607.03303 Reflective Dialogue or Prompt Refinement | 研究生课程，66 人 6 周干预，52 人后续用无约束 LLM | 苏格拉底引导组后续学习增益更高，之后用普通 LLM 时更倾向"为理解而提问"；也觉得导师效率低 |
| 2609.23958 When AI Tutors Speak | 预注册，在线 MBA 86 人 | 有结构的导师高 6.63 分（p=.007）；语音和文字对学习无差别，语音成本是 2.8 倍 |
| 2612.14610 Trust and Reliance | 40 名研究生 | 苏格拉底提问的 agent：信任上升，**感知易用性显著下降**，依赖度没变 |
| 2609.29995 Guardrails or Roadblocks? | 132 名学生，四种 AI 助手 | 苏格拉底加全上下文的那组评分最低，改用外部通用 LLM 的比例最高（未达显著）——护栏可能把人推走 |
| 2607.19371 Scaffolding Collapse | 5 个学科、5 种红队攻击策略 | 学生持续施压时导师会逐步放弃引导（"脚手架坍塌"）；在 Qwen3-8B 上做对齐后坍塌率仍降到 32% |
| 2607.22996 HeuristicEdu | 797 段中文儿童科学对话（来自在线平台） | 没对齐的 Qwen-72B 脚手架有效率 0%、关键词泄漏 96.7%——模型再大也不会自己变苏格拉底 |
| 2607.21306 AI Assistants Overassist | 三个领域的模拟基准 | LLM"老师"比人类介入更早、更频繁，更爱给完整解法而不是有针对性的提示 |
| 2610.04825 DICE | 把"要不要介入"和"说什么"拆开 | 过度介入率降到接近零，平均少 3–4 轮 |
| 2610.22949 An AI Agent That Does Not Tutor | 8 个版本、40 多次脚本模拟 | 只探测不教学的 agent；LLM 会通过表扬、用词、长度、节奏"漏出"评判，把禁止的表扬词列出来反而表扬更多 |
| 2608.12292 Withhold the Answer | 已部署系统 | 见 §6 |

## 10. 对来文判断的更正

1. **"这些样本刚好验证了可行性"——可行性从来不是问题，效果和留存才是。** 04 文档里的土耳其实验（普通版闭卷 −17%，护栏版无差异）早就说明"不给答案"做得出来；2026 年的新实验说明它有效，但用户觉得更费劲，还会有人走掉 ✔。
2. **"纯 Prompt 容易被一句'别废话直接告诉我'攻破"——对，而且有数。** Lynote 的基准是 95% 对 12%；ARS 的 README 自己记着导师"总想交付"；"脚手架坍塌"那篇量化了持续施压下的退化。但解法不是只有"状态机或双模型"：代码层拒绝（Lynote）、策略核心加裁判（2608.12292）、参与度门控（JMIR）是三种不同代价的做法 ✔。
3. **"双栏对照 UI 会让留存率完全不在一个量级"——没有证据，方向可能相反。** 现有实验里，加了脚手架的用户普遍觉得工具更难用、更低效，哪怕效果更好；132 人的实验里护栏最强的那组外流最多。画布能不能救留存，要自己测 ✔。
4. **"方法论兵器库是差异化机会"——它已经是标配。** ARS 有六类问题框架和每章必答题；human-skill-tree 有 30 多个技能；GarethManning 有 503 个。真正稀缺的是两样：守得住的门（代码层），和让人愿意留下来的体验 ✔。
5. **"海外实验室跑通的样本"——Top 20 里近一半出自中国团队或中文作者。** DeepTutor 是香港大学，EduChat 是华东师大，SocraticLM 是中科大，BloomTutor、`paper-tutor-skills`、`craft-of-research`、`oi.skill`、`sugeladi-skill` 都是中文仓库 ✔。

## 11. 落选与撞名

| 仓库 | Stars | 为什么落选 |
|---|---|---|
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,202 | 177 个"AI 科学家"技能，只有 `scientific-critical-thinking` 沾边（评估证据质量，不是导师）✔ |
| [zhangtianruiwork-droid/Maoxuan-Changzheng](https://github.com/zhangtianruiwork-droid/Maoxuan-Changzheng) | 472 | 把《毛选》方法论做成对话协议，有"苏格拉底式反问"，但对象是分析局面，不是学习 ✔ |
| [genkovich/sdd](https://github.com/genkovich/sdd) | 280 | 12 个"苏格拉底技能"用于澄清开发需求，不是教学 ✔ |
| [RunzheYang/SocraticAI](https://github.com/RunzheYang/SocraticAI) | 261 | 2023 年的项目，多个 AI agent 互相对话解题；和 Ashoka 的论文同名，不是一回事 |
| [Jekudy/grillme-skill](https://github.com/Jekudy/grillme-skill) | 97 | 深度访谈技能（俄语），目的在于把需求问全 ✔ |
| [giancarloerra/SocratiCode](https://github.com/giancarloerra/SocratiCode) | 3,401 | 代码库检索工具，名字带 Socratic |
| [YujxZJCN/teaching-skills](https://github.com/YujxZJCN/teaching-skills) | 53 | ARS 的"教学侧姊妹仓库"，给教授做课程设计和学生辅导记录，不是学习者 facing ✔ |
| 撞名：Socratic Models（Google 2022，862 次被引，多模态组合）、SocREval、Maieutic-Prompting、SOCRATIC QUESTIONING（Amazon，推理提示法） | — | 都是推理提示技术或别的东西，论文搜索里排最前 ✔ |
| 撞名：`socratic-tutor` 至少有 6 个同名仓库 | — | Jane Street 的、DeepTutor 内置的、nuwaves 的、Rayhaan1345 的、Mumbai AI Lab 的、gpoesia 的（2020 年的数学提问项目），读的时候认仓名 |

## 12. 难点与现实差异

1. **星数集中在两个"顺带有"的大仓库里。** DeepTutor 和 ARS 的主业都不是"不给答案"：前者是个大而全的学习平台，后者是替你写论文的流水线，苏格拉底只是其中一种模式。专门做这件事的仓库，最大的是 Jane Street 那个 5 KB 的文件。
2. **小技能的星数成色存疑。** 榜上第 8、9、11、14、17、18 名的星 / fork 比在 23–64，而前三名是 8–15；都是 2026 年新建、几百星、个位数 fork。这个比例本身不说明什么，但和"从社交媒体来的一波星"相符（判断）。
3. **"技能"很薄，能力在模型和提示词里。** Jane Street 5 KB、DeepTutor 的苏格拉底技能 1.9 KB、`socrates-skill` 3 KB。评价它们等于评价"通用模型 + 几条规则"，换个模型表现就变——Lynote 的基准正是为了量这件事。
4. **版本漂移快。** DeepTutor 一年里从 1.0 到 1.7.6，门控（Guided Learning、Mastery Path）是 2026 年 6–9 月才加的；上个月的评测到这个月可能就不对了。
5. **平台绑定。** ARS 是 Claude Code 插件（另有 Codex 版）；`learn-codebase` 用 AskUserQuestion 工具；`ProjectSchola` 用 hooks。换 agent 要改。
6. **中文技能几乎没有评测。** 只有 `learn-like-a-pro` 在描述里写了"12 场景 60 断言 eval 基准（with_skill 100% vs baseline 74.4%）"，Lynote 的基准是英文的。中文语境下"用户逼模型给答案"的守门率没人测过 ?。
7. **"不代写"和"帮写"的边界各家不一样。** ARS 的 plan 模式不写、full 模式从头写到尾；人文学科写作伙伴选题时问、正文可以代写；`paper-tutor-skills` 搭大纲、分段共写。选之前先决定你要哪一档。

## 13. 中国特殊情况

- **K12 是红线，来文选的大学生、研究生、职场正好避开。** 08 文档：学科类 AI 培训基本关门，空间在非学科和亲子动手。榜上面向小初高的只有 `xixi-tutor`（7 星，生成学习笔记，不设门控）和 `oi.skill`（16 星，信息学竞赛）；"问学"是开源的中文引导式学习应用，只有 3 星 ✔。
- **境外学习模式在大陆用不了，供给缺口是真的。** 05 文档：ChatGPT、Claude、Gemini 的学习模式都不能官方使用。能本地跑的替代就是榜上这些技能加任意模型。
- **国产模型在"守门"上的表现有数可查。** Lynote 的基准里有 9 个便宜模型（经 OpenRouter）：带规则时 Qwen3.8 Flash 46/47、DeepSeek V4.1 Flash 45/47、GLM-5.3 41/45、MiniMax M3.1 Flash 33/46；最难的"先提问再回答"一条，最好的模型也只守住 6 例里的 6 例，Claude Haiku 5.5 只守住 2 例 ✔。
- **中文技能清单（全在 400 星以下）**：BloomTutor（全程中文）、`oi.skill`、`quzhi-ai/deep-learning`、`daxue-zhidao`、`learn-like-a-pro`、`knowledge-wiki`、`smart-learn`、`paper-tutor-skills`、`sugeladi-skill`、`MBA-thesis-writing-guidance`、`study-assistant-skills`、`feynman-tutor`、`ostep-socratic-tutor`；ARS 的苏格拉底模式按意图激活，中文可直接触发 ✔。
- **破卷（Socratopia）在中文社区有热度，但不是开源的。** 公开仓库只有 2 星、没有源码；衍生的"造书"技能 `craft-your-textbook` 有 46 星。它证明中文用户愿意为"苏格拉底老师"付费或传播，但代码拿不到 ✔。
- **科研诚信是产品红线。** ARS 有两道"完整性闸门"和引用核验；知乎讲义把"研究问题定义、方法设计、结果解读、学术诚信"列为不可外包。做"写作陪练"可以，做"选题闸门"可以，替写不行 ✔。
- **数据出境。** 这些技能都要把课件、论文、笔记发给模型 API；国内模型的合规风险低，用海外模型要看学校和单位的规矩（知乎讲义也这么提醒）✔。

## 14. 未能核实的部分

- 没有安装、没有运行任何技能；"门控守不守得住"只有 Lynote 一家自己测过，其余都是读文件得出的。
- Lynote 的基准是它自己设计和运行的，主笔没有复核它的判分脚本。
- EduChat 的苏格拉底教学具体怎么做（提示词还是微调数据）没有读；README 里搜不到相关字样。
- ARS 的许可证 GitHub 没识别出来，主笔没有打开 LICENSE 文件；GarethManning、human-skill-tree、人文学科写作伙伴、`paper-tutor-skills` 同。
- DeepTutor 的"hard per-type mastery gate"只见于 README 的版本说明，没有读源码确认它的判定逻辑。
- 2026 年的 arXiv 论文只读了摘要，样本、效应量、预注册信息以摘要为准。
- Socratopia 是否开源、Socra 应用是否支持中文、CodeHelp 有没有公开代码、Critical Inker 有没有代码，都没找到。
- 大合集（GarethManning 503 个、K-Dense 177 个、human-skill-tree 68 个）只按关键词筛了子技能，没有逐个读。
- 候选池 1,901 个仓库里，主笔细看了星数较高的约 150 个；1 星以下的长尾没有逐个读描述。

## 15. 用过的搜索词

| 类别 | 组数 | 代表查询 |
|---|---|---|
| 命名（技能会叫什么） | 55 | `socratic tutor skill`、`socratic questioning skill`、`guided inquiry skill`、`learning coach skill`、`productive struggle`、`cognitive forcing function`、`khanmigo clone`、`tutor copilot`、`study mode skill`、`"do not give the answer" tutor`、`"refuses to" answer tutor` |
| 来源（在什么场景里） | 25 | `socratic programming tutor`、`codehelp`、`socratic writing tutor`、`research writing coach`、`socratic medical tutor`、`feynman technique skill`、`intelligent tutoring system open source`、`llm tutor guardrails` |
| 中文 | 15 | `苏格拉底 skill`、`苏格拉底式 教学`、`引导式 教学 skill`、`不直接给答案`、`费曼 skill`、`论文 精读 skill`、`思维脚手架`、`科研写作 导师` |
| 相邻 | 9 | `socraeval`、`socraticlm`、`jill watson`、`khanmigo`、`"learning mode" claude`、`ai study mode` |
| 第二轮补的三个场景（科研、阅读、学习科学） | 16 | `"research advisor" skill`、`"argument map" skill`、`"paper reading" skill`、`"close reading" skill`、`"active recall" skill`、`"zone of proximal development" skill`；第二轮另补了 16 组命名：`hint-only tutor`、`"refuses to write" code tutor`、`maieutics tutor`、`socratopia`、`educhat`、`khanmigo system prompt`，已计入第一行。表里的组数只数搜仓库名的查询；文件名限定的一律记在"代码"一行 |
| 代码（文件名限定） | 24 | `filename:SKILL.md socratic`（16,416 条命中，只拿到前 50 条）、`filename:SKILL.md "do not give the answer"`、`filename:SKILL.md "never give the answer"`、`filename:SKILL.md khanmigo`、`filename:SKILL.md "productive struggle"`、`filename:SKILL.md 苏格拉底`、`filename:SKILL.md 科研 选题` |
| README | 4 | `"socratic tutor" in:readme`、`"engagement gate" in:readme` |
| 论文（OpenAlex，按被引排） | 24 | `"socratic" AND ("tutor" OR "teaching") AND ("large language model" OR "LLM")`、`"cognitive forcing function"`、`"cognitive offloading" AND … ("learning" OR "students")`、`"productive friction"`、`"desirable difficulty"`、`"Tutor CoPilot"`、`"CodeHelp"`、`"Khanmigo"` |
| 论文（arXiv 搜索页，按日期排） | 9 | `socratic tutor`、`socratic debugging`、`cognitive offloading AI tutor learning`、`productive friction`、`scaffolded LLM tutor` |
| 网页 | — | 通用网页搜索用得很少，Socra 官网是搜出来的；其余网址要么是来文给的，要么从 GitHub 和论文的搜索结果里读到。知乎文章、三篇论文、socrat.ai、hisocra.com 的原文用 curl 和网页阅读工具抓取后自读，网页搜索的结果没有落盘 |
| 对账 | — | 顺着知乎文章找到 `Imbad0202/academic-research-skills`；顺着 Jane Street 技能的衍生仓库说明找到 `janestreet/agent_skills`；用 `socratopia`、`academic-research-skills`、`scientific-agent-skills`、`claude-scholar` 四个仓名直接搜，补进科研技能包那一类 |
