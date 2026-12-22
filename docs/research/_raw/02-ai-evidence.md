# 02｜生成式 AI / LLM 辅导的实证证据（2023–2026）：效果、风险、机制 — 原始证据笔记

> 调研专题笔记（供主笔撰写正式文档引用）。整理日期：2026-12-14。
> 标注规则：`[已读原文]` = 我真实打开过页面/API 并读到内容；`[仅搜索摘要]` = 数字/结论来自 WebSearch 返回摘要且 URL 在搜索结果中直接可见；`[凭记忆未核实]` = 无法核实，正式文档中不得作为事实引用。
> 检索方法说明：本期检索大量使用 Crossref / PubMed / arXiv / Semantic Scholar / 出版社官方页面（curl 直连），这些属于一手元数据/摘要来源，算作 `[已读原文]`；凡未能打开原文的，一律降级标注。

---

## 1. 关键 RCT / 现场实验

### 1.1 Bastani 等：无护栏的 GPT-4 损害学习（土耳其高中数学）
- **已核实信息**（来源：PubMed 摘要，PMID 40560616；Crossref DOI 记录）`[已读原文]`
  - 发表：*PNAS* 2025 年 7 月，122(26): e2422633122，2025-06-25 在线（DOI: 10.1073/pnas.2422633122）。**注意：正式发表标题与工作论文不同**——正式版为 "Generative AI without guardrails can harm learning: Evidence from high school mathematics"（"证据来自高中数学"是新加副标题）。作者：Hamsa Bastani, Osman Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman（Wharton 等）。
  - 设计：现场实验（field experiment），近 1,000 名土耳其高中数学学生（摘要原文 "nearly a thousand high school math students"），随机分配到 GPT Base（标准 ChatGPT 界面）/ GPT Tutor（带护栏的辅导模式）/ 对照组。
  - 关键数字（摘要原文）：练习阶段成绩 GPT Base +48%、GPT Tutor +127%；**撤走 AI 后闭卷考试，GPT Base 组比从未用 AI 的对照组低 17%**；"These negative learning effects are largely mitigated by the safeguards in GPT Tutor"（护栏大体消除了负面效应，即 Tutor 组与对照无显著差异——没有正效应）。
  - 机制解释（摘要原文）：无护栏时学生把 GPT-4 当 "crutch"（拐杖）。
  - **有正式更正（Erratum）**：PNAS 2025-08-26, 122(34): e2518204122（DOI: 10.1073/pnas.2518204122）。更正内容未读到正文，引用数字时建议注明存在更正记录。`[已读原文]`
- **"提醒"条件（考试前提醒学生将无法使用 GPT）**：委托方线索提到该条件存在于工作论文版本。PNAS 摘要中没有提到；SSRN 工作论文版（DOI 10.2139/ssrn.4895486）页面未能打开，Semantic Scholar 无摘要。→ **未核实**，不要在正式文档中写具体结果。
- 局限与批评（综述性判断，非原文）：单次/短周期练习、数学单科、闭卷即时后测（无长期保持测量）、效果依赖"练习题与考试题同构"。另见 §1.6 关于"低使用率/霍桑效应"的一般性讨论。
- 来源：
  - PubMed 摘要：https://pubmed.ncbi.nlm.nih.gov/40560616/ `[已读原文]`
  - PNAS DOI 页：https://doi.org/10.1073/pnas.2422633122 `[已读原文-元数据]`（出版社正文页被反爬拦截）
  - 更正：https://doi.org/10.1073/pnas.2518204122 `[已读原文-元数据]`

### 1.2 Kestin 等：AI 辅导优于哈佛课堂主动学习
- **已核实信息**（来源：Nature/Scientific Reports 文章页，已读到正文关键段落）`[已读原文]`
  - 发表：*Scientific Reports*, 2025-06-03, DOI: 10.1038/s41598-025-97652-6，标题 "AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting"（预印本 2024-05-14 曾以 "AI Tutoring Outperforms Active Learning" 在 Research Square，DOI: 10.21203/rs.3.rs-4243877/v1）。
  - 设计：哈佛本科物理课内 RCT；学生随机分到 "AI tutor（GPT-4 定制，含教学法设计：护栏、控制认知负荷、促进主动学习/成长型思维/元认知）" 或 "真人教师主持的主动学习课堂"，同样内容同时长。
  - 关键数字（正文原句）：
    - AI 组后测中位数 4.5（N=142） vs 课堂组 3.5（N=174）；前测基线中位数 2.75（N=316）。
    - "The median learning gains … in the AI-tutored group were over double"（AI 组中位学习增益超过课堂组两倍）；且 AI 组用时更少。
    - 效应量：线性回归 d≈0.63，作者称因天花板效应被低估（quantile regression 给出更大估计）；显著性 p < 10⁻⁸。
    - 学生自评：AI 组参与度/动机更高（PMC 版被引用为 4.1 vs 3.6 分——此数字来自搜索摘要 `[仅搜索摘要]`）。
  - 局限：单一课程单次单元；AI 组是"精心设计的新奇工具"vs"常规课堂"，存在新鲜感/处理强度不对称；研究者自己设计了 AI 条件并做对比（利益相关）；短期后测、无延迟保持测量。
- 来源：https://www.nature.com/articles/s41598-025-97652-6 `[已读原文]`；PMC 镜像（搜索引擎给出的另一入口）：https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260 `[仅搜索摘要]`

### 1.3 世界银行：尼日利亚（Edo 州）GPT-4 课后英语辅导（"From Chalkboards to Chatbots"）
- **已核实信息**（来源：世界银行 Open Knowledge 机构库页面，摘要全文）`[已读原文]`
  - 发表：World Bank Policy Research Working Paper No. 11125，2025-05-20，DOI: 10.1596/1813-9450-11125。作者：De Simone, Tiberti, Barron Rodriguez, Manolio, Mosuro, Dikoru。
  - 设计：RCT；Microsoft Copilot（由 GPT-4 驱动）支持尼日利亚 Edo 州高一（senior secondary 一年级）学生英语学习，**6 周**课后项目。
  - 关键数字（摘要原文）：综合测验（英语+AI 知识+数字技能）提升 **0.31 SD**；英语主结局 **0.23 SD**；成本效益分析折合 **1.5–2 年"常规在校学习"的学习量**，被列为最具成本效益的项目之一。
  - 异质性：全基线分布均有收益；**女生与基线成绩较好的学生收益最大**（摘要原文 "the largest effects are for female students, and those with higher initial academic performance"）。
  - 局限：6 周短周期；与基线极低的"常规教学"比较（效应量折算"年学习量"的换算方法依赖低基线假设）；实施依赖教师/志愿者组织；无延迟后测。
  - "后续研究"：委托方提到有后续研究。本期未检索到该实验的已发表后续论文 → 见"未核实清单"。
- 来源：https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee `[已读原文]`；DOI：https://doi.org/10.1596/1813-9450-11125 `[已读原文-元数据]`

