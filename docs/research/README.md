# AI 教育深度调研

> 调研日：2026-12-14。工作区此前为空，本目录是全部产出。
> 怎么读：先看下面的"十条结论"，再按"问题 → 文档"表跳转。每份文档开头都有"结论先行"，结尾都有"难点与现实差异"和"中国特殊情况"。
> 新增需求"AI 教育最新政策分析"见 [09 文档](./09-policy-latest-analysis.md)。
> 后续新增："从 Prompt 到 Skill 到 Agent"的教程盘点见 [11 文档](./11-prompt-skill-agent-tutorials.md)，"用 AI 解决自己的问题"的开源 Use Case 见 [12 文档](./12-solve-own-problem-usecases.md)（调研日 2026-12-17、12-18，证据由主笔直接核对）。
> "按问题看"的四张榜单（算命、万能下载、热门领域、Skill / Plugin 市场）见 [13 文档](./13-problem-first-usecases.md)；音乐专题（练习音乐、吉他弹唱、AI 音乐创作）见 [14 文档](./14-music-practice-guitar-ai-creation.md)（调研日 2026-12-18，子代理检索后由主笔复核）。
> 这些调研是怎么做出来的（AI Agent 与 LLM 如何协作的教程）见 [15 文档](./15-how-the-agent-research-works.md)；调研用过的全部脚本与子代理提示词在 [playbook/](./playbook/README.md)。
> UI 设计（做界面的 Skill Top 10、风格说明与展示、模板、设计理念）见 [16 文档](./16-ui-design-skills-and-style-resources.md)（调研日 2026-12-18，子代理检索后由主笔复核）。
> 历史汉字字体、古代诗词与 AI 创作的三张 GitHub 榜单见 [17 文档](./17-chinese-historical-fonts-poetry-and-ai-creation.md)（调研日 2026-12-18；字体榜由主笔完成，另两张由子代理检索后复核）。**汉字怎么和 3D 打印结合**（用不同的汉字做 3D 打印和图案编排）也见 17 文档 §9–§11（增补日 2026-12-20；主笔直接完成，没有运行任何建模工具，也没有打印）。
> 按模型收集热门作品与高复用 Prompt（Claude、GPT‑6.3 Astra、MiniMax H3）见 [18 文档](./18-model-hot-works-and-prompts.md)（调研日 2026-12-18；来源逐条核实、50 条真实样本，未派子代理；取数脚本在 [playbook-prompt-collection/](./playbook-prompt-collection/README.md)，数据在 `data/prompt-collection/`）。
> 3D 打印方向的 GitHub 仓库 Top 10 见 [19 文档](./19-3d-printing-github-top-repos.md)（调研日 2026-12-19，主笔直接完成，全部数字经仓库 API 复核）。
> Logo 与 VI（品牌视觉）设计的 Skill Top 10，以及"颜色、图案怎么和主题匹配"的 Skill Top 10，见 [20 文档](./20-logo-and-vi-design-skills-top-10.md)（调研日 2026-12-19，主笔直接完成，全部数字经仓库 API 复核；没有运行任何技能，成品质量未实测）。
> OpenMAIC 搭配 OpenBMB 的开源模型做私有部署（模型怎么配、哪些能预先生成、要什么配置）见 [21 文档](./21-openmaic-with-openbmb-local-models.md)（调研日 2026-12-19，主笔读了源码、文档和 issue；没有部署、没有跑模型，配置档位是估算）。
> 用 Top 10 UI 设计 Skill 做出来的开源网页模板、anti-slop UI 设计 Top 10、humanizer 写作技能 Top 10 见 [22 文档](./22-web-templates-anti-slop-ui-humanizer-top-10.md)（调研日 2026-12-19，主笔直接完成，103 个仓库的数字经 API 复核；没有运行任何技能，也没有打开模板看渲染效果）。
> EDU Topic Feeds（怎么搭、同类项目 Top 10、信息源 Top 10）见 [23 文档](./23-edu-topic-feeds-plan-projects-and-sources.md)（调研日 2026-12-20；规划部分是判断；49 个仓库的数字经 API 复核，151 个信息源网址当天实测；没有部署任何项目）。同日补读了 Edu AI Builders 目录站是怎么采集内容的，更正了"没有教育类专做的项目"这条结论；晚上带代理重测了取不到的 67 个信息源，只多了 eSchool News 一个能用。
> 实操用例（照着做就能复现的）在 [use-cases/](../use-cases/README.md)：01 下载 X 账号的视频推文，以 @aimusheng 为例（实测日 2026-12-20，不登录下载了 5 条视频，脚本和示例都在里面）。
> Prompt 与 Skill 的管理、调试、评分方案（四种搭法对比、统一数据模型、许可策略、Prompt 四关评分、Skill 六层评分、调试时间线、六期路线；并逐条核对另一份"Prompt 聚合网站手册"引用的事实）见 [24 文档](./24-prompt-skill-manage-debug-score-plan.md)（调研日 2026-12-20；点名的 28 个仓库数字经 API 复核；没有运行任何评测工具）。资源清单的表格版在 `data/prompt-skill-hub/`。
> 帮助创建 Skill 的界面工具（官方入口、桌面管理器、带界面的构建器、评测界面，以及和 24 号方案怎么接）见 [25 文档](./25-skill-creation-ui-tools.md)（调研日 2026-12-20；43 组搜索、341 个候选，入榜 21 个仓库的数字经 API 复核，README 原文读了 21 个；没有安装、没有运行任何工具）。
> 非开发者怎么创建 Skill（现在有没有向导式、表单式的创建器；"结构化技能源 → 编译成 SKILL.md"的方案设计，Gen UI 放在哪一档，评测怎么嵌进向导）见 [26 文档](./26-nondev-skill-creation-design.md)（调研日 2026-12-20；前半是核实的事实，后半是方案设计，没有写代码、没有做原型）。
> 制作视频的通用工具 Top 10、视频制作 AI 技能 Top 10、开源 AI 视频工作室 Top 10，以及三张榜的比较和推荐（判断）见 [27 文档](./27-video-making-tools-ai-skills-studios-top-10.md)（调研日 2026-12-21，主笔直接完成，73 组检索、1,001 个候选，106 个入围仓库的数字经 API 复核，40 个 README 开头和 17 个 SKILL.md 读了原文；没有安装、没有运行任何工具）。原始数据在 [data/video-making/](./data/video-making/README.md)。
> AI FDE（前线部署工程师）相关的网站 Top 20（放宽到 30 个）与 GitHub 开源内容 Top 10 见 [28 文档](./28-ai-fde-sites-and-github.md)（调研日 2026-12-21；主笔直接完成，164 个候选网址逐个请求、96 个页面读了轮廓，48 个仓库的数字经 API 复核；没有买课、没有订阅、没有运行任何仓库；搜索工具限流后的退路是 [playbook](./playbook/README.md) 里的 `13`，原始结果在 `data/ai-fde/`）。
> 抽取 CSS / 设计样式的 Agent Skill Top 10（从网页、截图、代码、Figma 把样式提取成 CSS 变量、令牌、DESIGN.md 或新技能），以及"抽取并复刻"的克隆类、不是 Skill 的工具、抽好的成品库，见 [29 文档](./29-extract-css-skills-top-10.md)（调研日 2026-12-21，主笔直接完成，95 组 GitHub 搜索、1,112 个候选，111 个仓库的数字经 API 复核，91 份 SKILL.md 读了原文；没有安装、没有运行任何技能；原始数据在 [data/extract-css-skills/](./data/extract-css-skills/README.md)）。
> "不给答案、逼你自己想"的 AI 导师（苏格拉底式提问、分级提示、掌握度 / 参与度门控、费曼式检验）的 Agent Skill 与开源产品 Top 20，以及门控做在哪一层、闭源参照物、对来文引用的逐条核对，见 [30 文档](./30-socratic-scaffold-skills-open-source-top-20.md)（调研日 2026-12-21，主笔直接完成，148 组 GitHub 搜索、1,901 个候选，109 个仓库的数字经 API 复核，80 份 SKILL.md 和 16 篇论文摘要读了原文；没有安装、没有运行任何技能；原始数据在 [data/socratic-scaffold/](./data/socratic-scaffold/README.md)）。
> 像 WeduBoard（写写画画就能出题的教师白板）这样的开源项目有哪些，见 [31 文档](./31-weduboard-similar-projects-top-10.md)（调研日 2026-12-21 至 12-22，主笔直接完成，152 组 GitHub 搜索、2,093 个候选，128 个仓库的数字经 API 复核，128 份 README 读了开头，WeduBoard 另读了规划文档、设计文档和一处源码；没有安装、没有运行任何项目；原始数据在 [data/teacher-whiteboard-exam-tools/](./data/teacher-whiteboard-exam-tools/README.md)）。
> 获取小红书与 X（Twitter）内容的工具各 Top 10，见 [32 文档](./32-xhs-twitter-content-fetch-tools-top-10.md)（调研日 2026-12-22，主笔直接完成，67 组 GitHub 搜索、978 个候选，127 个仓库的数字经 API 复核，118 份 README 读了开头，另读了 X 的两版服务条款、X API 价目、小红书用户服务协议和两家 robots.txt，并做了四项不带登录的检查；没有安装、没有运行任何仓库；原始数据在 [data/xhs-twitter-fetch-tools/](./data/xhs-twitter-fetch-tools/README.md)）。
> 演唱会现场视频这类特殊素材怎么剪（整体规划、怎么并进 `oil-oil/video-editor` 技能、处理特殊场景问题的开源仓库 Top 10），以及对另一个 AI 关于"开源剪映"和 Bruce Springsteen 现场视频剪法的三段回答的逐条核对，见 [33 文档](./33-live-concert-video-editing-plan-video-editor-and-top-10.md)（调研日 2026-12-22，主笔直接完成，78 组 GitHub 搜索、1,240 加 132 个候选（合并去重后 1,360 个），120 个仓库的数字经 API 复核，116 份 README 读了开头，另读了 `video-editor` 的 SKILL.md 和 7 个脚本、9 份许可原文和《著作权法》三条；没有安装、没有运行任何工具，也没有改动 `video-editor`——它不在本机，并入方案是设计而不是已经做好的功能；原始数据在 [data/live-concert-video-editing/](./data/live-concert-video-editing/README.md)）。

