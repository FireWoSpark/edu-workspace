# 01 · GitHub 榜单：AI 教育开源项目实测排名

> 数据快照：2026-12-14，星数经 GitHub 仓库 API 逐个核对（非搜索页估算）。
> 证据标注：`✔` 主笔亲自核对；`○` 子代理读原文或搜索摘要（见 `_raw/`）；`?` 未核实。
> 相关：[技术栈](./02-tech-stack.md) · [Agent 与探索式学习](./05-agents-exploratory-learning.md) · [总览](./README.md)

## 1. 结论先行

1. **初步清单里的 10 个仓库都真实存在，但只有 4 个能进"AI 辅导产品"前十。** 另外 6 个（OpenTutor 211 星、BloomTutor 370 星、TeachMeCoding 246 星、SelfSemester 124 星、Freelingo 364 星、Companion-Space 1,000 星）是 2026 年新出现的小项目，星数在 100–1,000 区间，被清单"凑数"进了 Top 10。
2. **榜单必须分两张看。** "用 AI 来教/学"（A 榜）和"学 AI 本身"（B 榜）是两类完全不同的东西，初步清单把它们混在了一起。B 榜头名（12.5 万星）比 A 榜头名（6.7 万星）还高。
3. **A 榜前三名代表了三种完全不同的路线**：DeepTutor（个人学习工作台，功能极全）、OpenMAIC（多代理课堂，重"上课体验"）、Mr. Ranedeer（一段提示词，**已停止维护**）。
4. **2026 年的新趋势是"学习型 agent harness"和"技能包"**：learnharness 10 月才建仓、两个月 1.78 万星；大量项目以 Claude Code / Codex 的 skill 或插件形态发布，而不是独立 App。
5. **星数 ≠ 教学质量。** 没有任何一个上榜项目公布了独立的学习效果实验。星数反映的是开发者关注度。

## 2. 方法与局限（先说清楚榜单怎么来的）

| 项 | 做法 |
|---|---|
| 检索 | 约 120 组 GitHub 搜索（topic 搜索 + 名称/描述关键词搜索，含中英文），去重后覆盖 **3,600+ 个仓库** |
| 排序 | 对候选逐一调用仓库 API 取精确星数、许可证、最近提交时间、语言构成 |
| 入榜标准（A 榜） | 主要目的是帮助人学习，**且 AI/大模型是核心组件**（纯背单词、纯刷题类不入 A 榜） |
| 入榜标准（B 榜） | 主要目的是教人学会 AI/机器学习/大模型 |

**已知局限：**

- OpenMAIC 一个 topic 都没打，纯 topic 搜索会漏掉它。所以榜单是"多轮关键词兜底"的结果，仍可能有漏网的高星项目。
- README 正文检索噪音过大（返回的都是 awesome-list），没有采用。
- 星数会被营销、刷星、"套壳转发"影响。learnharness 建仓不到 9 周就有 2,093 个 fork、417 个未关闭 issue、488 个未关闭 PR（仓库 API 给的 905 是 issue 与 PR 合计）。PR 数接近 issue 数，说明有大量外部提交，质量没有核实过。

## 3. A 榜：AI 辅导 / 学习产品 Top 10（2026-12-14）