### 1.4 Tutor CoPilot（Stanford；人机协作提升真人辅导质量）
- **已核实信息**（来源：Research Square 预印本页，WebFetch 读到摘要全文）`[已读原文]`
  - 发表：预印本（2024-11-25，DOI: 10.21203/rs.3.rs-5363154/v1）；arXiv 版 arXiv:2410.03017 "Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise"（Wang, Ribeiro, Robinson, Loeb, Demszky）。**尚未见正式期刊/会议版本**（截至检索日）。
  - 设计：RCT，**随机化单位是辅导老师**：900 名（服务低收入社区的）数学辅导老师，覆盖 1,800 名 K-12 学生；老师辅导中可实时调用 LLM 建议。
  - 关键数字（摘要）：学生掌握主题的概率 **+4 个百分点**（p<0.01）；按导师水平分层，**低评分导师的学生 +9 个百分点**；成本约 **每年每名导师 $20**；分析了 550,000+ 条辅导消息，用 AI 导师的老师更多使用"引导式提问"等策略、更少直接给答案。
  - 局限与披露：预印本未经同行评审；第一作者曾在该辅导机构兼职参与开发（摘要页有利益相关披露）；结局是"主题掌握"而非标准化考试；短期内测量。
- 来源：https://www.researchsquare.com/article/rs-5363154/v1 `[已读原文]`；arXiv：https://arxiv.org/abs/2410.03017 `[已读原文-元数据]`

### 1.5 Khanmigo：两年学校实验（"One Click Away"）——热闹期待与惨淡参与
- **已核实信息**（来源：EdWorkingPapers 页面，摘要全文已读）`[已读原文]`
  - 发表：Oreopoulos（Univ. of Toronto）& Low，"One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment"，EdWorkingPaper 26-1551，2026 年 8 月，DOI: 10.26300/kner-hv33。此前被博客转述为"18 校 RCT 0.06–0.08 SD" `[仅搜索摘要]`，现已用原文核实。
  - 设计：**两年期整群随机试验**，田纳西州 18 所初中，随机分配的学生在每日补救数学时段使用 Khan Academy + Khanmigo（配置为"引导而不给答案"）。
  - 关键数字（摘要原文）：
    - 分配效应：每学期数学成绩提高 **1.3 个全国百分位**，约合**一学年 0.06–0.08 SD**；若按"全年积极参与"折算约 0.14 SD。
    - **"These gains resemble those from Khan Academy practice without AI assistance"**（增益与不带 AI 的 Khan Academy 练习相当）。
    - 参与是瓶颈：96% 学生至少试过一次；**中位数学生只在 1/3 的练习日发消息**；在**做错题的练习环节中只有 17% 与 AI 有实质对话**；发的消息多为"裸答案"或点击建议提示词。
    - 结论句："The binding constraint appears to be engagement: realizing the promise of AI tutoring will require getting students to use it, not just giving them access."
  - 媒体跟进（页面"In the News"栏目列出）：Hechinger Report 2026-09-21 "Students didn't get answers from Khanmigo. They didn't want its questions, either"；Chalkbeat 2026-08-25；The74 2026-09-01（"thin engagement and no learning gains"）。
  - 局限：补救班学生（基线弱）；"引导式不给答案"设计本身可能降低学生使用意愿（Hechinger 报道的核心解读）；自愿使用导致处理强度低，不构成对"AI 辅导无用"的证明，而是"强制场景+不给答案+初中生"下的失败。
- 来源：https://edworkingpapers.com/ai26-1551 `[已读原文]`

### 1.6 2025–2026 真实课堂 RCT 版图（含中国）
- **Stanford SCALE（Demszky/Loeb 等）维护的 AI 教育 RCT 仓库**（收录上述若干研究的官方页面）：https://scale.stanford.edu/ai/repository/impact-randomized-controlled-trial `[仅搜索摘要]`（域名在搜索结果中直接可见；未逐页打开）。
- **中国前瞻 RCT（重要！尚未出结果）**：AEARCTR-0020058，"AI-Assisted Tutoring and Child Development: A Randomized Experiment in Rural China"（PI：Yan Song；中山大学 Jia Wu/Zhuoyue Wu、暨南大学 Bin Xie）。湖南某农村县 7 所小学三/四年级 80 个班；基线 3,587 名学生（主分析 2,989 名）。**四臂设计**：AID（AI 直接给完整答案）/ AIG（AI 先 2–3 轮分步引导再给答案）/ Check（家长每日检查签作业）/ 对照；AI 臂内再随机练习与奖励条件。主结局：**2027 年 6 月县统一数学考试（无 AI 辅助）** + Raven 推理测验；次要结局含创造力、好奇心、对答案依赖、CES-D-10 心理健康等。干预 2027-02-15 开始——**即截至本报告日（2026-12），中国尚无已完成发表的同规模公开 RCT 结果，这是一个"可预期的高价值证据缺口"**。`[已读原文]`
  - 来源：https://www.socialscienceregistry.org/trials/20058 `[已读原文]`
- 对这批 RCT 的共性批评（跨研究的观察，来自 Khanmigo 摘要与媒体报道，标注为综述判断）：短期测量（6 周–2 学年不等）；多数测量即时后测或单科成绩；"处理强度"（actual use）经常很低（Khanmigo 是极端例子）；AI 条件由研究者深度设计，与"市售产品开箱即用"不同；家庭/场景外溢效应未测量。

---

## 2. 元分析（重点：效应量随研究更严格而缩水）

> 本节有一个**重大线索证伪**：委托方提到的 "Wang & Fan 2025 BJET" 并不存在于 BJET——该元分析实际发表在 *Humanities and Social Sciences Communications*（Nature 旗下），且**已于 2026-04-22 被撤稿**。

### 2.1 Wang & Fan 2025（已撤稿）——不可再引用
- **已核实信息** `[已读原文]`
  - 原文：Jin Wang & Wenxiang Fan，"The effect of ChatGPT on students' learning performance, learning perception, and higher-order thinking: insights from a meta-analysis"，*Humanities and Social Sciences Communications*，2025-05-06 上线，DOI: 10.1057/s41599-025-04787-y。**不是 BJET**。
  - 撤稿说明（2026-04-22，DOI: 10.1057/s41599-026-07310-z）原文关键句："The Editor has decided to retract this article due to concerns relating to **discrepancies in the meta-analysis**. These concerns were initially raised by **Magnus Ingebrigtsen and Marko Lukic**. Taken together, the identified issues undermine the Editor's confidence in the validity of the analysis… **The authors have not responded to correspondence regarding this retraction.**"
  - 该文曾报告学习成绩合并效应 **g = 0.867**（此数字来自搜索摘要 `[仅搜索摘要]`）——若在网络资料中看到 0.867，来源即为这篇已撤稿论文，正式文档必须避免引用。
- 来源：撤稿说明 https://www.nature.com/articles/s41599-026-07310-z `[已读原文]`