## 十条结论

1. **初步清单要改。** 10 个仓库都真实存在，但只有 4 个能进"AI 辅导产品"前十；其余 6 个是 100–1,000 星的新项目。真实排名分两张榜："用 AI 来教/学"第一是 DeepTutor（6.7 万星），"学 AI 本身"第一是微软的生成式 AI 入门课（12.5 万星）。→ [01](./01-github-top-repos.md)
2. **技术不是问题。** 事实标准是 Python（FastAPI）+ Next.js + 自带模型密钥，开源底座一周能跑起来；模型成本每学生每月 1–30 元。真正的差异化在三处：确定性校验（代码执行 / 实物测试）、掌握门槛、家长可见的记忆层。→ [02](./02-tech-stack.md)
3. **"2 sigma"被高估，但有三件事证据很硬**：提取练习 + 间隔复习；按熟练度管理认知负荷；有引导的探究。被削弱的：学习风格、成长型思维、"家长盯作业有用"。→ [03](./03-learning-science.md)
4. **AI 辅导的证据是分裂的，差别在设计不在模型**：给答案伤学习（闭卷 −17%）；精心设计的引导有效（+0.31 SD）；坚持不给答案但难用的没人用（Khanmigo 两年 +0.06 SD）；"AI 增强真人"最可靠。常被引用的 g≈0.86 已撤稿，可信值约 0.4–0.5。→ [04](./04-ai-tutoring-evidence.md)
5. **探索式学习要 agent 化，靠的是结构而不是提示词。** 头部"学习模式"全是可切换的系统指令。推荐"掌握门槛 + 确定性校验 + 记忆调度"做骨架；多代理角色只用在"被教的对象"和"家长可见性"上。→ [05](./05-agents-exploratory-learning.md)
6. **3D 打印与 AI 的最佳结合点是"AI 写参数化代码、孩子改参数"**，不是文生 3D 模型。成本已不是门槛（家庭 1,200–3,900 元），安全（排放、烫伤）和"打印排队打断迭代"才是。→ [06](./06-maker-3d-printing.md)
7. **评价用"作品 + 过程证据 + 讲解"三件套**，AI 只给初审建议。49 个分龄项目全部锚定已有课程或工具，其中 11 个是亲子共学。→ [07](./07-assessment-projects-by-age.md)
8. **中国的边界很清楚**：学科类 AI 培训基本关门；空间在"非学科 + 家长陪同 + 动手实践"（"家长陪同"是对"禁止小学生独自使用"的解读，政策原话里没有这几个字）；学习机市场已同比下跌 21%；家长"支持但怕失控"，一半在自学，但只有一半定了规则。→ [08](./08-china-context.md)
9. **政策走完"部署 → 定规矩 → 扩全学段 → 立素养标准 → 收口防偏"五步。** 最新一份是 2026-12 中办国办的基础教育意见，基调词变成"稳慎推进人工智能应用"，同时强调"动手实践""从网络虚拟世界走向真实生活""积极开展家长培训"。→ [09](./09-policy-latest-analysis.md)
10. **建议从"AI 引导的亲子动手项目 + 家长共学端"入手**，用开源底座先做 6 周验证；不做学科辅导、不做硬件、不做"AI 陪伴"人设。→ [10](./10-feasibility-entry-points.md)