| # | 仓库 | 星数 | 一句话定位 | 许可证 | 创建 / 最近提交 | 优点 | 不足 |
|---|---|---|---|---|---|---|---|
| 1 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) | 67,274 | Agent 原生的个人学习工作台：对话、测验、研究、可视化、掌握路径、阅读 | Apache-2.0 | 2025-12 / 2026-12 | 几乎每周发版（一年从 v0.2 到 v1.7.7）；自带模型密钥即可用；对国产模型支持最全；有论文（arXiv:2604.26962） | 功能过载，新手上手成本高；414 个未关闭的 issue / PR；教学策略没有强制 |
| 2 | [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) | 47,183 | 多代理互动课堂：AI 老师、助教、同学讲课、讨论、辩论、板书 | MIT | 2026-03 / 2026-12 | 课堂体验最完整；可导出 PPT / 离线 HTML / 视频；可内网部署；国内厂商模型全支持 | 以"讲授"为主，不是苏格拉底式；多代理编排复杂，成本高 |
| 3 | [JushBJJ/Mr.-Ranedeer-AI-Tutor](https://github.com/JushBJJ/Mr.-Ranedeer-AI-Tutor) | 29,519 | 一段可定制的 GPT-4 辅导提示词 | 无 | 2023-03 / **2025-09（已停止维护）** | 极低门槛；历史上影响最大 | README 顶部写着 DISCONTINUED；核心卖点是按"学习风格"定制——这是已被实证否定的学习迷思（见 03 文档） |
| 4 | [amosblomqvist/learnharness](https://github.com/amosblomqvist/learnharness) | 17,839 | 学习型 agent harness：测量→规划→教学→练习，命题式知识图谱跨会话 | AGPL-3.0 | 2026-10 / 2026-12 | 教学闭环设计最清晰；系统提示词可见可改；本地存储；桌面端三平台 | 太新（不到 9 周）；未关闭 issue 417 个、PR 488 个；AGPL 对商用不友好 |
| 5 | [mengxi-ream/read-frog](https://github.com/mengxi-ream/read-frog) | 10,713 | 浏览器扩展：AI 翻译网页/字幕 + FSRS 闪词卡 | GPL-3.0 | 2025-04 / 2026-12 | 语言学习"顺便学"的形态；20+ 模型供应商 | 不是辅导，是翻译工具加复习 |
| 6 | [JimmyLv/BibiGPT-v1](https://github.com/JimmyLv/BibiGPT-v1) | 6,302 | AI 音视频一键总结与对话（B 站 / YouTube） | GPL-3.0 | 2023-02 / 2026-11 | 学习内容消费入口 | v1 开源版功能有限；总结 ≠ 学习 |
| 7 | [echo-loop/Echo-Loop](https://github.com/echo-loop/Echo-Loop) | 5,184 | 英语精听 App：精听、跟读、盲听、复述、间隔复习 | 自定义 | 2026-05 / 2026-12 | 国内高校教师参与设计；训练流程完整 | 仅英语听说；Flutter 移动端形态 |
| 8 | [umlx5h/LLPlayer](https://github.com/umlx5h/LLPlayer) | 4,889 | 语言学习视频播放器：双字幕、AI 字幕、实时翻译 | GPL-3.0 | 2025-01 / 2026-11 | Windows 桌面，本地 Whisper | 工具型，无课程 |
| 9 | [flypythoncom/python](https://github.com/flypythoncom/python) | 4,225 | Python 挑战课程：AI 编程 agent 来教，`verify.py` 判定是否过关 | 自定义 | 2012（转型）/ 2026-11 | **用执行结果做客观判定**，是"不靠大模型评分"的好范例 | 星数多为早年积累；仅 Python |
| 10 | [DozenTwelve/Papermorph](https://github.com/DozenTwelve/Papermorph) | 3,151 | 一个 agent 技能：把教材变成可交互网页课、绘本电影、纪录片 | MIT | 2026-10 / 2026-12 | 全静态网页、无服务器；练习"判数学不判字符串" | 内容生产工具，不是辅导系统 |

**第 11–25 名（简表）**：learnhouse 2,547（开源学习平台，每课带 AI 助教）· PageLM 2,088（开源 NotebookLM）· llamatutor 2,055 · skid-homework 2,022（作业解题器，典型"答案贩卖机"）· classroomio 1,758 · inno-agent 1,744（三层记忆的学习代理）· Study-Mate 1,662 · engram 1,500 · LinguaCafe 1,499 · ChatTutor 1,334 · education-agent-skills 1,147 · **Companion-Space 1,000** · EduChat 975（华东师大教育对话模型，2025-07 后未更新）· tutor-gpt 938 · AI-Xue 913（高中 AI 教材）。

**初步清单中的其余项目**：BloomTutor 370 · Freelingo 364 · TeachMeCoding 246 · OpenTutor 211 · SelfSemester 124。它们的教学法声明都不错（见 03 文档），只是体量小、维护人数少（TeachMeCoding 和 SelfSemester 各只有 11 个 fork）。

### 三个"看着像但其实不该进 A 榜"的高星项目

| 仓库 | 星数 | 为什么不入 A 榜 |
|---|---|---|
| byoungd/up | 71,447 | 一本面向成人的开放书《人生进阶指南》，不是软件。但值得注意：有专章"使用 AI 学习一切"和"想陪孩子学习的家长"入口——**家长想学这件事，7 万星是一个旁证** |
| cuixueshe/earthworm | 11,331 | 开源版只是整句打字练习，没有 AI。团队已另做商业产品 Julebu（句乐部），AI 家教在收费版里。典型的"开源核心 + 商业增值" |
| virgiliojr94/book-to-skill | 40,314 | 把书变成 agent 技能，定位是知识工作不是学习 |

## 4. B 榜：学 AI 的课程与教程 Top 10

| # | 仓库 | 星数 | 内容 | 特点 | 最近提交 |
|---|---|---|---|---|---|
| 1 | [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 125,354 | 21 课生成式 AI 入门 | 微软出品，多语言，持续更新 | 2026-12 |
| 2 | [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) | 109,938 | 用 PyTorch 从零实现 ChatGPT 类模型 | 最经典的"从零构建"教程 | 2026-12 |
| 3 | [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 92,795 | 12 周 26 课经典机器学习 | 配套测验 | 2026-12 |
| 4 | [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) | 89,874 | 《从零开始构建智能体》 | 中文，2025-09 才建仓即冲到第 4 | 2026-12 |
| 5 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85,715 | LLM 学习路线 + Colab | 路线图式 | 2026-02 |
| 6 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 83,192 | AI 工程从零 | 2026-03 建仓 | 2026-12 |
| 7 | [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 83,117 | 18 课 AI agent 入门 | 2024-11 建仓，一年多即 8.3 万 | 2026-12 |
| 8 | [d2l-ai/d2l-zh](https://github.com/d2l-ai/d2l-zh) | 82,995 | 《动手学深度学习》中文版 | **2024-07 后未更新** | 2024-07 |
| 9 | [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) | 81,643 | 从 0 到 1 复现一个 Claude Code 类 agent harness | 折射 2026 年"学 agent 工程"的热度 | 2026-11 |
| 10 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 80,773 | 提示工程指南 | 资源汇总 | 2026-03 |

**B 榜其他值得注意的**：openai-cookbook 77,895 · minimind 76,836（两小时训一个 64M 大模型）· microsoft/AI-For-Beginners 71,812 · karpathy/nanoGPT 65,570 · huggingface/agents-course 36,420 · datawhalechina 的 happy-llm 35,311、self-llm 32,975、easy-vibe 20,658（Vibe Coding 101）· anthropics/courses 23,753 · harvard-edge/cs249r_book 30,469 · fastai/fastbook 25,561 · karpathy/nn-zero-to-hero 26,464 · DataTalksClub/llm-zoomcamp 7,890。

**两个反面教材**：

- **Avik-Jain/100-Days-Of-ML-Code（52,097 星）2023-12 后没再更新**；**d2l-zh 2024-07 后没更新**。B 榜里有相当一部分是"历史积星"。
- **Anil-matcha/Open-Generative-AI（38,856 星）已经改成了"无审查 AI 图片视频生成器"**，和当初被 star 时完全不是一回事。引用"XX 万星课程"时必须看现在的 README。

## 5. 相邻基础设施（不是教育产品，但做教育产品会用到）

| 类别 | 项目 | 星数 | 说明 |
|---|---|---|---|
| 笔记→学习 | lfnovo/open-notebook | 42,843 | 开源 NotebookLM |
| 间隔重复 | ankitects/anki | 33,485 | FSRS 已内置于 Anki 23.10+ `○` |
| 间隔重复算法 | open-spaced-repetition/fsrs4anki | 4,160 | FSRS 算法起点；ts-fsrs / py-fsrs / rs-fsrs 多语言实现 |
| LMS | openedx/openedx-platform | 8,271 | Open edX |
| LMS | oppia/oppia | 7,044 | 互动式探究课 |
| 工具协议 | ankimcp/anki-mcp-server | 608 | 让 AI 读写 Anki |
| 3D 建模 | ahujasid/mcp-for-blender | 38,826 | MCP 控制 Blender，"AI + 3D"工作流的基础件 |

## 6. 从榜单里能读出什么

| 观察 | 证据 | 对我们的含义 |
|---|---|---|
| **"自带模型密钥 + 本地优先"是主流** | DeepTutor、OpenMAIC、learnharness、Companion-Space、SelfSemester 全是 BYO-key | 个人用户不愿被平台锁死；但**家庭场景恰恰不适合让家长自己配密钥**，这是空白 |
| **国产模型兼容已成标配** | OpenMAIC 明确支持豆包、混元、Kimi、GLM、小米 MiMo 等；DeepTutor 支持豆包、智谱、千帆、通义 | 国内做产品不缺开源底座 |
| **"掌握门槛"开始出现** | DeepTutor v1.4.5："Guided Learning 重建为带硬性分类掌握门槛的 agent 循环" | 初步调研里设想的"不达标不放行"已有工程实现可参考 |
| **"家长/监护人账号"刚刚出现** | DeepTutor v1.6.3 加入 learner/guardian 账号 | 说明头部项目意识到了监护需求，但只是权限区分，没有"家长共学" |
| **执行验证被当成卖点** | flypython 的 `verify.py`、TeachMeCoding 的"按运行结果评估" | 与学习科学里"不要让大模型判卷"的结论一致 |
| **多代理课堂证据最弱** | OpenMAIC 星数第 2，但研究只报告了 500+ 学生 10 万条记录的规模，未见学习增益 RCT `○` | 别被星数误导成"多代理 = 更有效" |
| **"作业解题器"类很有市场** | skid-homework 2,022 星 | 与 Khanmigo 实验的结论互证：给答案的产品有人用，不给答案的没人用 |

## 7. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 星数高 ≠ 教学有效 | 没有任何一个上榜项目公布了独立的学习效果实验。OpenMAIC 论文只报告了 500+ 学生 10 万条记录的规模 `○` |
| 星数第 3 的项目已停更 | Mr. Ranedeer 2025-09 后无提交，README 顶部写着 DISCONTINUED ✔ |
| "开源"不等于"能商用" | learnharness、Freelingo 是 AGPL-3.0；read-frog 是 GPL-3.0 另售商业授权 ✔ |
| 开源核心可能是"阉割版" | earthworm 的开源版没有 AI，AI 家教在收费的 Julebu 里 ✔ |
| 面向技术用户 | 头部项目都要自己配模型密钥；DeepTutor 功能极多；都不适合普通家长直接用 |
| 高星 ≠ 现在还是那个项目 | Open-Generative-AI 已改成"无审查图片视频生成器" ✔；多个课程仓库两年未更新 ✔ |
| 新项目的星数波动大 | learnharness 建仓不到 9 周 1.78 万星、2,093 个 fork；未关闭 issue 417 个、未关闭 PR 488 个 ✔ |

## 8. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 国产模型兼容是标配 | OpenMAIC、DeepTutor 都支持豆包、通义、Kimi、智谱、混元等 ✔；直接可用已备案模型，满足登记要求 |
| 中文项目活跃 | datawhalechina（hello-agents 8.98 万星、happy-llm 3.5 万星、self-llm 3.3 万星）、Companion-Space、Study-Mate、OpenTutor、TeachMeCoding 等 ✔ |
| 中国用户的入口在微信 / 飞书 | DeepTutor 支持微信扫码登录，有飞书群 ✔；OpenMAIC 技能包可被 OpenClaw、WorkBuddy 调用 ✔ |
| 没有任何国内学习平台的官方 MCP 服务器 | 未见公开信息 `?` |
| 榜单不能直接当选型依据 | 国内做产品先看许可证（避开 AGPL）、再看能否接已备案模型、再看是否支持家长 / 监护人账号 |

## 9. 对初步清单的更正

| 初步清单说法 | 核实结果 |
|---|---|
| "Top 10 Open-Source AI Education Projects" | 10 个都存在，但 6 个星数在 100–1,000，真实排名在 15 名以外；漏掉了 learnharness、read-frog、BibiGPT、Echo-Loop、LLPlayer、Papermorph 等 |
| OpenMAIC "turns any topic or PDF into a full classroom" | 属实 ✔ |
| DeepTutor "GraphRAG/LightRAG knowledge bases" | 属实，且可选 LlamaIndex / PageIndex / GraphRAG / LightRAG 四种引擎 ✔ |
| OpenTutor "block-based adaptive learning workspace" | 属实，211 星 ✔ |
| BloomTutor "modeled after Bloom's 2-Sigma problem" | 属实，370 星；但"2 sigma"本身被高估（见 03） ✔ |
| Companion-Space "19 AI tutors, 5 sandbox worlds, FSRS" | 属实，1,000 星 ✔ |
| Freelingo "CEFR study plans, voice conversations" | 属实，364 星；闪卡用 SM-2 而非 FSRS ✔ |
| TeachMeCoding "evaluates learners based on actual code execution results" | 属实，246 星；但 README 自己警告 agent **不是沙箱**，有文件/网络/命令权限 ✔ |
| SelfSemester "Rust and Tauri" | 属实，124 星 ✔ |
| Generative AI for Beginners "100k+ stars" | 实为 125,354 ✔ |