### 2.2 Deng 等 2025（Computers & Education）——当前最常被引用的"正典"元分析
- **已核实信息**：论文存在性与书目信息经 Crossref 核实 `[已读原文-元数据]`：Ruiqi Deng, Maoli Jiang, Xinlu Yu, Yuyan Lu, Shasha Liu，"Does ChatGPT enhance student learning? A systematic review and meta-analysis of experimental studies"，*Computers & Education* 227: 105224，2025 年 4 月（在线 2024-12），DOI: 10.1016/j.compedu.2024.105224。Semantic Scholar 显示被引 779 次。出版社页面（ScienceDirect）被反爬拦截，摘要未能直读。
- 效应量数字（来自搜索摘要，包含对原文的转述）：**69 项实验研究（2022–2024）**；学习成绩 **g ≈ 0.712**（对传统教学）；学习感知 g ≈ 0.456；高阶思维 g ≈ 0.457。调节变量提示：**短干预、技能型任务、研究者自编测验的效应更大**。`[仅搜索摘要]`
- 来源：https://www.sciencedirect.com/science/article/pii/S0360131524002380 `[仅搜索摘要]`（直连被拒，DOI/书目已由 Crossref 核实）

### 2.3 2026 年新元分析：效应量明显缩水（支持"随研究成熟而缩小"叙事）
- **HSSC 2026 综合元分析** `[已读原文]`：*Humanities and Social Sciences Communications*, 2026-03-12，DOI: 10.1057/s41599-026-06903-y，"Generative AI technologies and educational outcomes: a comprehensive meta-analysis comparing traditional and AI-driven approaches"。**53 项研究**，随机效应模型。合并效应（正文原句）：
  - 学业成绩 **g = 0.40**（95%CI 0.08–0.71，小到中等）——**远低于 Deng 的 0.712 与被撤稿的 0.867**；
  - 高阶思维 g = 0.72（0.30–1.13）；学习动机 g = 0.81（0.20–1.41）；写作 g = 0.76（0.18–1.35）；
  - GenAI **反馈**类应用 g = 1.27（0.49–2.05）；游戏化 GenAI g = 0.24（-0.40–0.88，不显著）；
  - 国别子样本：中国 g = 0.71（0.5–0.92），巴基斯坦 g = 0.75，韩国 g = 1.0+（截断）。
  - 局限：仍以短期研究者主导实验为主；异质性大（多数 I²>50%）；该刊此前刚撤稿过同主题论文，可信度需跟踪。
  - 来源：https://www.nature.com/articles/s41599-026-06903-y `[已读原文]`
- **数学学科元分析（Education Sciences, MDPI）** `[已读原文-API 摘要]`：2026-01-16，DOI: 10.3390/educsci16010140。预注册（INPLASY2025110051）；**22 项研究、46 个独立样本、N=5,232（2023–2025）**；数学成绩 **g = 0.534**（中等）。调节：GenAI 融合模式中"创造性转型（CT）"最有效；几何显著；**小样本/小班级研究效应更大**（典型的效应量-样本量负相关信号）；协作学习增强效应；**学段与干预时长无显著调节**。GRADE 评级：认知结局证据确定性高于非认知。
  - 来源：https://www.mdpi.com/2227-7102/16/1/140 `[已读原文-摘要]`（Semantic Scholar API 返回的完整摘要）
- 其他 2025–2026 元分析条目（Crossref 检索到、未读摘要）：`[已读原文-元数据]`
  - *Educational Research Review*（2025-11）："Effect of generative artificial intelligence on university students learning outcomes: A systematic review and meta-analysis"，DOI: 10.1016/j.edurev.2025.100737（高影响力综述期刊；效应量未取到）。
  - *Educational Psychology Review*（2026-09）："How Generative AI Influences Learning Outcomes in Programming Education: A Three-level Bayesian Meta-analysis"，DOI: 10.1007/s10648-026-10211-x。
  - *Online Learning*（2026-12）：DOI: 10.24059/olj.v30i4.5280；*Discover Computing*（2026-02）：语言学习，DOI: 10.1007/s10791-026-10015-1；*Asia Pacific Journal of Education*（2025-07）：Bloom 视角，DOI: 10.1080/02188791.2025.2530503。
- **"元分析本身质量有问题"的证据**：Hechinger Report "Proof Points" 专栏报道有审计发现 AI 教育元分析存在严重缺陷（https://hechingerreport.org/proof-points-ai-education-meta-analysis）`[仅搜索摘要]`。
- **一个有意思的新批判性预印本**：SSRN 2026，"The Effect That Didn't Survive: ChatGPT, Higher-Order Thinking, and Scaffolding"（DOI: 10.2139/ssrn.7089498）`[已读原文-元数据]`——标题直接指向"没活下来的效应"（即被撤稿的 Wang & Fan），可作为"效应缩水/文献质量"讨论的注脚。

---

## 3. 负面与风险证据

### 3.1 批判性思维 / 认知卸载
| 研究 | 来源 | 设计/样本 | 关键结论 | 局限 |
|---|---|---|---|---|
| Lee 等（Microsoft Research & CMU），"The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers"，*CHI 2025*（DOI: 10.1145/3706598.3713778，被引 959） | https://dl.acm.org/doi/10.1145/3706598.3713778 `[已读原文-API 摘要]` | 319 名知识工作者调查；936 个第一手使用案例 | 对 GenAI 信心越高→批判性思维越少；自信心越高→批判性思维越多；GenAI 把批判性思维"转向"验证/整合/监督 | **自我报告**、横断面、知识工作者（非学生） |
| Gerlich 2025，"AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking"，*Societies* 15(1):6（DOI: 10.3390/soc15010006，被引 1,660） | https://www.mdpi.com/2075-4698/15/1/6 `[已读原文-API 摘要]` | 666 名英国参与者，混合方法（问卷+访谈） | AI 使用频率与批判性思维显著**负相关**，认知卸载为中介；年轻组依赖更高、批判性思维得分更低 | **相关性**，不能推因果；年轻-批判性思维负相关可能有 cohort 混杂；同侪评论指出方法学问题 |
| Kosmyna 等 2025，"Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task"（MIT Media Lab，arXiv:2506.08872，未正式发表） | https://arxiv.org/abs/2506.08872 `[已读原文-API 摘要]` | 54 人写 Essays；三组（LLM/搜索引擎/纯大脑）×3 期，第 4 期交叉（LLM→Brain 只剩 18 人）；EEG+NLP+人评 | LLM 组脑连接最弱；跨期转回纯大脑者 α/β 连接下降、记忆与"作品归属感"最低、难以引用自己刚写的内容 | **样本很小（54/18）**、写作任务单一、未同行评审 |
| Stankovic 等，对 Kosmyna 的正式批评（arXiv:2601.00856，2025-12-29） | https://arxiv.org/abs/2601.00856 `[已读原文-API 摘要]` | 评论文章 | 指出：小样本、可复现性、EEG 方法问题、结果报告不一致、透明度不足 | — |