## 问题 → 文档

| 你提的问题 | 文档 | 里面有什么 |
|---|---|---|
| 1. GitHub Top 10 | [01-github-top-repos.md](./01-github-top-repos.md) | A 榜 / B 榜各前十、相邻基础设施、初步清单逐条更正 |
| 2. 用什么技术 | [02-tech-stack.md](./02-tech-stack.md) | 头部项目技术栈对照、六类选型对比、建议架构 |
| 3. 教学理论与研究 | [03-learning-science.md](./03-learning-science.md) | 20 行"理论 → 机制 → 证据强度"总表、10 条被削弱的流行说法 |
| 3'. AI 辅导到底有没有用 | [04-ai-tutoring-evidence.md](./04-ai-tutoring-evidence.md) | 8 个随机实验、元分析缩水链、风险证据、能下与不能下的结论 |
| 4. 怎么和 Agent 结合做探索式学习 | [05-agents-exploratory-learning.md](./05-agents-exploratory-learning.md) | 头部产品做法、五种架构对比、"探索—制作—分享—反思"各环节的 Agent 角色 |
| 5. 怎么结合 3D 打印等学科 | [06-maker-3d-printing.md](./06-maker-3d-printing.md) | 教学法对比、安全、两档预算、软件对比、AI 结合点成熟度、一个增强循环、跨学科案例 |
| 6. 怎么评价、分龄项目 | [07-assessment-projects-by-age.md](./07-assessment-projects-by-age.md) | 素养框架对照、评价方法对比、分龄总表、49 个项目 |
| 中国特殊情况 | [08-china-context.md](./08-china-context.md) | 合规矩阵、硬门槛清单、市场、家庭数据、成本 |
| **新增：最新政策的变化 / 侧重 / 方向** | [09-policy-latest-analysis.md](./09-policy-latest-analysis.md) | 15 份文件逐份分析（14 份主笔亲读）、七维度变化对照、五个方向判断、国际对照 |
| 6'. 可行性、从哪入手 | [10-feasibility-entry-points.md](./10-feasibility-entry-points.md) | 9 个切入点评点与评分、分阶段路线、止损条件、待拍板事项 |
| **新增：从 Prompt 到 Skill 到 Agent 怎么学** | [11-prompt-skill-agent-tutorials.md](./11-prompt-skill-agent-tutorials.md) | Top 20 网站、Top 10 教程仓库、分阶段读法、Skill 素材库、对流行说法的更正 |
| **新增：用 AI 解决自己的问题，有哪些开源 Use Case** | [12-solve-own-problem-usecases.md](./12-solve-own-problem-usecases.md) | Top 10 仓库、"能做什么 × 三种形态"对照、按场景扩展清单、对课程的含义（判断） |
| **新增：按问题看——算命、万能下载、热门领域、Skill / Plugin 市场** | [13-problem-first-usecases.md](./13-problem-first-usecases.md) | 算命 / 占卜仓库 Top 10（含监管口径）、万能下载 Top 10、热门领域 Top 20、同类网站 Top 10、Skill / Plugin 市场 Top 10、对子代理报告的更正 |
| **新增：音乐——练习音乐、吉他弹唱、AI 音乐创作** | [14-music-practice-guitar-ai-creation.md](./14-music-practice-guitar-ai-creation.md) | 练琴 / 吉他弹唱仓库 Top 10、AI 辅助练习 Top 8、AI 音乐创作仓库 Top 10、网站 Top 10、对子代理报告的更正 |
| **新增：调研是怎么做出来的（Agent 与 LLM 协作教程，附代码）** | [15-how-the-agent-research-works.md](./15-how-the-agent-research-works.md) | 九个阶段的决策复盘、模型记错的 9 个例子、13 个子代理的成本与更正、失败与退路速查表；配套脚本与提示词在 [playbook/](./playbook/README.md) |
| **新增：做 UI 设计的 Skill，以及设计风格、模板、理念从哪参考** | [16-ui-design-skills-and-style-resources.md](./16-ui-design-skills-and-style-resources.md) | UI 设计 Skill Top 10、三个自带风格库的技能（hallmark 50 个主题、huashu-design 92 种、ui-ux-pro-max 80 种）、风格参考类仓库 Top 10、四类网站资源、风格名词表、对子代理报告的更正 |
| **新增：历史汉字字体、古代诗词，以及用 AI 做这两类创作** | [17-chinese-historical-fonts-poetry-and-ai-creation.md](./17-chinese-historical-fonts-poetry-and-ai-creation.md) | 历史汉字字体仓库 Top 10、"来自古代"的字体与古文字字形资源 Top 10、古代诗词仓库 Top 10、AI 创作仓库 Top 10（诗词生成、书法字体生成、综合、诗词转图片视频）、三张榜怎么拼起来（判断）、对子代理报告的更正；**汉字 × 3D 打印**：现成的开源项目与积木（原料、通用工具）、三条技术路线 × 十种编排、孤岛和细笔画两道坎、怎么落到动手学习上（§9–§11，多为判断） |
| **新增：按模型收集热门作品与高复用 Prompt（Claude / GPT‑6.3 Astra / MiniMax H3）** | [18-model-hot-works-and-prompts.md](./18-model-hot-works-and-prompts.md) | 一份"三层收集策略"里 15 个来源的逐条核实（6 个描述不准或过时）、三个模型各自的结构化一手源、经核实的渠道分层与取法、50 条真实样本（按"输入—输出—结构"归档）、对流行说法的 8 条更正；脚本在 [playbook-prompt-collection/](./playbook-prompt-collection/README.md) |
| **新增：3D 打印方向的 GitHub 仓库** | [19-3d-printing-github-top-repos.md](./19-3d-printing-github-top-repos.md) | 3D 打印本体 Top 10（固件、切片、控制界面、整机设计）、通用建模与 AI 单列 Top 10、AI × 3D 打印的 2026 年新项目、按类别的落榜表、与 06 文档的关系（判断） |
| **新增：做 Logo 与 VI（品牌视觉）设计的 Skill；颜色、图案怎么和主题匹配** | [20-logo-and-vi-design-skills-top-10.md](./20-logo-and-vi-design-skills-top-10.md) | Logo 与 VI 设计 Skill Top 10（每行注明是代码画 SVG 还是靠出图模型、要不要平台账号）、这 10 个技能里有没有"按主题选颜色和图案"的逐个审查、按主题选颜色和图案的 Skill Top 10（查表、方法、原则三种做法，附原文依据）、按用途怎么选（判断）、合集里的其它子技能、落榜与"不是 Skill"的、中国风配色与纹样、与 16 文档的关系、用过的 178 组搜索词 |
| **新增：OpenMAIC 搭配 OpenBMB 做私有模型，方案与配置** | [21-openmaic-with-openbmb-local-models.md](./21-openmaic-with-openbmb-local-models.md) | OpenMAIC 1.7.0 的现状与模型槽位表、课前可预生成与课堂实时的拆分（读源码）、课堂对话要求工具调用、OpenBMB 的 MiniCPM5 / VoxCPM / MiniCPM-OCR 规格与文件大小、四档配置（判断）、落地的配置示意与已知要调的地方、合作具体可以指什么（判断）、社区里的本地部署记录 |
| **新增：用 UI 设计 Skill 做出来的开源网页模板；anti-slop UI 设计；humanizer 写作技能** | [22-web-templates-anti-slop-ui-humanizer-top-10.md](./22-web-templates-anti-slop-ui-humanizer-top-10.md) | 网页模板与作品 Top 10（6 组带源码的模板集加 4 个第三方作品；另列没有模板的 6 个技能、只有截图的、1–2 星的第三方仓库）、anti-slop UI 设计 Top 10（附落榜表与两种用法）、humanizer 写作技能 Top 10（附落榜表与第三方实测榜）、三张榜怎么用（判断）、用过的 102 组查询 |
| **新增：EDU Topic Feeds——怎么搭、同类项目、信息源** | [23-edu-topic-feeds-plan-projects-and-sources.md](./23-edu-topic-feeds-plan-projects-and-sources.md) | 六周落地的规划与三条硬规则（判断）、复用本机 agent-pulse 的对照、同类项目 Top 10（附最像的小项目 13 个、教育类目录站 Edu AI Builders 的五步取法与可借用之处、相邻项目）、信息源 Top 10（实测条数、最近更新、沾题比例；附备选 17 个与取不到的清单）、四种取法与四个要点、用过的 29 组搜索与 14 组计数；实测脚本是 playbook 的 `09`、`10`，原始结果在 [data/topic-feeds/](./data/topic-feeds/) |
| **新增：Prompt 和 Skill 怎么管、怎么调、怎么打分（方案设计）** | [24-prompt-skill-manage-debug-score-plan.md](./24-prompt-skill-manage-debug-score-plan.md) | 架构选型（四种搭法对比）、统一数据模型、许可策略、归一化规则、Prompt 四关评分、Skill 六层评分、Skill 调试时间线、流水线与成本、六期路线与待拍板事项；对另一份"Prompt 聚合网站手册"引用事实的 12 处更正 |
| **新增：有没有带界面、能帮人创建 Skill 的工具** | [25-skill-creation-ui-tools.md](./25-skill-creation-ui-tools.md) | 四类入口对照（VS Code、ChatGPT、Claude Code、Antigravity 的官方入口；7 个桌面管理器；5 个构建器与工作台；9 个在 agent 里用的创建器）、按需求怎么选、工作台"新建技能"四步怎么复用；43 组搜索词与原始数据 |
| **新增：非开发者怎么创建 Skill（方案设计）** | [26-nondev-skill-creation-design.md](./26-nondev-skill-creation-design.md) | 现状核实（没有"表单 → SKILL.md"的成熟产品，最接近的都是对话驱动）、可借力的表单库与三套生成式界面协议（A2UI、AG-UI、MCP Apps）、"结构化技能源 → 编译"方案（技能源示例、六条编译规则、三种录入方式、Gen UI 三档、评测嵌进向导、界面草图）、与 24、25 号方案怎么接、风险与对策 |
| **新增：制作视频的通用工具、视频制作 AI 技能、开源 AI 视频工作室，各 Top 10，以及怎么选** | [27-video-making-tools-ai-skills-studios-top-10.md](./27-video-making-tools-ai-skills-studios-top-10.md) | 通用工具 Top 10（两个 Manim、Remotion、FFmpeg、LosslessCut、录屏类三家等；附落榜与周边）、AI 工作室 Top 10（ComfyUI、MoneyPrinterTurbo、HyperFrames、OpenMontage 等；附周边与底座模型的仓库数字）、视频制作技能 Top 10（hyperframes、hypit、video-use、lemo-opuscar 等；另附 skills.sh 安装量的排法）、两条技术路线（用代码画、用模型生成）、HyperFrames 与 Remotion 逐项对比、按场景怎么选和"只选一个选谁"（判断）、许可证成色与星数抽查、用过的 73 组搜索词；原始数据在 [data/video-making/](./data/video-making/README.md) |
| **新增：AI FDE（前线部署工程师）相关的网站与 GitHub 开源内容** | [28-ai-fde-sites-and-github.md](./28-ai-fde-sites-and-github.md) | 网站 Top 20（个人网站优先，每行注明谁写的、覆盖教程 / 事实 / 能力里的哪几类）、第 21–30 名（机构口径、中文社区、招聘板）、GitHub 开源内容 Top 10（附第 11–20 名与工具类）、三类内容分别读什么、2024–2026 的时间线、落选与要小心的、对流行说法的 9 条更正、中国特殊情况（四种译名、三本中文书、许可）、未能核实的部分；原始数据在 [data/ai-fde/](./data/ai-fde/README.md) |
| **新增：抽取 CSS / 设计样式的 Agent Skill** | [29-extract-css-skills-top-10.md](./29-extract-css-skills-top-10.md) | 抽取并归纳的 Skill Top 10（每行注明来源 → 产物、怎么读到计算样式、要装什么、要不要 key；附第 11–24 名）、按手头的来源怎么选（判断）、来源是 Figma 的三个仓库、和"自己写探针读计算样式"相比多做了什么（判断）、抽取并复刻的克隆类 16 个（每行注明和 CSS 抽取有关的部分）、不是 Skill 的工具 15 个（描述像、目录里没有 SKILL.md）、抽好的 DESIGN.md 成品库、落选与撞名（含与 16 文档同名的两个 taste-skill）、难点与现实差异、中国特殊情况、对流行说法的 6 条更正、未能核实的部分、用过的 95 组搜索词；原始数据在 [data/extract-css-skills/](./data/extract-css-skills/README.md) |
| **新增："不给答案、逼你自己想"的 AI 导师（Agent Skill 与开源产品）** | [30-socratic-scaffold-skills-open-source-top-20.md](./30-socratic-scaffold-skills-open-source-top-20.md) | Top 20（每行注明场景、怎么"不给答案"、状态与产物；大仓库只列对题的子技能）、第 21–35 名、按场景怎么选（判断）、不设门控但同在一个场景里的、"门控做在哪一层"的五种做法和各自的漏洞、闭源与半开放的参照物（Socrat.ai、Socra、破卷、Khanmigo、三家学习模式）、对来文点名的样本和引用的逐条核对、论文（高被引的，和 2026 年下半年新出的随机实验）、对来文判断的更正、落选与撞名、难点与现实差异、中国特殊情况、未能核实的部分、用过的 148 组 GitHub 搜索词和 33 组论文搜索词；原始数据在 [data/socratic-scaffold/](./data/socratic-scaffold/README.md) |
| **新增：像 WeduBoard 这样的开源项目（教师白板、AI 出题与组卷）** | [31-weduboard-similar-projects-top-10.md](./31-weduboard-similar-projects-top-10.md) | WeduBoard 的五项能力和三处关键说法的核对（读了源码与设计文档）、主榜 Top 10（和 WeduBoard 重合三项以上的教师端 AI 工具，每行注明给谁用、重合哪些、差别在哪）、WeduBoard 和主榜的功能对照表、课堂白板与屏幕批注 Top 10（都不带 AI）、AI 白板老师 7 个（面向学生为主）、另列的七类（通用白板引擎、在线课堂、备课讲评批改、不带 AI 的考试系统、学生端备考、白板加 AI 的非教学项目、出题的研究代码）、按需求怎么选（判断）、对外围说法的核对、落选与撞名、难点与现实差异、中国特殊情况、未能核实的部分、用过的 152 组搜索词；原始数据在 [data/teacher-whiteboard-exam-tools/](./data/teacher-whiteboard-exam-tools/README.md) |
| **新增：获取小红书、X（Twitter）内容的工具，各 Top 10** | [32-xhs-twitter-content-fetch-tools-top-10.md](./32-xhs-twitter-content-fetch-tools-top-10.md) | 两个平台的现实对照（官方接口、条款、robots、不登录能拿到什么）、两边都支持的 8 个仓库、小红书 Top 10（每行注明登录、能取什么、怎么取、会不会写；附第二梯队 13 个）、X Top 10（同上；附第二梯队 10 个）、已归档或停更的 21 个、不登录能拿到什么（四项实测）、X 官方 API 价目与付费服务参照、只下载图片视频的指路、按需求怎么选（判断）、落选与撞名、难点与现实差异、中国特殊情况（两家条款原文、490 万元判例）、未能核实的部分、用过的 67 组搜索词；原始数据在 [data/xhs-twitter-fetch-tools/](./data/xhs-twitter-fetch-tools/README.md) |
| **新增：演唱会现场视频这类特殊素材怎么剪；怎么并进 video-editor；处理特殊场景问题的开源仓库 Top 10** | [33-live-concert-video-editing-plan-video-editor-and-top-10.md](./33-live-concert-video-editing-plan-video-editor-and-top-10.md) | `video-editor` 技能现在是什么、为什么不能直接用（五条）、对来文说法的逐条核对（OpenCut 在重写、旧版已归档；OpenCut-AI 的 README 里没有人声分离和搜画面；WeftCut 没有来文说的那三项技能）、特殊场景的十个问题、整体规划（三条原则、八步流水线、这种片子的剪法、拿《Dancing in the Dark》走一遍的推演）、Top 10（十个问题各取星数最高的开源仓库：Whisper、Ultralytics、Real-ESRGAN、UVR、AutoClip、DeepFace、pyVideoTrans、Gyroflow、RIFE、SentrySearch；附备选和另列的几类，其中有三个演唱会专用的小仓库）、剪辑器对照 15 个（来文点名的五个，和能让 Agent 操作时间轴的）、并进 video-editor 的设计（保留什么换什么、`live` 子命令、`live_context.json`、`live_plan.json` 的七种操作和校验规则、渲染层、分三步做、红线）、按需求怎么选（判断）、落选与撞名、难点与现实差异、中国特殊情况（表演者权的条文原文）、未能核实的部分、用过的 78 组搜索词；原始数据在 [data/live-concert-video-editing/](./data/live-concert-video-editing/README.md) |
| 原始证据 | `_raw/` | 8 份子代理笔记，每条事实带来源与核实标注 |

## 关键数字速查

| 数字 | 含义 | 来源 | 核实 |
|---|---|---|---|
| −17% | 用普通 GPT-4 练习后的闭卷考试成绩变化（土耳其，约 1,000 名高中生） | Bastani 等，PNAS 2025 | ○ |
| +0.31 SD | 尼日利亚 6 周课后 AI 辅导的综合提升，约等于 1.5–2 年常规学习 | 世界银行 2025 | ✔ |
| +0.06–0.08 SD/学年 | Khanmigo 在 18 所中学两年随机实验的效果，与不用 AI 的练习相当 | EdWorkingPaper 26-1551 | ✔ |
| 17% | Khanmigo 实验中，出错练习伴随 AI 对话的比例 | 同上 | ○ |
| g = 0.40 | 2026 年新元分析（53 项研究）的学业成绩效应；95% CI 0.08–0.71 | HSSC 2026 | ✔ |
| 2026-04-22 | 原报告 g≈0.87 的元分析被撤稿的日期 | HSSC 撤稿声明 | ✔ |
| d = 0.99 / 0.24 | 高信息量反馈 / 强化表扬类反馈的效应量 | Wisniewski 2020 | ✔ |
| 约 0.79 | VanLehn 对人类辅导效应量的重估（"2 sigma"约等于 2.0） | VanLehn 2011 | ○ |
| 72.6% / 51.0% / 49.9% | 家长支持孩子用 AI / 家长自己在学 AI / 制定了家庭规则 | 中国青年报 2026-05，1,336 人 | ✔ |
| −21.3% | 2026 年中国学习平板全年销量预测同比 | 洛图科技 | ✔ |
| 87.2% | 学习平板线上销量前四名合计份额（2026 双 11） | 洛图科技 | ✔ |
| 750 元 | 拓竹 A1 mini 国补加券后实付价 | 什么值得买 | ○ |
| 2030 年前 | 中小学基本普及人工智能教育的目标 | 教育部 2024 通知 | ✔ |
| 325 个 | 第二批中小学人工智能教育基地数量 | 教育部 2025-12 | ✔ |
| 1,112 / 731 | 截至 2026-08-31 已备案 / 已登记的生成式 AI 服务数量 | 国家网信办 | ✔ |
| 2026-07-15 | 拟人化互动服务管理办法施行日 | 国家网信办等 | ✔ |