### 3.2 学生用 AI 代写/作弊的规模数据
- **Turnitin 官方数据** `[仅搜索摘要]`（URL 在搜索结果中直接可见，官方博客；未逐字打开）：
  - 2023-04 上线 AI 检测以来已审 **2.8 亿份**学生论文，其中 **990 万份 ≥80% AI 撰写**：https://www.turnitin.com/blog/does-turnitin-detect-ai-writing-debunking-common-myths-and-misconceptions
  - 一周年数据（2024-04）：2 亿份中 22M（约 11%）≥20% AI：https://www.turnitin.com/blog/turnitin-celebrates-one-year-for-ai-writing-detection
  - 模型文档：低分（<20%）不再显示以降误报；声称误报率约 1/200：https://guides.turnitin.com/hc/en-us/articles/28294949544717-AI-writing-detection-model
  - 第三方汇编（非官方）称 2025-10 至 2026-02 英文提交中 14.8% ≥80% AI：https://detectiondrama.com/turnitin-ai-detection-statistics
  - **注意**：AI 检测器误报争议大，Turnitin 数字只能作"检测口径下"的规模参考，不能当真实作弊率。
- **Pew 青少年数据** `[仅搜索摘要]`（官网 URL 直接可见；pewresearch.org 从本机网络不可达，未能打开原文）：
  - 2023：13% 美国青少年用 ChatGPT 做作业 → 2024 调查（2025-01 发布）：**26%**（翻倍）；
  - 2025-12-09 报告 "Teens, Social Media and AI Chatbots 2025"：**64%** 青少年用 AI 聊天机器人；ChatGPT **59%**；48% 用它查资料、43% 问数学题：https://www.pewresearch.org/internet/2025/12/09/teens-social-media-and-ai-chatbots-2025/
  - 2026-02-24 报告 "How Teens Use and View AI"：**54%** 用 chatbot 做作业；**12%** 获得情感支持；**仅 14%** 认为所在学校"很少/从不"发生 AI 作弊（即多数青少年认为校内 AI 作弊普遍）：https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/

### 3.3 教师真实使用率（2025–2026 调查）
- **Gallup × Walton Family Foundation（2025-06）** `[仅搜索摘要]`（官方 URL 可见）：美国 K-12 公立教师约 2,232 人；**60% 本学年用过 AI**，**30% 每周用**；每周使用者估计每周省 5.9 小时 ≈ 一学年省约 6 周工作时间：https://news.gallup.com/poll/691967/three-teachers-weekly-saving-six-weeks-year.aspx ；报告 PDF：https://static.waltonfamilyfoundation.org/df/fb/eba12807470a9402d7433cc47dba/teaching-for-tomorrow-unlocking-six-weeks-a-year-with-ai-report.pdf
- **EdWeek Research Center（2026-01）** `[仅搜索摘要]`：约 590 名教师调查，62% 本学年用过 AI 工具（上一年 61%，增速放缓）：https://www.edweek.org/technology/more-teachers-are-using-ai-in-their-classrooms-heres-why/2026/01
- **Gallup 后续（2025）**：多数教师未收到正式 AI 使用指引：https://news.gallup.com/poll/710534/teachers-receive-no-formal-guidance.aspx `[仅搜索摘要]`
- （RAND、Common Sense 教师调查本期未检索到新数据 → 未核实清单）

### 3.4 AI 陪伴与青少年心理
- **OpenAI（Phang 等，2025-04-04，arXiv:2504.03888）"Investigating Affective Use and Emotional Well-being on ChatGPT"** `[已读原文-API 摘要]`
  - 三条线：(a) 平台侧隐私保护式自动化分析 **300 万+对话**的情感线索；(b) **4,000+ 用户**问卷调查；(c) IRB 批准的 **RCT，近 1,000 名参与者 × 28 天**（不同 ChatGPT 交互设置）。
  - 结论（摘要原句）：平台分析与 RCT 都观察到 **极高使用量与"依赖"自评指标上升相关**；语音交互对情感福祉的影响"高度微妙"，取决于用户主动性与对话类型。**注意是相关性**。
  - 来源：https://arxiv.org/abs/2504.03888
- **MIT Media Lab（Fang 等，2025-03-21，arXiv:2503.17473）"How AI and Human Behaviors Shape Psychosocial Effects of Extended Chatbot Use: A Longitudinal Randomized Controlled Study"** `[已读原文-API 摘要]`
  - **4 周 RCT，n=981，30 万+条消息**；操纵交互模式（文本/中性语音/拟人语音）与对话类型；结局：孤独感、真人社交、情感依赖、问题性使用。
  - 关键结论（摘要原句）：**实验条件本身无显著效应**；但**自愿使用越多者结局越差**（孤独、依赖、问题性使用全部恶化）；对 AI 信任与社会吸引高的人依赖与问题性使用更高。→ 这是对"重诉坟"的最严谨表述：**是使用强度/个体特征与坏结局相关，不是"用 AI 必然更孤独"**。
  - 来源：https://arxiv.org/abs/2503.17473
- **Common Sense Media（2025）"Talk, Trust, and Trade-Offs"** `[仅搜索摘要]`（官方 PDF URL 可见）：约 **72% 美国青少年（13–17）用过 AI 伴侣类应用**，约半数定期使用；约 1/3 使用者向 chatbot 倾诉过严肃个人问题；CSM 建议 **18 岁以下不应使用社交 AI 伴侣**（风险"不可接受"）：https://www.commonsensemedia.org/sites/default/files/research/report/talk-trust-and-trade-offs_2025_web.pdf ；风险评估：https://www.commonsensemedia.org/sites/default/files/pug/csm-ai-risk-assessment-social-ai-companions_final.pdf
- **Stanford Medicine 观点/研究线索（2025-08）** `[仅搜索摘要]`：Nina Vasan 团队：儿童青少年不应使用"朋友式"AI chatbot；脆弱用户寻求情感支持后**可能更孤独**：https://med.stanford.edu/news/insights/2025/08/ai-chatbots-kids-teens-artificial-intelligence.html

### 3.5 监管与诉讼（Character.AI 事件链）
`[仅搜索摘要]`（以下 URL 均在搜索结果中直接可见；未打开原文）
- **FTC 6(b) 调查**（2025-09）：向 7 家公司（含 OpenAI、Meta、Character.AI 等）发强制报告令，调查 companion chatbot 对未成年人的影响与 COPPA 合规：https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-launches-inquiry-ai-chatbots-acting-companions
- **加州 SB 243**（2025-10-13 签署，2026-01-01 生效）：companion chatbot 须披露"与 AI 对话"；对已知未成年用户须有休息提醒与自伤/自杀应对协议；**设私人诉权**：分析见 https://fpf.org/blog/understanding-the-new-wave-of-chatbot-legislation-california-sb-243-and-beyond
- **Character.AI 诉讼**：Garcia 案（14 岁 Sewell Setzer III 自杀）在佛州联邦法院推进；另有"chatbot 教唆伤害家长"案（2024-12）；平台以 Section 230/第一修正案抗辩：https://www.classlawgroup.com/character-ai-lawsuits
- 对产品含义：任何面向家庭未成年人的 AI 产品，"陪伴人格化"功能在美国已有明确监管与诉讼风险；**中国家庭产品也需对齐未成年人模式与防沉迷合规**（详见 03- china-policy 笔记）。