## 证据标注约定

| 标记 | 含义 |
|---|---|
| `✔` | 主笔亲自打开了原文、官方页面或 API（GitHub 数据、政策原文、关键论文摘要页） |
| `○` | 子代理打开过原文或检索摘要，主笔未逐一复核（详见 `_raw/` 中每条的自带标注） |
| `?` | 未核实或没找到，**不得当作事实引用** |

`_raw/` 里每份笔记的每条事实后面都跟着 URL 和 `[已读原文]` / `[仅搜索摘要]` / `[凭记忆未核实]` 标注。

## 对初步调研的更正汇总

| 初步调研 / 常见说法 | 核实结果 |
|---|---|
| "Top 10"里有 6 个是百星级新项目 | 属实但排名在 15 名以外；漏了 learnharness 等 → 01 |
| Bloom 的"2 sigma 问题" | 被高估，重估约 0.79 → 03 |
| "FSRS 论文 = Novikov 2024 arXiv" | 查无此文 → 03 |
| "Schroeder, Adesope & Barroso 2017" | 实为 Schroeder, Adesope & Gilbert 2013 → 03 |
| "Ford & Minshall 2019 提出五类 3D 打印教学法" | 查无此篇；真实论文提的是六类用途 → 06 |
| "ChatGPT 对学习效果的元分析 g≈0.86" | 该论文 2026-04 撤稿 → 04 |
| "夸克有'超能老师'、苏格拉底启发式" | 未找到官方依据 → 05、08 |
| "松鼠 Ai 已上市" | 未上市 → 08 |
| "竞赛白名单 2025–2026 学年" | 现行为 2025–2028 学年、47 项 → 08 |
| "85% 正确率是学习最优" | 理论 + 模拟，无人类实验 → 03 |
| "使用指南写明小学生可在'教师或家长帮助下'使用生成式 AI"（我们子代理的转述） | **原文没有这句**。原文是"小学阶段禁止学生独自使用开放式内容生成功能"；"家长陪同"是解读 → 05、07、08、09 |
| 教师指引"不得……直接作为评分依据"、教师指引"30 个场景" | 引语与原文有出入，已换成原文；"30 个场景"在全文里找不到依据，实为 6 个方面场景指引 + 6 条规范指引、18 个行为示例 → 07、09 |
| "langwatch/prompt-studio 可做本地轻量评测"（另一份手册的引用） | 地址 404，查无此仓库 → 24 |
| "prompt-optimizer 是纯前端，可以放心用" | 是纯前端，但许可是 AGPL-3.0，不能随手并入代码 → 24 |
| "promptfoo 只是跑分引擎，Langfuse 只能借鉴 UI" | 两者现在都已支持 Skill 的评测或管理 → 24 |