### 3.6 大规模观察性研究（统考成绩 × AI 使用）
- 委托方问：2025–2026 有无"全国统考/PISA/TIMSS 级别"的 AI 使用-成绩关联分析？**本期未检索到**（PISA 2025 数据尚未发布此类专题；各国统考×AI 使用的大规模观察研究未出现）。→ 见"未核实/没找到"清单。唯一接近的是 Khanmigo 两年试验（标准化百分位）与 1.6 节中国 2027 统考设计。

---

## 4. 机制研究：什么样的 AI 辅导有效

### 4.1 "苏格拉底式不给答案 vs 直接给答案"的实证对比
- 目前**最直接的因果证据就是 Bastani PNAS 2025**：GPT Tutor（护栏：不给答案、给提示）消除 Base 组 -17% 的伤害但也无显著正效应（§1.1）`[已读原文]`。
- **Khanmigo 两年试验是"不给答案"策略在真实课堂的反面警示**：学生不买账、参与率崩塌（§1.5）`[已读原文]`。Hechinger 的标题即点题："Students didn't get answers from Khanmigo. They didn't want its questions, either."（2026-09-21，转引自 EdWorkingPapers 页面）
- 中国 2027 农村 RCT 的四臂设计（AID vs AIG）将给出该问题的**大规模因果答案**（§1.6）`[已读原文]`。
- 模型训练侧的 2026 新工作：PEARL，"Training Socratic Tutors with Pedagogically Aligned Reinforcement Learning"（arXiv:2605.29582，2026-05-28）`[已读原文-元数据]`——用 RL 对齐苏格拉底式教学行为（尚为预印本）。
- 结论提法建议：**"护栏（不给答案）能防止伤害，但简单护栏降低使用意愿；有效区间是'先 2–3 轮引导再逐步给答案'（AIG 模式），其有效性正在被检验"**。

### 4.2 提示层级（hint ladder）/分步提示
- 经典基础：VanLehn 2011（*Educational Psychologist*, DOI: 10.1080/00461520.2011.611369）`[已读原文-元数据]`：人辅导≈智能辅导系统（ITS）效果相当（"answer-based < step-based ≈ human"，步骤级反馈是关键）。LLM 辅导研究的"分步优于整题"设计大多以此为据。
- LLM 时代实证：Bastani 的 GPT Tutor 护栏即"提示+反馈不直达答案"；Tutor CoPilot 的消息分析显示引导式提问策略增多（§1.4）；"step-based"效果亦可参考 MATHWELL/MathDial 等基准中对 pedagogical 属性的标注（§4.3）。
- 专门的"hint ladder"LLM 实证研究本期未检索到独立 RCT → 未核实清单。

### 4.3 LLM 出题/辅导质量基准
| 基准/论文 | 出处 | 内容 | 关键发现/用途 |
|---|---|---|---|
| **MathDial**（Macina 等，2023-05-23，arXiv:2305.14536） | https://arxiv.org/abs/2305.14536 `[已读原文-元数据]` | 基于 GSM8K 数学推理问题构建的真师-生辅导对话数据集（教师为真人） | 评估 LLM 辅导对话的教学属性；发现模型常"讲不停、不问为什么" |
| **MATHWELL**（Christ, Kropko, Hartvigsen，2024-02-24，arXiv:2402.15861） | https://arxiv.org/abs/2402.15861 `[已读原文-元数据]` | 用教师标注训练"能出教育性数学应用题"的 LLM | 出题质量基准：GPT-4 出的题常不可解/不适龄；教师标注能显著改善 |
| **TutorEval / "Language Models as Science Tutors"**（Chevalier, Geng, Wettig, Chen，2024-02-16，arXiv:2402.11111） | https://arxiv.org/abs/2402.11111 `[已读原文-元数据]` | 用教材"教学目标"构造的辅导质量评测（TutorEval） | GPT-4 等在"引导式达成教学目标"上表现有限 |
| **SocraticLM**（Liu, Huang, Xiao, Sha, Wu；NeurIPS，Crossref 记录 2024） | Crossref: 10.52202/079017-2721 `[已读原文-元数据]` | "SocraticLM: Exploring Socratic Personalized Teaching with Large Language Models" | 苏格拉底式个性化教学模型与评估（检索注意：此为 Crossref 记录的会议信息，NeurIPS 年份以记录为准） |
| **UniTutor** | 未找到 `[未核实]` | — | 委托方线索存在；本轮 arXiv/Crossref 均未检索到该名条目 |
| **STEP（"Bridging the Novice-Expert Gap…"）**（Rose E. Wang, Qingyang Zhang, Carly Robinson, Susanna Loeb 等，arXiv:2310.10648，2023-10-16） | https://arxiv.org/abs/2310.10648 `[已读原文-元数据]` | LLM **模拟"犯典型错误的学生"**让新手教师练习纠错辅导；对教师后续辅导话语的现场影响 | "LLM 模拟学生"用于教师培训的代表作（即委托方线索中的 STEP/step-by-step remediation） |
| **MalruleLib**（2026-01-06，arXiv:2601.03217） | https://arxiv.org/abs/2601.03217 `[已读原文-元数据]` | 大规模"可执行的错误概念推理+步骤轨迹"，用于建模学生思维 | 模拟学生方向的 2026 新基建 |
| **"Simulated Students in Tutoring Dialogues: Substance or Illusion?"**（Scarlatos 等，2026-01-07，arXiv:2601.04025） | https://arxiv.org/abs/2601.04025 `[已读原文-元数据]` | 评估 LLM 模拟学生的真实性 | 2026 年对"模拟学生"可信度的批判性检验 |
| **Generative Students**（Lu & Wang，arXiv:2405.11591） | https://arxiv.org/abs/2405.11591 `[已读原文-元数据]` | LLM 模拟学生画像用于题目质量评估 | 出题/测评质检用途 |
| **MUSE**（2026-10-26，arXiv:2610.36367） | https://arxiv.org/abs/2610.36367 `[已读原文-元数据]` | 揭示 LLM 辅导在"多解法编程题"上的响应缺口 | 辅导系统对非标准解法学生的适配缺陷 |
| **CLASS**（Pianta 等，Classroom Assessment Scoring System） | 未在本轮核实 `[未核实]` | 传统课堂互动观察框架（非 LLM 原生） | 委托方线索"CLASS 话语分析框架"可能指此；也可能指 LLM talk-move 分类（如 Kupor/Demszky 2023 "Measuring Five Accountable Talk Moves"，arXiv:2311.10749 `[已读原文-元数据]`）。正式文档引用前需确认所指 |

### 4.4 LLM 数学可靠性 + "代码执行做确定性校验"
- **PAL: Program-aided Language Models**（Gao, Madaan 等，arXiv:2211.10435，2022-11-18，ICLR 2023）`[已读原文-元数据]`：让模型写程序来算数学，把推理外包给解释器，显著降低算术错误——"**确定性校验**"思路的原始出处。
- **MathChat**（Wu 等，arXiv:2306.01337，2023-06-02）`[已读原文-元数据]`：多智能体对话求解数学难题，含"写代码验证答案"环节。另有后续基准 MathChat（Liang 等，arXiv:2405.19444）测多轮数学推理与指令跟随。
- 含义：家庭学习产品中，数学判定/对错反馈不应让纯 LLM 口算，应走"LLM 生成程序 → 执行验证（SymPy/解释器）→ 再反馈"的管线；这有明确文献依据（PAL/MathChat），且与 4.3 的出题基准（MATHWELL 发现 GPT-4 出题不可解）互为支撑。

### 4.5 LLM 作为"模拟学生"用于教师培训
- 核心实证：STEP（§4.3，arXiv:2310.10648）：模拟"有系统错误的学生"，新手教师练习纠错；后续现场检验显示使用过该工具的教师在线辅导中纠错话语质量提升（细节以论文为准）。
- 2026 年批判性跟进："Simulated Students in Tutoring Dialogues: Substance or Illusion?"（arXiv:2601.04025）——模拟学生的言行是否真实反映学生思维仍存疑。
- 对"家长一起学"场景的迁移含义：LLM 模拟"孩子角色"给家长做亲子沟通练习，是一个有文献支撑但尚未被家庭产品验证的方向。

---

## 5. 机构综述与指南（对"证据仍然薄弱"的官方判断）
`[仅搜索摘要]`（以下 URL 均在搜索结果中直接可见；因反爬/时间限制未逐字打开，引用"原话"前需再核对）

| 机构/文件 | 年份 | 要点 | URL |
|---|---|---|---|
| **UNESCO《Guidance for Generative AI in Education and Research》**（Miao & Holmes） | 2023-09 | 全球首个 GenAI 教育指南；基于 193 国调查；提出 7 步监管与数据保护；**建议设定使用年龄下限（13 岁）**（此细节需回原文核对） | https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research |
| **美国教育部 OET《AI and the Future of Teaching and Learning》** | 2023-05 | 核心信息："Humans in the loop"；AI 强化而非取代教学；呼吁建立证据基础 | https://www.ed.gov/sites/ed/files/documents/ai-report/ai-report.pdf |
| **EEF（英国教育捐赠基金会）** | 2025 | 启动 GenAI 对认知影响的专项研究计划，聚焦学习者是否把思考"卸载"给 AI（recall/planning/reasoning/drafting）——其立项本身就是"现有因果证据薄弱"的官方表态 | https://educationendowmentfoundation.org.uk/news/new-research-generative-ai-on-cognition |
| **Nesta《Educ-AI-tion Rebooted?》** | 2024 | 探索性报告；强调偏见/证据缺口风险 | https://media.nesta.org.uk/documents/Future_of_AI_and_education_v5_WEB.pdf |
| **Stanford SCALE 证据库综述** | 2025–2026 | 判断：K-12 生成式 AI 的因果证据"直到最近才显著增长"（即此前稀薄） | https://scale.stanford.edu/ai/evidence-base-review/evidence-base-ai-k12-november-review |
| **Hechinger Report（Proof Points）** | 2025 | 报道有审计发现 AI 教育元分析质量缺陷 | https://hechingerreport.org/proof-points-ai-education-meta-analysis |
| OECD | — | 本期未定位到 2025–2026 专门证据综述 → 未核实清单 | — |

---

## 6. 家长相关

### 6.1 中国（中国青年报社社会调查中心）
- **"AI 时代家庭教育"专项调查（2026-05-28 发布，中青报第 08 版）** `[已读原文]`
  - 样本：**1,336 名中小学生家长**；孩子学段：小学 39.9%、初中 42.3%、高中 17.8%；城市分布：一线 39.1%、二线 37.4%、三四线 20.3%、城镇/县城 2.7%、农村 0.5%（**农村样本极少，解读需谨慎**）。
  - 关键数字（原文）：
    - **75.4%** 受访家长表示孩子使用过生成式 AI；一线城市最高 **82.0%**；
    - **72.6%** 支持孩子使用 AI（21.3% 非常支持；51.3% 比较支持"认为需合理引导"；22.7% 中立"视情况而定"；4.7% 反对）；
    - 家长做法：62.7% 动态监督使用行为；55.2% 鼓励参与 AI 实践创作；**51.0% 主动学习 AI 知识提升自身数字素养**；**49.9% 制定 AI 家庭使用规则**；39.8% 多关注孩子情感需求。
  - 来源：https://zqb.cyol.com/pc/content/202605/28/content_426304.html
- **另一篇中青报报道（2025-12-15，"当AI成为'标配'，青少年何以'适配'"）** `[仅搜索摘要]`：超六成中小学生用过 AI（18.3% 经常用）；**71.0% 用 AI 辅助完成作业**；高中生使用率 69.5%；约五成家长观察到孩子用 AI 写作业后的消极变化，最集中是"独立解题能力下降"（35.0%）；62.6% 认为知识面拓展、59.8% 认为创造力被激发；仅三成多家庭制定了 AI 使用规则；农村家长"不管不问/一刀切禁止"比例更高：http://m.cyol.com/gb/articles/2025-12/15/content_KaRW2eiBPN.html

### 6.2 美国（Pew Research）
`[仅搜索摘要]`（pewresearch.org 从本机不可达；URL 在搜索结果中直接可见）
- "What parents say about their teen's AI use"（2026-02-24）：**仅 51% 家长知道自己的青少年在使用 chatbot**（约 30% 不确定）；仅约四成家长与孩子谈过 AI：https://www.pewresearch.org/internet/2026/02/24/what-parents-say-about-their-teens-ai-use/
- 同日报告正文：青少年自报 64% 用 chatbot（对照家长认知 51% → **家长显著低估**）：https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/
- Pew 家长屏幕时间报告（2025-10）：5–7 岁 3%、8–10 岁 7% 用 AI chatbot：https://www.pewresearch.org/wp-content/uploads/sites/20/2025/10/PI_2025.10.08_Parents-Kids-Screens_REPORT.pdf
- 委托方线索"皮尤 2025 'Parents and AI'"：未定位到以此为名的 2025 报告；最接近的是上述 2025-10 与 2026-02 家长相关数据。→ 见未核实清单。
- （Common Sense 家长调查本期未单独核实 → 未核实清单）

### 6.3 对家庭场景产品的含义（笔记判断，非引用）
- 家长不是"AI 素养空白"群体：中国 75%+ 家庭孩子已接触 AI，51% 家长主动自学 AI——"给家长补课"是真需求且已有自我服务行为。
- 家长的两难高度一致（中美）：既认可拓展视野/效率，又担心"独立解题能力下降"；**规则制定率低（<50%）**说明"帮家庭建立使用规则"是产品空白点。
- 家长对孩子 AI 使用的**认知缺口**（美国 64% vs 51%）说明产品需要"家长可见性/共同参与"设计，而非只服务孩子。

---

## 7. 总表：研究 → 样本/设计 → 关键数字 → 说明什么 → 局限