## 还没解决、需要继续验证的

1. **家庭端对"AI + 动手"的需求**没有消费数据——这是切入点最大的假设，靠 6 周验证回答。
2. **家长的付费意愿**没有专项调查。
3. **素养框架正文的 12 项指标**（附件未读）。
4. **"常态化监测"怎么做**、教育智能体"择优上线"的评估标准——文件尚未出台。
5. **3D 打印教学效果的元分析**原文未能打开，效应量待确认。
6. **中国本土的因果证据**要等 2027 年。
7. **提示阶梯、逐步撤除脚手架**的独立随机实验未找到。
8. **教师指引的教育部官网原页**没找到，读的是两所高校网站的转载全文（两处文字一致）。
9. **信息科技课标原文**是图片版 PDF，未能机读；九个内容模块的名称是对课标解读页核对的。

## 方法与局限

- **GitHub**：约 120 组搜索、3,600+ 仓库，候选逐一用仓库 API 取精确星数（2026-12-14）。topic 搜索会漏掉不打 topic 的仓库（OpenMAIC 就是），所以用了多轮关键词兜底，仍可能有漏网。
- **政策**：中国部分 15 份 AI 教育文件 + 8 份合规法规由主笔逐份打开核对（教师指引读的是高校网站转载全文，教育部官网原页未找到）；地方落地只核实了北京；国际对照多为检索摘要。来源清单见 09 文档 §9。
- **学术证据**：8 个子代理分工检索，每条带来源与核实标注；主笔对影响结论的十余个数字做了二次核对（Khanmigo 两年实验、撤稿声明、2026 新元分析、反馈元分析、尼日利亚实验、学习机数据、中青报调查等），核不到的已标 `?`。子代理纠正了委托线索里的十余处错误（见上表）。
- **过程说明**：调研中曾误派两个重复的"国际政策"子代理，已及时停止，最终只保留一份笔记；WebSearch 中途限流，部分核对改用直接抓取完成；NCBI、CDC 等站点在本机网络下无法访问，对应条目已标 `?`。
- **判断与事实分开**：[10 文档](./10-feasibility-entry-points.md) 是判断，每条都标了它靠什么撑着。
- **成稿后的两轮复核**：第一轮查结构（内链、表格、必备章节）。第二轮查"标注是否属实、引语是否逐字"：把 10 条原本只按子代理笔记标了 `✔` 的条目亲自打开原文补核；把政策引语逐段回查（09 文档 205 段引语中 177 段逐字命中，其余是我方概括、国际对照引语或更正说明里引用的旧写法）；把文档里点名的 37 个仓库逐个用 API 解析。查出并已更正：误引 1 处（"家长陪同"）、引语走样 2 处（教师指引）、无出处数字 1 处（"30 个场景"）、表述不完整 1 处（拟人化服务的安全评估条件）、仓库名写错 1 处（datawhalechina）、issue 与 PR 合计口径 2 处、课标主线数目 1 处（四条 → 六条）。