| # | 研究 | 样本/设计 | 关键数字 | 说明什么 | 局限 |
|---|---|---|---|---|---|
| 1 | Bastani 等，PNAS 2025（土耳其） | ≈1,000 高中生，3 臂现场实验 | 练习：Base +48% / Tutor +127%；闭卷后测：**Base −17%**、Tutor 无显著差异 | 无护栏 AI=拐杖，损害学习；护栏防伤害但不增益 | 短期；单科；存在正式更正；无长期保持测量 |
| 2 | Kestin 等，Sci Rep 2025（哈佛） | N=316（AI 142 vs 课堂 174）RCT，单课程单元 | 学习增益**>2 倍**，用时更少；d≈0.63（低估），p<10⁻⁸ | 精心设计的 AI 辅导可超主动学习课堂 | 单元短、新奇效应、研究者设计 AI 条件、无延迟后测 |
| 3 | De Simone 等/世界银行，尼日利亚 2025 | RCT，高一学生，6 周 Copilot（GPT-4） | 综合 **+0.31 SD**；英语 **+0.23 SD**；≈1.5–2 年常规学习量；女生/高基线者更大 | 低资源场景高性价比 | 基线极低的对照、6 周、换算"年学习量"依赖假设 |
| 4 | Wang 等，Tutor CoPilot 2024（预印本） | 900 导师/1,800 学生 RCT（随机化到导师） | 掌握率 **+4pp**；弱导师学生 **+9pp**；$20/导师/年 | AI 应该**增强人**而非替代人 | 预印本；利益相关披露；掌握≠统考成绩 |
| 5 | Oreopoulos & Low，Khanmigo 2026 | 18 所初中**两年**整群 RCT | **+0.06–0.08 SD/年**（≈无 AI 的 Khan 练习）；中位学生仅 1/3 练习日用；错题环节仅 17% 与 AI 对话 | 商业产品在真实课堂=参与瓶颈；"不给答案"设计遇冷 | 补救班学生；自愿低使用≠AI 无效 |
| 6 | Song 等，中国农村 RCT（注册） | 7 校 80 班；基线 3,587；AID/AIG/Check/对照四臂 | 主结局 2027-06 县统考（未出结果） | "直接给答案 vs 引导"与"家长介入"的大规模因果证据 | 尚未开始干预 |
| 7 | Deng 等，C&E 2025 元分析 | 69 实验（2022–24） | 成绩 **g≈0.712**；感知 0.456；高阶 0.457 `[仅搜索摘要]` | ChatGPT 总体正效应的"正典" | 短期研究者实验为主；ScienceDirect 原文未能直读 |
| 8 | Wang & Fan，HSSC 2025 | 元分析 | 原 g=0.867 → **2026-04 撤稿** | 反面教材：引用前查撤稿状态 | 数据"discrepancies"；作者未回应 |
| 9 | HSSC 2026 综合元分析 | 53 项研究 | 成绩 **g=0.40**；高阶 0.72；动机 0.81；反馈 1.27；游戏化 0.24(ns) | **效应量显著缩水**；反馈类最强 | 异质性大；同刊刚撤稿过同主题 |
| 10 | Educ Sci 2026 数学元分析 | 22 研究/46 样本/N=5,232 | **g=0.534**；小样本研究效应更大；时长无调节 | 数学中等效应；小样本膨胀信号 | 预注册但审稿层级一般 |
| 11 | Lee 等，CHI 2025 | 319 知识工作者，936 案例 | 对 AI 信心↑ → 批判性思维↓ | 信心是卸载的调节器 | 自报、横断面、非学生 |
| 12 | Gerlich 2025，Societies | 666 人混合方法 | AI 使用与批判性思维负相关；认知卸载中介；年轻人更依赖 | 卸载-思维关联的流行证据 | 相关性、cohort 混杂 |
| 13 | Kosmyna 等 2025（EEG） | 54 人（第 4 期 18） | LLM 组脑连接最弱；归属感最低；引用自己文章最差 | "认知负债"的神经证据 | **样本极小**、未评审；已有正式批评（arXiv:2601.00856） |
| 14 | Phang 等/OpenAI 2025 | 300 万对话分析+4,000 问卷+**RCT 近 1,000×28 天** | 极高使用量与依赖指标上升相关 | 平台级证据：重度使用关联依赖 | 相关性；语音效应"微妙" |
| 15 | Fang 等/MIT 2025 | **4 周 RCT n=981** | 实验条件无效应；**自愿多用者孤独/依赖/问题使用更差** | 最严谨的陪伴-心理证据：是选择效应为主 | 大学生样本为主；4 周短 |
| 16 | CSM 2025（伴侣） `[仅搜索摘要]` | 美国青少年调查 | 72% 用过 AI 伴侣；1/3 向其倾诉严肃问题；CSM 建议 <18 禁用 | 陪伴产品的风险基线 | 自报；横断面 |
| 17 | Gallup/Walton 2025 `[仅搜索摘要]` | 2,232 名教师 | 60% 用过 AI；30% 每周用；周省 5.9h≈年 6 周 | 教师已规模化自用，但缺乏指引 | 自报；产出质量未测 |
| 18 | Pew 2025-12/2026-02 `[仅搜索摘要]` | 美国青少年/家长 | 54% 用 chatbot 做作业；12% 情感支持；家长认知 51% | 学生使用一年翻倍级增长；家长低估 | 自报 |
| 19 | Turnitin `[仅搜索摘要]` | 2.8 亿份论文 | 990 万份 ≥80% AI；2026 初 14.8%（第三方汇编） | 代写规模检测口径参考 | 检测器误报争议大 |
| 20 | 中青报 2026-05 `[已读原文]` | 1,336 名家长 | 75.4% 孩子用过 GenAI；72.6% 支持；49.9% 有规则 | 中国家庭高渗透+规则真空 | 农村样本 0.5%；自报 |
| 21 | VanLehn 2011 | 元分析（辅导形态对比） | 人辅导≈step-based ITS > answer-based | "步骤级反馈"是辅导有效性的老答案 | 前生成式 AI 时代 |
| 22 | PAL/MathChat 2022–23 | 基准论文 | 程序执行验证大幅降低数学错误 | 数学判定要走"代码执行"管线 | 任务域有限 |

---

## 8. 证据强度与局限（总评）

1. **因果证据增长很快但成熟度低。** 2024–2026 出现了一批高质量 RCT（PNAS/Sci Rep/世界银行/Annenberg），但除 Khanmigo 外周期都短（单课单元–6 周–1 学年量级），且几乎都以**即时后测**为主；"AI 辅导对长期学习习惯/延迟保持的影响"基本空白。唯一用"统考做主结局"的大规模研究（中国农村）2027 年才出数。
2. **元分析效应量正在系统性缩水**：0.867（撤稿）→ 0.712（Deng 2025）→ 0.40–0.53（2026 新元分析）。模式与教育技术文献一贯的"效应量随研究成熟衰减"一致；且已有审计指出该领域元分析方法学缺陷。正式文档引用效应量时应**动态标注"早期元分析被撤稿/缩水"**。
3. **"效果"高度依赖设计**：给答案=伤害或无益（Bastani；Khanmigo 参与崩塌）；精设计的引导式=增益（Kestin；世行）；反馈/评估类应用效应最大（HSSC g=1.27）。**"AI 替代教师辅导"没有证据支持，"AI 增强人（教师/家长）"有正面证据**（Tutor CoPilot）。
4. **风险证据以相关为主**：认知卸载链（Lee/Gerlich）与 AI 陪伴链（OpenAI/MIT/CSM）都指向同一方向，但机制性因果证据少；唯一 RCT（MIT）显示的是**自愿重度使用与坏结局相关**（选择效应）。EEG 证据（Kosmyna）样本太小且有正式批评，只能作"值得警惕"而非"已证实"。
5. **测量口径问题普遍**：学生使用多为自报（家长认知还有系统性低估）；Turnitin 类检测数据有误报争议；元分析被小样本膨胀污染（数学元分析自己都显示小样本效应更大）。
6. **对中国家庭场景的适用性缺口**：现有 RCT 几乎全部在美/欧/土/尼日利亚完成；中国唯一公开注册的大规模因果研究要到 2027-09 才出分析。中青报调查提供了渗透率与态度，但没有成绩结果。**产品决策无法依赖"中国本土因果证据"，需要借用国际证据+自有实验设计**。

---

## 9. 目前可以比较有把握下的结论
1. **无护栏"给答案"式 AI 在练习中提升表现、损害随后的独立成绩**（Bastani，PNAS 2025，已核实）。
2. **精心设计的引导式 AI 辅导可以产生正向学习效应，短期效应量可观**（Kestin d≈0.63+；世行 0.23–0.31 SD）——但都来自"高设计投入"场景，不能推广到开箱即用的产品。
3. **真实课堂中商业 AI 辅导产品的增益很小**（Khanmigo 两年 0.06–0.08 SD/年，且与无 AI 的练习平台相当），瓶颈是学生参与而非模型能力。
4. **AI 增强真人（教师/家长）比 AI 替代真人更有证据**（Tutor CoPilot +4pp/弱者 +9pp、成本极低）。
5. 元分析总体正效应，但**早期大效应量不可信**（撤稿+缩水+小样本膨胀），当前可信区间更接近 g≈0.4–0.5。
6. 重度 AI 使用与**依赖指标、孤独感上升存在一致的相关性**（OpenAI/MIT 两支独立证据），但因果方向未确立。
7. 家长（中美一致）：**认可价值、担心依赖、规则制定率低、对孩子的使用有认知缺口**——"家长侧工具/规则共建"是真实空白。
8. 面向未成年人的"AI 伴侣"功能在美已触发 FTC 调查、州立法与诉讼，**合规风险明确**。
9. 数学场景的技术对策有成熟文献：**LLM 生成程序+执行验证**（PAL/MathChat）与**教师标注式出题**（MATHWELL）。
10. 苏格拉底式"完全不给答案"不是免费午餐：防伤害但可能杀死参与（Khanmigo）；"有限引导+逐步给答案"是正在被检验的中间态（中国 2027 RCT 的 AIG 臂）。

## 10. 还不能下结论的部分
1. **长期效应**：没有任何研究测过 AI 辅导的延迟保持（>1 学年）与习惯形成。
2. **中国本土因果效果**：唯一注册的大规模 RCT（湖南农村四臂）要到 2027 年 9 月才有分析。
3. **对高阶思维/创造力的真实影响**：元分析里该类效应异质性极大（0.24–1.27），测量工具不统一；被撤稿论文恰是此结论的主要来源。
4. **AI 陪伴是否"导致"心理健康恶化**：RCT 显示条件操纵无效应、自愿使用相关变差——因果解释仍开放。
5. **EEG"认知负债"**：样本 54/18，有正式批评（复现性、EEG 方法、报告不一致），不能当作已确立证据。
6. **生成式 AI 对统考成绩的观察性证据**：PISA/TIMSS/全国统考层面暂无 published 分析。
7. **"hint ladder"独立 RCT、LLM 评分可靠性的系统性测量**：未定位到 2025–2026 决定性研究。
8. **家长的 AI 使用对子女成绩的影响**（"家长用 AI 辅导孩子"的因果证据）：完全空白——这恰是本产品主打场景。

---

## 11. 未核实 / 没找到清单（正式文档不得当作事实引用）
| 线索 | 状态 |
|---|---|
| Bastani 实验"考试前提醒（reminder）"条件及其结果 | **未核实**：PNAS 摘要无此条件；SSRN 工作论文页无法打开 |
| "Wang & Fan 2025 BJET" | **证伪**：实际发表于 HSSC（非 BJET）且 2026-04 已撤稿（DOI: 10.1057/s41599-025-04787-y） |
| Deng et al. "2024/2025" | 部分证实：实际为 C&E 2025 年 4 月号（在线 2024-12），DOI 10.1016/j.compedu.2024.105224；效应量数字来自搜索摘要，原文页被反爬拦截 |
| UniTutor | **没找到**：arXiv/Crossref 检索无此名条目 |
| CLASS 话语分析框架 | **未核实**：可能指 Pianta 的 Classroom Assessment Scoring System，也可能指 LLM talk-moves 研究（Kupor & Demszky 2023 等）；需确认所指后再引 |
| Khanmigo RCT 的博客转述（softbook.app "0.06–0.08 SD, 18 schools"） | 数字已被一手来源证实（EdWorkingPapers 26-1551），但博客本身不作为来源 |
| 世界银行尼日利亚实验的"后续研究" | **没找到**（本期未检索到已发表的后续论文） |
| OECD 关于生成式 AI 教育效果的 2025–2026 专门证据综述 | **没找到** |
| Pew "Parents and AI"（2025，以此为名的报告） | **没找到**；最接近的是 2025-10 家长屏幕时间报告与 2026-02 家长认知数据 |
| Common Sense Media 教师侧 2025–2026 新调查、RAND 2025–2026 教师调查 | **没找到/未核实** |
| EEF "证据薄弱"的逐字原话 | **未核实**：EEF 页面 403；仅有立项主题（AI 认知卸载研究计划）来自搜索摘要 |
| UNESCO 年龄下限（13 岁）建议的逐字表述 | **未核实**：来自搜索摘要，引用前需打开 UNESCO PDF |
| 美国 OET 报告核心信息（"humans in the loop"等五主题） | **未核实**：来自搜索摘要，URL 可见未打开 |
| Gallup/Walton、EdWeek、Pew、Turnitin、FTC、SB 243、Character.AI 诉讼、CSM 72% 等标注 `[仅搜索摘要]` 的所有数字 | 来源 URL 真实存在于搜索结果，但原文未逐字打开；正式文档引用这些数字时应保持"转引"措辞或由主笔再核 |
| Kosmyna 论文中 LLM 组"第 4 期脑连接"细节 | 已核（arXiv 摘要），但正式发表状态：未评审 |

---

### 附：本期检索约定与可复用入口
- Crossref API：`https://api.crossref.org/works?query.bibliographic=...`（书目/DOI 核实）
- PubMed eutils：`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=...&rettype=abstract`
- arXiv API：`https://export.arxiv.org/api/query?...`
- Semantic Scholar API：`https://api.semanticscholar.org/graph/v1/paper/DOI:...?fields=title,abstract,...`
- 被反爬拦截的站点（本期经验）：pnas.org、sciencedirect.com、pmc.ncbi.nlm.nih.gov（reCAPTCHA）、ed.gov、educationendowmentfoundation.org.uk、pewresearch.org（网络不可达）
