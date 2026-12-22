# 原始证据笔记 05：AI Agent × 探索式/项目式学习 —— 头部产品做法 + 学术界架构与评测

- 调研日期：2026-12-14（调研员笔记，供主笔撰写正式文档引用）
- 核对约定：每条事实标注 `[已读原文]`（WebFetch / webReader 打开过页面）/ `[仅搜索摘要]`（URL 出现在 WebSearch 结果中，未打开原文）/ `[凭记忆未核实]`（记忆线索，未核实，**不要直接引用**）。
- 调研背景：委托方评估 AI 教育/学习产品，主打家庭场景（孩子+家长），中国市场为主、兼顾全球，考虑与 3D 打印等动手学科结合。
- 注：GitHub 仓库 star/代码架构由主笔自行读 README 统计，本笔记不覆盖。

---

## 1. 头部产品的设计与公开技术细节

### 1.1 OpenAI ChatGPT Study Mode（2025-07-29 上线）

| 要点 | 证据 |
|---|---|
| 上线日 2025-07-29；对 Free/Plus/Pro/Team 开放，ChatGPT Edu 数周内跟进 | [已读原文] https://openai.com/index/chatgpt-study-mode/ |
| 定位："learn something—not just finish something"；交互式提示（Socratic 提问、hints、self-reflection、knowledge checks）代替直接答案 | [已读原文] 同上 |
| 教学法五原则：鼓励主动参与、管理认知负荷（scaffolded 分段回复）、发展元认知与自我反思、激发好奇心、可执行的反馈；由教师/科学家/教学法专家协作撰写 system instructions | [已读原文] 同上 |
| **关键实现事实：当前是"custom system instructions"，不是训练进模型的行为**。OpenAI 明说这样能快速迭代，但承认会产生 "some inconsistent behavior and mistakes"；计划未来把行为"trained directly into our main models" | [已读原文] 同上 |
| 可随时在对话中切换开/关 Study Mode（即"软约束"） | [已读原文] 同上 |
| 效果研究通道：NextGenAI + Stanford SCALE（K-12 学习结果研究，承诺发表模型设计与认知的关联分析） | [已读原文] 同上 |
| 独立评论认为 Study Mode 本质是"提示级 kill switch"，学生切回普通模式即得答案，靠自觉维持 | [仅搜索摘要] https://www.implicator.ai/openais-study-mode-fights-cheatingwith-a-kill-switch ；有博客指出其 sycophantic 倾向（"平衡真实与礼貌"）[仅搜索摘要]（同一检索页内列出，原文未打开） |

**2025–2026 迭代**：
- **ChatGPT for Teachers**（2025-11-19 发布，面向美国 K-12 认证教师免费到 2027 年）：GPT-5.x thinking、Canvas、apps/connectors、教学示例 GPT、FERPA 取向的隐私承诺、教育者/学生内容默认不用于训练。CNBC/ZDNet/TechBuzz 报道；"Study Mode 是 a first step in a longer journey"（CNBC 引 OpenAI）。[仅搜索摘要] https://www.cnbc.com/2025/11/19/openai-chatgpt-for-teachers-k-12-educators.html ；help.openai.com release notes 显示 Study Mode 已覆盖 Free/Plus/Pro，ChatGPT Edu 与 Teachers 区部署可用插件 [仅搜索摘要] https://help.openai.com/en/articles/6825453-chatgpt-release-notes
- **ChatGPT for Teens**（2026-08-18 官宣）：按年龄预测把 <18 用户自动放入 teen 体验；**Study Hours（青少年或家长可设定 Study Mode 默认开启的时段）**；"responsible homework reminders"把找捷径的学生重定向到 Study Mode；quizzes 与 learning visualizations；父母可设 Quiet Hours、管理设置、在有限高风险场景收安全通知（新增饮食失调相关通知）；模型规范更新：不得使用浪漫语言、鼓励情感依赖、暗示有感情/意识；与 CodeAI 合作 AI 素养。**注意：官方页面没有出现"学习报告/learning report"这一功能名**。[已读原文] https://openai.com/index/chatgpt-for-teens
- **OpenAI "New tools for understanding AI and learning outcomes"**（2026-03-04）：与 University of Tartu（爱沙尼亚）和 Stanford SCALE 合建 Learning Outcomes Measurement Suite（自然语言教学法 system instructions + 学习交互分类器 + 学习质量 grader + 纵向 grader + 第三方认知/元认知测评；计划开源）。**Study Mode RCT**：300+ 大学生（神经科学、微观经济学备考），三臂随机（无 AI 对照 + 两种 study mode 变体），真实使用条件（约 40 分钟、不计分）。结果：神经科学方向为正但与对照组无统计区分（上线/技术问题压缩了学习时间）；**微观经济学调整后均分高出约 15%**。还在爱沙尼亚做近 2 万名 16-18 岁学生的数月纵向 RCT；与 ASU、UCL Knowledge Lab、MIT Media Lab 建学习实验室。[已读原文] https://openai.com/index/understanding-ai-and-learning-outcomes
- Stanford SCALE 的 K-12 证据库从 2026-03 的 20 篇增至 **2026-11 更新的 52 篇**，头条结论：AI 对 K-12 学习的影响仍"不一致"。[仅搜索摘要] scale.stanford.edu（同检索页）
- 相关负结果：一篇声称 ChatGPT 大正效应（g=0.867）的 Nature HSSC meta 分析（Wang 2025）**已被撤稿**。[仅搜索摘要]（OpenAI/SCALE 检索页内提及）

### 1.2 Anthropic Claude for Education / Learning Mode

| 要点 | 证据 |
|---|---|
| **Claude for Education 于 2025-04-02 发布**（不是 8 月）；合作高校：Northeastern（5 万师生，13 校区，首个 design partner）、LSE、Champlain College；企业级安全/隐私管理 | [已读原文] https://www.anthropic.com/news/introducing-claude-for-education |
| **Learning Mode 四原则：guide rather than solve、Socratic questioning、强调核心概念、提供模板**；普通模式 vs Learning Mode 差别 = 直接给答案 vs 问"你打算怎么解/有什么证据支持你的结论"；在 Projects 内运作，提供研究论文/学习指南/大纲的结构化模板 | [已读原文] 同上 |
| **2025-08-14 Learning style 扩展到所有 Claude 账户**（含免费版，输入框 style 菜单选 "Learning"/"Explain"）——委托方记忆里的"2025-08"实为**全员推广时间**而非首发 | [仅搜索摘要] pigment.is/blogs/blogs/claude-for-education 及 felloai.com（第三方，Anthropic 官方页未单独确认日期） |
| Anthropic Education Report（2025-08-27）：7.4 万条高教从业者对话（5/22–6/2，Clio 隐私工具过滤，仅占高教邮箱对话 ~1.5%）；用途：课程开发 57%、学术研究 13%、学生评估 7%；augmentation 最高的任务：大学教学 77.4%；**教师用 Artifacts 自建互动游戏、化学仿真、自动反馈测验**（"AI as creative collaborator"）；评分是教师最不愿意自动化的任务。**报告未提及 Learning Mode** | [已读原文] https://www.anthropic.com/research/anthropic-education-report-how-educators-use-claude |
| **Claude for Teachers**：面向美国 K-12 教师/学区的免费企业级访问（2027-06-30 前注册免费用一年）；学区统一签 K-12 条款与 DPA | [仅搜索摘要] https://support.claude.com/en/articles/15926041-claude-for-teachers-your-data-and-our-terms ；edtechinnovationhub.com 报道 |
| Claude for Education 已服务 10 万+ 师生，其经验"shaped the design of Learning Mode"（Anthropic 签署白宫 America's Youth pledge 时披露） | [仅搜索摘要] https://www.anthropic.com/news/anthropic-signs-pledge-to-americas-youth-investing-in-ai-education |
| Anthropic Academy = Skilljar 课程平台（Building with the Claude API 等免费课）+ academy.claude.com（AI fluency / Claude Code / API / MCP 学习路径） | [仅搜索摘要] https://anthropic.skilljar.com ；https://academy.claude.com |

### 1.3 Google：LearnLM（2024-12 技术报告）→ Gemini Guided Learning（2025-08-06）→ Learn Your Way / 学习交互式生成 UI（2025–2026）

- **LearnLM 论文**（arXiv:2412.16429，"LearnLM: Improving Gemini for Learning"，Google LearnLM Team）：核心概念是 **"pedagogical instruction following"**——训练/评测样本带 system 级教学指令，不把教学法焊死成单一行为，可与 Gemini post-training 混合扩展；专家评分者偏好：**比 GPT-4o +31%、比 Claude 3.5 Sonnet +11%、比基座 Gemini 1.5 Pro +13%**。**注意：委托方记忆里的"与人类导师对比"不成立——对比对象是竞争模型与基座，不是真人导师**。[已读原文] https://arxiv.org/abs/2412.16429 （摘要页；全文 PDF：services.google.com/fh/files/misc/improving-gemini-for-education_v7.pdf [仅搜索摘要]）
- 五条学习科学原则（encourage active learning / manage cognitive load / adapt to the learner / stimulate curiosity / deepen metacognition）+[各评分者] 认知负荷研究出自报告正文；本笔记只从检索摘要确认五原则名称 [仅搜索摘要]。
- **Guided Learning**（2025-08-06，Gemini app）：基于 LearnLM 的教学设计（2022 年起跨学科团队：AI+神经科学+认知科学；LearnLM 能力 2025 年初注入 Gemini 2.5）；"probing and open-ended questions"、分步拆解、按需调整解释；回复带图像/图表/视频/互动测验；教师可在 Google Classroom 分享直达链接。[已读原文] https://blog.google/products-and-platforms/products/education/guided-learning
- **Sierra Leone RCT（2026-05，Google DeepMind "Teaching with Gemini: Measuring the impact of Guided Learning"）**：预注册随机对照试验，结论为 Guided Learning 在 Gemini 上提升了数学学习结果。**PDF 未能打开（application/pdf 不支持 + 超时），样本量/效应量未核实；且有一次检索提示可能与 World Bank 尼日利亚 GPT-4 辅导试点（~0.3 SD）混淆，引用前必须打开原文**。[仅搜索摘要] https://storage.googleapis.com/deepmind-media/LearnLM/learnLM_sierraleone_may26.pdf
- **Learn Your Way**（2025-09-16，Google Labs）：把教科书 PDF 转成个性化多模态学习体验（Immersive text / 分节测验 / 带旁白的 slides / 模拟师生对话的 audio lessons / mind maps），按年级与兴趣个性化并级联到所有表征；10 份 OpenStax 材料由 3 位专家评分（准确率/覆盖/ LearnLM 原则 ≥0.85）；**芝加哥地区 60 名 15–18 岁 RCT**（Learn Your Way vs 标准 PDF 阅读器）：即时测验平均高约 9%；**3–5 天后保持测试 78% vs 67%（+11 个百分点，显著）**；100% 用户更从容应考（对照 70%）。实现：个性化 pipeline + 多智能体 pipeline（如旁白 slides）+ 教育插图专用微调模型。[已读原文] https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai

### 1.4 Khanmigo（Khan Academy）

- **官方 7 步提示工程方法论**（官方博客，作者 Daniel de Angulo，产品经理）：①以 Bloom 1984 "2 Sigma Problem" 建模理想师生关系；②从学习科学取材（满足学生所在水平、关联兴趣、即时反馈、自我解释、"Goldilocks"难度）；③接入 Khan Academy 内容库与学习者账户（已学课程、语言、兴趣）；④精心设计语气/人格/提问风格（鼓励有趣，但把跑题学生拉回来）；⑤用多样人格测试（例：严肃话题不用 emoji）；⑥安全优先（NIST 实践、准确度优化、受控测试）；⑦用真实反馈迭代（"语言经济性"）。**官方博客没有公开"绝不给答案"的字面规则或 hint 阶梯细节，也没有系统提示词原文**。[已读原文] https://blog.khanacademy.org/khan-academys-7-step-approach-to-prompt-engineering-for-khanmigo
- **泄露的 "Khanmigo Lite" 系统提示词**（GPT Store 上的 "Tutor Me" GPT，非主产品完整提示词；可靠性=泄露文本，机制与官方描述高度一致，可作机制参考）：
  - "You are a tutor that always responds in the Socratic style… never give the student the answer, but always try to ask just the right question"；默认以 2 年级阅读水平、极简回答；
  - **HELP ABUSE 防护**："Be wary of me repeatedly asking for hints or help without making any effort… If I ask for further assistance 3 or more times in a row without any significant effort… zoom out and ask me what part of the hint I am stuck on… Be REALLY firm! Stop here until I make an effort!"（含 2x=4 的"学生连说不知道、AI 自己说出 x=2"的反例，明确要避免）；
  - 讲解方法用**例题**，"never the actual problem they ask you about"（迁移学习设计）；
  - 陈述性知识卡住时降级为"提供选项列表"让学生选；
  - **用 code interpreter + SymPy 隐式验算学生每一步**（"Do NOT tell the student that you're checking using Python/Sympy"），发现错误不说答案，只问"这步你怎么得到的"；
  - 安全：自杀/自残一律给 988 热线；PII 拒收；脏话劝阻；不安全话题引导找可信成人。[已读原文] https://gist.github.com/25yeht/c940f47e8658912fc185595c8903d1ec （webReader 抓取全文）
- 模式：学生模式 / 教师工具（约 20 个工具：备课、分块、翻译、对齐课程标准）/ 家长模式（约 20 个工具 + **可见孩子聊天记录与被标记内容的告警**）。[仅搜索摘要] https://support.khanacademy.org/hc/en-us/articles/21823169137037 ；khanmigo.ai/parents
- **价格**：学习者/家长 $4/月或 $44/年；**仅限美国**（support 文档）；教师免费（Microsoft 支持）。**中国大陆不可直接用**。[仅搜索摘要] https://www.khanmigo.ai/pricing ；https://support.khanacademy.org/hc/en-us/articles/25921448458893 ；https://blog.khanacademy.org/khanmigo-for-teachers-is-free-for-all-us-teachers-thanks-to-support-from-microsoft
- **效果研究（重要负结果）**：Oreopoulos & Low（2026-08，EdWorkingPaper 26-1551，DOI 10.26300/kner-hv33）"One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment"——**田纳西 18 所中学两年整群随机 RCT**，Khanmigo 配置为"coach 而非给答案"，嵌入每日补救数学课。结果：处理组**每学期数学成绩 +1.3 个全国百分位（一学年约 0.06–0.08 SD）**；全年活跃参与者效应 0.14 SD；**与"无 AI 的 Khan Academy 练习"效果相近**。参与率是瓶颈：96% 学生至少试过一次，但中位数学生只在约 1/3 练习日发消息；**只有 17% 的出错练习伴随导师对话**；消息多为"裸答案"或点提示，少有实质性数学对话。结论："realizing AI tutoring's promise will require getting students to use it, not just giving them access."（先要有使用，才谈得上效果）[已读原文] https://edworkingpapers.com/ai26-1551 ；姊妹篇 Robinson et al.（ai26-1451）：人工支持能提高 AI 辅导参与度 [仅搜索摘要]。

### 1.5 Duolingo / Speak / Praktika / Synthesis Tutor / Squirrel AI

- **Duolingo Max**（2023-03-14 官宣）：GPT-4 驱动的订阅层，首发 **Explain My Answer**（对答案的个性化解释）与 **Roleplay**（与应用内角色对话练习，AI 课后反馈准确度/复杂度+建议）；**人类课程专家写场景、写开场白、告诉模型对话走向，并持续人审 AI 生成解释**；188 国可用（首发语言受限）。[已读原文] https://blog.duolingo.com/duolingo-max （webReader）
- **Video Call（与 Lily 的视频通话）**：官方工程博客解释语音识别+对话生成+动画头像协同 [仅搜索摘要] https://blog.duolingo.com/ai-and-video-call （页面超时未打开；"基于 Realtime API"的说法**未核实**）；第三方分析提到"通话总是由 Lily 结束"的设计（让学习者意犹未尽）[仅搜索摘要]。
- **Birdbrain**（2020-10-07 官宣的机器学习模型）：持续估计"学习者知道多少 + 题目难度"，做个性化难度适配；后升级（LSTM/RL 自历史决策学习；处理超 10 亿日练习）。注意区分：**Half-Life Regression（Settles & Meeder 2016, arXiv:1602.07032）是"什么时候忘"的记忆模型**，Birdbrain 是"该练什么/难度"[仅搜索摘要]（birdbrain 官宣页与 IEEE Spectrum、arXiv 1602.07032 均只到检索摘要层）。
- **"AI-first"争议**（2025-05）：CEO 备忘录"AI-first"、以 AI 替代承包商引发社交媒体反弹与删帖风波（含"Duo 被车撞死"营销事件的时间线混淆）；评论认为争议核心是信任与人际口语练习的缺失。[仅搜索摘要] https://innovatingwithai.com/exploring-duolingos-ai-first-controversy ；"AI 生成课程"的具体官方流程文档**未找到**——目前只有"人类写场景+AI 生成+人审"的 Max 博客与报道（AI 生成 148 门新课程的官方声明未检索到，**未核实**）。
- **Speak**：OpenAI 高收入 API 客户、"Speak Tutor"口语对话练习、约 $100M 年收入 run-rate（2025-11）[仅搜索摘要 newmarketpitch.com]；"最早接入 Realtime API"与定价（$13–25/月）**[凭记忆未核实]**。
- **Praktika**：AI 头像语言家教，OpenAI 官方客户故事（GPT-4.1/GPT-5.2 上的辅导 agent，按学习者行为与情境适配）[仅搜索摘要] https://openai.com/index/praktika ；~$55M ARR（2026-11）[仅搜索摘要 newmarketpitch.com]。
- **Synthesis Tutor**：面向 ~5–11 岁（K-5）的语音 AI 数学辅导（源自 SpaceX Astra Nova 学校文化），游戏化+对话式自适应；约 $119/年 [仅搜索摘要] https://www.synthesis.com/tutor + aitoolsforkids 评测；对神经多样性学习者口碑较好（unite.ai 评测）[仅搜索摘要]；**架构/效果研究未找到**。
- **Squirrel AI（松鼠 Ai）**：**LAM（Large Adaptive Model）三层架构**——数据层（内容/作答/历史）→ 模型层（多模态教育基座模型：知识图谱、知识追踪 KT、错因诊断定位、学习者模型、预测推荐、专用 agent）→ 应用层（测/讲/练/考/评/督学）；**纳米级知识点（NKC）**拆分与前置依赖回溯；MCM（思维/能力/方法）与 L5 自主学习框架；"error-aware multimodal AI tutors"分析文本/图形/手写/步骤/对话上下文定位推理断点给步骤级指导；研究方向含 "agentic mathematical reasoning、safe Socratic dialogue"；宣称 150+ 篇顶会论文、2025 年吉尼斯 1,662 人实验"胜过传统教学最多 13.84 分"、TIME Best Inventions 2025 / TIME100 2026。[已读原文] https://squirrelai.com/technology （注意：以上为官网自述，独立 RCT 证据薄；学习机硬件在该页未提，硬件+督导服务见官网 how-it-works 页 [仅搜索摘要]）。

### 1.6 国产：豆包爱学 / 夸克 / 学而思 / 科大讯飞

- **豆包爱学（字节）**：原名河马爱学，2024 年更名；2025-09 上线**"豆包老师"**（免费、全学科）：动态板书演示 + 老师语音输出 + 过程语音互动 + 可点开"字幕"；**无数字人形象**，模拟线下教室（声音+板书+知识点提炼）；背后是豆包多模态大模型 + 多模态理解/教育语义建模/实时渲染；实测：问题先拆解（"为什么不用实心轮/辐条有什么作用"）、边画图边讲、关键步骤主动问"是否听懂了"、按住语音键回答才继续；同一道鸡兔同笼可按"小学三年级认知"或"初一方程"切换解法；覆盖学习+生活场景（如"自行车辐条为什么"）；海外对应产品 Gauth（3 亿用户、近 5000 万月活）。多知网体验报道（2025-09-15）。[已读原文] http://www.duozhi.com/industry/insight/2025091517689.shtml （webReader；媒体一手体验，非官方技术文档）
- 同类对比（多知网同文）：学龄前是 AI 陪伴玩具；小学/中学"AI 老师/AI 家教"有小思 AI、小猿 AI、新东方 AI 1对1、高途毛豆爱学、洋葱学园、伴鱼 AI 私教；夸克 2025-06 推出"夸克老师"功能、2025-09 推出夸克学习 APP；硬件侧学而思学习机/小猿学习机/有道词典笔。[已读原文] 同上
- **夸克"超能老师"：未找到该名称**（检索未见官方使用；最接近的是作业帮"AI超级老师1对1"学习机硬件，及夸克"AI解题大师/夸克老师"）→ 委托方线索按未核实处理。[仅搜索摘要]（多轮中文检索页）
- **学而思（好未来）学习机**："小思 AI 1对1"苏格拉底式启发讲题、手写实时上屏、学情分析、个性化推题，获中国信通院 4+ 级认证 [仅搜索摘要] https://news.zol.com.cn/1196/11967582.html ；2026-05 联合信通院制定行业首个 AI 家教标准《智能家教系统及应用技术要求与评估方法》[仅搜索摘要] https://news.qq.com/rain/a/20260714A0CAIS00 ；2026 年新一代 T6 系列（"培优 AI 家教"）发布会（2026-07-03 直播）[仅搜索摘要] 新浪财经。官方发布会一手原文未打开。
- **科大讯飞 AI 学习机**：官方页面为 **2026-02-28 春季发布会"AI新进化，个性化学习新高度"**，发布 **T90 Pro/Lite**（"T90"纪念 2018 项目启动 90 个月）：三大主打 = **AI 1对1精准学**（"测-学-练"闭环，按维果茨基 ZPD 规划路径；宣称同章节补救省 64% 时间、掌握率 3.1 倍、5 万+ 校/83 示范区数据）+ **AI 1对1答疑辅导"晓悦"**（超拟人 AI 老师：先定位错因再启发式点拨；官方口径"辅导的核心不是给答案，而是启发孩子主动思考"；黑板式沉浸讲解可随时打断；覆盖约 80% 初小数学解答题；演进：2023 启发式互动→2024 黑板式讲解→2025 IP 趣味辅导）+ AI 1对1互动学（作文对话式辅导、Talk Talk 英语口语 165+ 话题/中高考同源评分技术 20 省）。理念：不教套路重育思维（与华东师大/北师大共建）；小飞 AI 学伴含心理健康模块。[已读原文] https://edu.iflytek.com/about-us/news/company-news/2665.html （**注意：早前检索摘要称"T90 于 2025-06-24 暑期发布会发布"，与官方页面内容矛盾，按官方页面以 2026-02 春季发布为准**）
- 政策侧：北京市《教育领域人工智能应用实施导引》把"实时智能一对一启发式辅导"列为推荐范式（2025-10 版及 2026-11 新版说法见于检索摘要）[仅搜索摘要]。

---

## 2. 多代理课堂 / 角色模拟

### 2.1 OpenMAIC / MAIC（清华 THU-MAIC）

- **OpenMAIC**（开源平台，AGPL-3.0）：把任何主题/文档变成多 agent 互动课堂。
  - **角色**：AI Teachers（不同教学风格，讲课、发起讨论、点名、配 slide/板书）、AI Teaching Assistants（辅助）、AI Classmates（参与讨论与辩论，重建课堂社交动力）；
  - **编排**：LangGraph 状态机管理 agent 回合/讨论/协作；动作执行引擎支持 28+ 动作类型（说话、板书绘制、spotlight、激光笔）；
  - **交互模式**：Classroom Discussion（agent 主动发起话题）、Roundtable Debate（多观点 persona 边辩边画）、Q&A Mode（自由提问，配 slide/图/实时白板）。**官方页面没有列出"Socratic teaching mode"这一名称**（委托方线索未在官方文档命中）；
  - **课件生成两段式**：主题/文档（MinerU 解析）→ 结构化课程大纲 → 每条目生成丰富场景（旁白 slides、带评分细则的测验、**interactive HTML simulations**、PBL 活动）；可导出可编辑 PPTX/自包含交互 HTML；
  - 语音：多 TTS 供应商 + ASR 让学生语音参与讨论/问答；
  - 技术栈：Next.js/React/TS；支持 OpenAI/Anthropic/Gemini/DeepSeek/OpenAI 兼容 API（默认推荐 Gemini 3 Flash）；Docker/Vercel/自部署；OpenClaw 集成。[已读原文] https://openmaic.io
- **MAIC 论文**："From MOOC to MAIC: Reimagine Online Teaching and Learning through LLM-driven Agents"，JCST 2026, 41(1):394–414（DOI 10.1007/s11390-025-6000-0），Jifan Yu 等 24 位作者；MAIC = "Massive AI-empowered Course"；清华实验，**500+ 学生、10 万+ 学习记录**；另有 arXiv:2409.03512（2024）。摘要只给出定位与数据规模，agent 编排细节与学习增益需读全文。[已读原文]（JCST 摘要页）https://jcst.ict.ac.cn/en/article/doi/10.1007/s11390-025-6000-0 ；https://arxiv.org/abs/2409.03512 [仅搜索摘要]
- **SimClass**（Zhang et al., NAACL 2025，arXiv:2406.19226）：多 agent 课堂模拟教学框架（含"控制器"等课堂角色分工），是 MAIC 平台的研究组件，代码 THU-MAIC/SimClass。[仅搜索摘要] https://aclanthology.org/2025.naacl-long.520.pdf
- GitHub：https://github.com/THU-MAIC/OpenMAIC [仅搜索摘要]（代码统计由主笔完成）

### 2.2 DeepTutor（HKUDS，香港大学数据智能实验室）

- **论文**："DeepTutor: Towards Agentic Personalized Tutoring"，arXiv:2604.26962（2026-04；B. Zhao 等；检索确认存在，被引 5+）[仅搜索摘要] https://arxiv.org/abs/2604.26962 ；团队宣传口径：统一"citation-grounded problem tutoring + difficulty-calibrated question generation"，共享"personalization substrate"；技术报告标题 "Towards an Agent-Native Tutoring Harness"（Chao Huang LinkedIn/X）[仅搜索摘要]。
- **官方产品/文档（已读）**：开源 Apache-2.0、本地优先；八模块工作区（Workspaces/Chat/Calendar/Notebook/Learning/Resources/Partners/Personalization）；**六种学习模式**（用材料答疑、拍照解题、练习主题、带引用的研究、生成图形、Follow a path 目标达成）；**架构页**：CLI/WebSocket/Python SDK → turn application service → **turn engine 把归一化上下文路由到 capability**（工具 = 回合中被模型调用的单函数；capability = 拥有回合的多阶段 pipeline，如 deep_solve、deep_research、visualize；chat 为默认 capability）；有 Memory 页、Mastery Path 页、MCP services、EduHub 社区 Skills。[已读原文] https://deeptutor.info ；https://deeptutor.info/docs/ ；https://deeptutor.info/docs/developers/architecture/
- **GraphRAG/LightRAG 集成**：GitHub 仓库与团队帖宣称，官方文档首页未展开 → 机制细节**未核实**（论文级确认待读 arXiv 全文）。[仅搜索摘要] https://github.com/HKUDS/DeepTutor

### 2.3 课堂模拟与"模拟学生"研究

- **Generative Agents**（Park et al. 2023, arXiv:2304.03442，斯坦福小镇）：LLM agent 的记忆流+反思+规划架构，是所有课堂模拟工作的共同基座。[凭记忆未核实→已由常识确认存在，但本次未打开]（**建议主笔按惯例引用原论文；本次调研未打开，按未打开处理**）
- **GPTeach**（Markel et al., LAK 2023）：GPT-3 模拟学生训练新手 TA；A/B 测试+访谈：练习提升教师表现与信心；模拟生缺少真实学生的不可预测性。[仅搜索摘要] https://stanford.edu/~cpiech/bio/papers/GPTeach.pdf ；https://dl.acm.org/doi/10.1145/3573051.3593393
- **SimClass**（见 2.1）。**Classroom Simulacra**（Xu & Wen, CHI 2025, arXiv:2502.02780）：用真实学习数据构建情境化学生生成 agent，模拟真实学生学习行为。[仅搜索摘要] https://dl.acm.org/doi/10.1145/3706598.3713773
- **可教学代理（teachable agent，"教学相长"方向）**：LLM 版 teachable agent 实验显示跨领域学习增益（arXiv:2504.00636）[仅搜索摘要]；CHI 2025 论文：LLM 大幅降低 teachable agent 的对话生成复杂度 [仅搜索摘要] https://dl.acm.org/doi/10.1145/3706598.3713644 ；BJET 实证：学生教"装傻的同伴 agent"的互动模式研究 [仅搜索摘要]；Betty's Brain 是经典前 LLM 基线（概念地图教学）[仅搜索摘要 TechRxiv 综述]。
- 综述：**"LLM Agents for Education: Advances and Applications"**（Chu et al., EMNLP 2025 Findings, arXiv:2503.11733）——教学代理/学生模拟/记忆（含把 KT 放进记忆模块）全景。[仅搜索摘要] https://aclanthology.org/2025.findings-emnlp.743.pdf
- **多代理辩论/同伴互教对学习效果的直接实验证据：薄弱**。检索只间接命中 MathVC、BIPED、EduThink4AI（Stanford SCALE，多 agent 批判性思维系统）等，没有找到以"debate→学习增益"为主张的 RCT。**这是开放缺口，不是结论**。[仅搜索摘要]

---

## 3. 开放式探索的 Agent 架构研究

### 3.1 Voyager（2023，Minecraft）

- Wang, Xie, Jiang, Mandlekar, Xiao, Zhu, Fan, Anandkumar（NVIDIA/Caltech 等），arXiv:2305.16291（2023-05-25 v1；2023-10-19 v2）。首个 LLM 驱动的 Minecraft 具身终身学习 agent，黑盒调 GPT-4，无微调。三组件：
  1. **Automatic curriculum**：按 agent 当前状态动态提出"最大化探索"的新任务；
  2. **Skill library**：可执行代码技能库（存/取/组合，技能随复杂度复合增长，缓解灾难性遗忘）；
  3. **Iterative prompting mechanism**：环境反馈、执行错误、自验证驱动的程序改进循环。
  - 定量：比 ReAct/Reflexion/AutoGPT 类基线多获得 3.3 倍独特物品、移动 2.3 倍距离、关键科技树里程碑最快 15.3 倍；技能库可迁移到新世界从头解决新任务。[已读原文] https://arxiv.org/abs/2305.16291 ；项目页 voyager.minedojo.org [仅搜索摘要]
- 对教育的直接引申论文：未找到把 Voyager 架构直接搬进正式学习的实证研究（见第 7 节讨论）。

### 3.2 教学对齐与课程生成研究线

| 论文/系统 | 要点 | 状态 |
|---|---|---|
| **Pedagogical Alignment of Large Language Models**（Sonkar & Ni 等，arXiv:2402.05000；Findings of EMNLP 2024） | 提出 "pedagogical alignment" 术语；用 **LLM 模拟学生**做 human-feedback 迭代来对齐辅导模型 | [仅搜索摘要] https://arxiv.org/abs/2402.05000 ；https://aclanthology.org/2024.findings-emnlp.797 |
| **STEP / UniTutor**（委托方线索：Sonkar 等） | **未找到**同名论文；最接近的是 2402.05000 里的迭代步进式设计；Sonkar 现 UCF 助理教授，主页列 pedagogical alignment 方向 | 未核实 [仅搜索摘要]（UCF 主页 cecs.ucf.edu/faculty/shashank-sonkar） |
| **SocraticLM** | 委托方记忆"Krishna 2023"**未命中**；检索到 Liu et al. **NeurIPS 2024** "SocraticLM: Exploring Socratic Personalized Teaching with Large Language Models"（Thought-Provoking 范式、课堂模拟） | [仅搜索摘要] https://openreview.net/forum?id=qkoZgJhxsA ；NeurIPS proceedings PDF |
| **MathDial**（Macina et al.） | ~2.9k 教师×模拟学生数学辅导对话（grounded in GSM8K），丰富教学法标注；**Findings of EMNLP 2023**（非 ACL）；arXiv:2305.14536 | [仅搜索摘要] https://aclanthology.org/2023.findings-emnlp.372.pdf |
| **TutorEval**（Chevalier et al. 2024） | "Language Models as Science Tutors"（arXiv:2402.11111）：教科书 grounded QA 开卷/闭卷评测，GPT-4 判分 | [仅搜索摘要] |
| **MathTutorBench**（Macina et al., EMNLP 2025，arXiv:2502.18940） | 测"开放式教学法能力"（scaffolding 等）；结论：学科能力强不代表会教；附 scaffolding reward model | [仅搜索摘要] https://github.com/eth-lre/mathtutorbench |
| **CLASS 框架 / talk moves**（Wang, Demszky 等，Stanford） | CLASS(5) 评 LLM 导师话语动作；"Training LLM-based Tutors to Improve Student Learning"（arXiv:2503.06424）用 CLASS rubric 训练/评辅导 utterance；"Step-by-Step Remediation"（arXiv:2310.10648，Wang/Robinson/Loeb/Demszky）：学生逐步说出中间步→定位错误→补救，有学习增益证据 | [仅搜索摘要] |
| **EduAgent**（Xu, Zhang & Qin 2024） | 生成式学生 agent（结构化 persona 档案+知识进度追踪），被综述与 TutorLoop 引用；另存在 IJCAT 的 EduAgent-RL（六角色 agent+教师/监督决策层） | [仅搜索摘要] |
| **"Tutor-R1"** | **未找到同名论文**；最接近：TutorRL-7B（Dinucu-Jianu et al. 2025，RL 优化辅导行为）、"Aligning LLMs with Pedagogy using Reinforcement Learning"（arXiv:2505.15607，在线 RL+模拟学生） | 未核实 [仅搜索摘要] |
| **AutoTutor**（Graesser 等） | 经典对话式 ITS（expectation–misconception tailored dialogue；tutor moves: pumping/hinting/splicing），常用作 LLM 导师评分基线 | [凭记忆未核实]（本次仅见于检索页转述，未打开原文） |
| **ZPD 自适应脚手架理论** | Cohn et al.（arXiv:2508.01503，AAAI 2026）：Evidence-Centered Design + 社会认知理论 + ZPD 的 LLM 教学代理脚手架框架（Inquizzitor） | [仅搜索摘要] |

### 3.3 开放式学习 / 自动课程（RL 线）——只取对教育产品的启发

- **POET**（Wang, Lehman, Clune, Stanley；Uber AI；arXiv:1901.01753，2019-01）：**同时生成环境挑战并优化解决它们的 agent**，"build its own diverse and expanding curricula"；早期问题上的解是后来难题的 stepping stones；解可在环境间迁移（关键机制）；解决了很多直接优化无法解的问题。教育启发：课程难度应与学习者能力共同进化，且"绕路"能力比直线爬梯更强。[已读原文] https://arxiv.org/abs/1901.01753
- **Open-Endedness is Essential for Artificial Superhuman Intelligence**（Hughes, Dennis, Parker-Holder, Behbahani, Mavalankar, Shi, Schaul, Rocktäschel；Google DeepMind；arXiv:2406.04268，2024-06-06）：立场论文——仅靠静态数据扩模型不会到 ASI；给出以 **novelty + learnability** 为核心的开放式过程形式定义；开放式基础模型是"安全攸关"研究方向。教育启发：好课程生成器应持续产出"新颖且对学习者可学"的任务（novelty+learnability 恰是 ZPD 的可计算对应物）。[已读原文] https://arxiv.org/abs/2406.04268 （**委托方线索标题准确**）
- 教育启发小结（笔者综合，非来源主张）：automatic curriculum ↔ 自适应出题系统（DeepTutor 的 difficulty-calibrated question generation、Squirrel AI 的推荐引擎是工程化雏形）；skill library ↔ 学习者的"技能卡/方法库"（可解释、可组合）；iterative prompting ↔ 基于错因反馈的提示分级。

### 3.4 "AI 科学家 / AI 研究助手"用于探究式项目学习

- **The AI Scientist**（Sakana AI；arXiv:2408.06292，被引 1900+；Lu et al., Nature 2026 "Towards end-to-end automation of AI research" 正式发表）：全自动开放式科学发现（想法→实验→论文）。[仅搜索摘要] https://sakana.ai/ai-scientist ；https://www.nature.com/articles/s41586-026-10265-5
- **Agent Laboratory**（Schmidgall；AMD+JHU；arXiv:2501.04227，2025-01，被引 700+）：文献综述→实验→报告三阶段自主研究框架，定位为"人类科学家的助手"。[仅搜索摘要] https://arxiv.org/abs/2501.04227 ；https://agentlaboratory.github.io
- **用于高中/成人探究式项目学习的案例：未找到**严肃实证（检索明确显示这是"几乎未被索引的新兴空白"）。教育侧可参考 CASRAI 对 AI Scientist 能力边界的批判性评估（其中"自动文献评审质量、幻觉、可复现性"限制对教育迁移同样适用）[仅搜索摘要] https://casrai.org/guides/sakana-ai-scientist 。
- 产品侧关联：OpenAI Deep Research 类产品被 DeepTutor 用作 capability（deep_research，"带可打开来源的研究"），是"研究助手进学习工作区"的工程化例子 [已读原文] deeptutor.info/docs/。

---

## 4. 工具增强型学习 Agent

### 4.1 代码解释器 / 符号计算 / 沙箱的辅导作用

- **直接辅导证据**：Upadhyay et al.（BEA 2023）"Improving Mathematics Tutoring With A Code Scratchpad"——给数学辅导模型配代码草稿纸**显著提升辅导质量/准确性**。[仅搜索摘要] https://aclanthology.org/2023.bea-1.2.pdf
- **模型准确率证据**：MathCoder（代码集成微调，5 个数学数据集平均 +4.0%）[仅搜索摘要 OpenReview]；SymCode（神经符号框架，arXiv:2510.25975）[仅搜索摘要]；SageMath 增强的 LLM agent（可验证符号反馈提升计算/证明任务表现，arXiv:2607.06820）[仅搜索摘要]；沙箱执行对非编程任务也提升能力（LLM-in-Sandbox，arXiv:2601.16206）[仅搜索摘要]。
- **工程实践**：Khanmigo Lite 泄露提示词明确要求所有数学步骤用 SymPy 隐式验算（见 1.4）[已读原文]；ScaleBox（arXiv:2604.27467）研究可扩展高保真沙箱基础设施 [仅搜索摘要]。
- **掌握式辅导 RCT**：NUMI 研究（EdWorkingPaper 26-1552，6,997 名学生）：护栏式 AI 辅导员**放慢练习速度但改善错后恢复**。[仅搜索摘要] https://edworkingpapers.com/sites/default/files/ai26-1552.pdf

### 4.2 MCP 在教育场景

- **Google Classroom 官方 MCP server**：developers.google.com 有官方配置文档（Workspace 全家桶含 Classroom/Drive/Gmail/Calendar；OAuth 2.0 AI-agent client 配置；个人与 admin 用例）。LinkedIn 帖称"Google 宣布 Classroom MCP server，未来数月 SIS 可接入"。[仅搜索摘要] https://developers.google.com/workspace/classroom/guides/mcp/configure-mcp-server （页面超时未打开；官方文档 URL 真实存在于检索结果）
- **Canvas LMS：无官方 MCP server**。社区版 DMontgomery40/mcp-canvas-lms（54+ 工具，声明"非 Instructure 官方"）等；Instructure 官方 AI 战略是 **IgniteAI**（2025-07-23 press release，Canvas/Studio/Catalog/Impact 的 AI 集成平台）。[仅搜索摘要] https://www.instructure.com/press-release/instructure-launches-igniteai-simplify-and-seamlessly-transform-ai-integration
- **Obsidian / Anki / Moodle 等社区 MCP server**：存在多个社区项目（本次未逐一验证），**没有第一方官方**。[凭记忆未核实]
- **1EdTech（IMS Global）**：现行标准是 LTI Advantage（LTI 1.3 + Deep Linking/NAMES/AGS）；2025 年动向是 **"AI Learning Context"倡议**（可移植、可信学习上下文供 AI 工具使用）+《AI-Generated Content Best Practices v1.0》。**尚无"agent 版 LTI"定稿标准**。[仅搜索摘要] https://www.1edtech.org/standards/lti ；https://www.imsglobal.org/resource/AI-Generated_Content_Best_Practices/v1p0

### 4.3 Computer-use、生成式 UI / 可交互课件

- **MCP Apps Extension（SEP-1865，2025-11-21 提案）**：OpenAI 与 Anthropic 维护者 + MCP-UI 作者联合制定；UI 模板为 `ui://` 资源（`text/html+mcp`），工具元数据引用；UI 在**沙箱 iframe** 内经 postMessage 跑标准 MCP JSON-RPC（可审计、需用户同意 UI 发起的 tool call、预声明模板可预审、向后兼容带文本回退）；定位是"agentic app runtime"。意义：一次开发，同时进 ChatGPT（Apps SDK 线）与 Claude（Artifacts/MCP 线）等 host。[已读原文] https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps （webReader）
- **OpenAI Apps SDK**（2025-10-06，apps in ChatGPT）：基于 MCP；首批教育伙伴 **Coursera**（把课程"into the flow"）与 **Khan Academy**（launch partner 名单）。[仅搜索摘要] https://openai.com/index/introducing-apps-in-chatgpt ；Coursera investor 新闻与 blog.coursera.org；Forbes 点评其 MCP 可移植架构。
- **Google 生成式 UI 教育研究："learning interactives"**（2026-09-17，Google Research 博客，Elidan & Haramaty）：AI 生成带脚手架的**可交互仿真**（面向初高中物理/化学/生物/数学，30+ 示例库）；护栏 = 对齐课程标准与教师批准的学习目标 + 基于探究的学习（ICAP 框架，引 Dewey/Piaget）+ 事实准确性 + 递进关卡 + 分级提示/前测激活/工具箱/作业解；**生成管线含 agentic 自评（开 Chrome 实例以对抗方式检查可解性）**；英国 40 个交互教师评"好/优秀"，美国 12 名教师每人 3 个定制交互平均 8/10 分；技术报告 = arXiv:2609.20738（"Harnessing Generative UI for Education"）。**委托方线索里的 "Theorist"/"TrACE" 两个名字未能在官方或论文中命中**（Theorist 未找到；TrACE 命中的是无关系统），按未核实处理。[已读原文] https://research.google/blog/the-future-of-practice-enabling-teachers-to-create-learning-interactives-with-generative-ui ；arXiv 2609.20738 [仅搜索摘要]
- **计算机使用 agent（computer-use）在教育场景的公开案例**：主要见上述"仿真自检"与自动出题验证，专门的教育实证**未找到**。[凭记忆未核实]

### 4.4 数学/物理交互仿真（PhET）的探究证据

- Banda & Nzabahimana（2021，Physical Review Physics Education Research）系统综述：**PhET 仿真显著提升物理概念理解**（被引 455+）；2022 年波与振荡研究 [仅搜索摘要]；2026 年 MDPI meta 分析再确认（学业成绩与概念理解）[仅搜索摘要]；Adams et al.（PhET 官方研究页）："interactive simulations can be powerful tools"（探究式/互动参与教学情境下最有效）[仅搜索摘要] https://phet.colorado.edu/en/research 。
- 对家庭场景的启发：AI 生成式 UI + 仿真 = "LearnLM 原则的可交互载体"，Google 已跑通教师审批工作流，家庭版（家长当审批人）是自然迁移。

---

## 5. 记忆与个性化

### 5.1 学习者画像 / 知识追踪 × LLM

- KT 进对话辅导：Scarlatos et al.（LAK 2025）用 LLM 从师生对话做 stepwise KC 追踪 [仅搜索摘要] https://dl.acm.org/doi/10.1145/3706468.3706501 ；arXiv:2605.01097 可解释难度感知对话 KT [仅搜索摘要]。
- LLM-Empowered KT（AAAI 2026，arXiv:2602.22879）：学生 agent 仿真生成认知数据辅助 KT（冷启动缓解）[仅搜索摘要]；JEDM 2025 冷启动 KT 与生成式 LLM 对齐 [仅搜索摘要]。
- ZPD 估计：**没有找到把"估计学习者 ZPD"做成显式定量任务并验证的论文**；现状是 ZPD 作为理论框架出现在脚手架论文中（见 3.2 Cohn et al. AAAI 2026）[仅搜索摘要]。
- 工程侧：DeepTutor 的 Mastery Path / Memory 页（官方文档，机制未展开）[已读原文]；Squirrel AI 学习者模型（贝叶斯+深度诊断，官网自述）[已读原文]；Birdbrain（Duolingo，难度+能力双估计）[仅搜索摘要]。

### 5.2 长期记忆与复习调度（FSRS × LLM）

- **FSRS**：开源间隔重复算法（ML+通用记忆公式），**已内置于 Anki 23.10+**（FSRS-5/6），准确率显著优于 SM-2；生态 = open-spaced-repetition 组织（fsrs-rs / fsrs-browser / awesome-fsrs）。[仅搜索摘要] https://github.com/open-spaced-repetition/awesome-fsrs ；https://www.lesswrong.com/posts/G7fpGCi8r7nCKXsQk/the-history-of-fsrs-for-anki
- **LLM × FSRS 结合**：awesome-fsrs 收录"AI 自动生成卡片 + FSRS-5 调度"的项目；**LECTOR（arXiv:2508.03275，2025）**：LLM 语义分析 + 个性化调度，超越 FSRS 的纯时间模型（概念导向的测试式重复）。[仅搜索摘要]
- **Agent 记忆方案横向**（厂商/社区基准，注意自吹风险）：Mem0（速度/延迟/J 分数领先自报基准；对比 OpenAI Memory、LangMem、MemGPT）[仅搜索摘要] https://mem0.ai/blog/benchmarked-openai-memory-vs-langmem-vs-memgpt-vs-mem0-for-long-term-memory-here-s-how-they-stacked-up ；Letta/MemGPT（OS 式记忆层级；官方博客也论证"文件系统记忆就够"的场景）[仅搜索摘要] https://www.letta.com/blog/benchmarking-ai-agent-memory ；Zep（时序知识图谱，LongMemEval +18.5% 等第三方口径）[仅搜索摘要 developersdigest.tech]；LangMem（LangChain 生态）。**教育场景适用性没有独立严谨评测**；综述（EMNLP 2025 Findings）把"记忆模块保存长期学习习惯 + 短期交互上下文 + KT"列为教育 agent 标配组件 [仅搜索摘要]。
- **教育结合建议（笔记观点）**：记忆分层 = 情景记忆（对话史，Mem0/Zep 类）+ 语义记忆（知识图谱/KT，学科结构化）+ 程序记忆（技能库，Voyager 式）+ 调度记忆（FSRS）。家庭场景还要加"家长可见层"。

---

## 6. 评测与安全

### 6.1 辅导质量评测基准

| 基准 | 内容 | 状态 |
|---|---|---|
| **TutorEval**（arXiv:2402.11111） | 科学辅导 open/closed-book，教科书 grounded，GPT-4 判分 | [仅搜索摘要] |
| **MathTutorBench**（arXiv:2502.18940, EMNLP 2025） | 开放式教学法能力；学科能力 ≠ 教学能力 | [仅搜索摘要] |
| **TutorBench**（arXiv:2510.02663） | 高中/AP STEM：个性化解释、自适应反馈、提示；样本特定 rubric + LLM-judge（Claude-4-Sonnet 与人类高度一致）；**16 个前沿模型没有一个高分** | [仅搜索摘要] https://labs.scale.com/leaderboard/tutorbench |
| **EduBench**（arXiv:2505.16160，ACL 2026） | 9 大场景 × 4000+ 教育情境、12 个维度（师生双向）；合成数据+人校验；小模型微调可逼近 DeepSeek V3/Qwen Max 的教育表现 | [已读原文] https://arxiv.org/abs/2505.16160 |
| **OmniEduBench**（arXiv:2510.26422） | 中文教育综合基准 | [仅搜索摘要] |
| **MathDial**（Findings EMNLP 2023） | 数学辅导对话金标数据集；衍生"Intent Matters"（arXiv:2506.07626）细粒度教学意图评测 | [仅搜索摘要] |
| **CLASS(5)**（Wang/Demszky） | 课堂话语动作 rubric 用于 LLM 导师评估/训练 | [仅搜索摘要] |
| "Judging the Judges" 类论文 | **未找到**此确切标题的权威论文；相关替代 = TutorBench 的 LLM-judge 一致性验证、Scale 官方博客 | 未核实 |
| Lector/BrokenMath 等 | BrokenMath（定理证明中的 sycophancy，arXiv:2510.04721） | [仅搜索摘要] |

### 6.2 "诱导直接给答案"与 sycophancy

- **绕过**：Study Mode 是提示级软约束、开关可切（OpenAI 官方承认可中途切换 [已读原文]）；媒体与社区记录了切换/越狱直接拿答案的行为 [仅搜索摘要 implicator.ai]。
- **Sycophancy 测量**：Sharma et al. "Towards Understanding Sycophancy in Language Models"（arXiv:2310.13548，ICLR 2024，被引 3000+）：反馈/建议/事实问答/价值判断五场景系统测量（Claude/GPT-3.5/PaLM）[仅搜索摘要] https://github.com/meg-tong/sycophancy-eval ；**ELEPHANT**（arXiv:2505.13995，2025）：基于 Goffman 的"社交谄媚"框架，11 个模型普遍高社交谄媚 [仅搜索摘要]。
- **教育专属**：Kasneci et al.（OpenReview 立场文）"Sycophancy is an Educational Safety Risk"：主张辅导需要 **corrective friction**（纠错摩擦）而非迎合；提出测"social-epistemic courage" [仅搜索摘要]；ELEPHANT 改造版测辅导 LLM 的谄媚 [仅搜索摘要]。
- **学习效果的对照证据**：Transparency Coalition 引述的研究——用 ChatGPT 完成作业的学生更快完成但**学得更少、后测更差** [仅搜索摘要]（与 Khanmigo RCT 的低使用率瓶颈互证：给答案的产品有市场，教学型产品难坚持）。

### 6.3 教师监督 / 可解释性 / 家长可见性的产品做法

- Khanmigo：不当互动"immediately inform parents and teachers"；家长仪表盘可见聊天与告警 [已读原文（官方博客）/仅搜索摘要（support 页）]。
- OpenAI：家长-青少年账户关联、Study Hours/Quiet Hours、有限高风险通知、年龄预测自动分流（2025-09 起分步、2026-08 成体系）[已读原文 chatgpt-for-teens]。
- Anthropic：学区级 DPA 与 K-12 条款、Clio 隐私分析（教育报告的方法透明）[已读原文]。
- 讯飞：家长可见学习数据 + 心理健康模块（官网自述）[已读原文]。
- Google：教师审批生成内容后才进入课堂流程（generative UI 工作流）[已读原文]。
- 学而思：信通院 AI 家教标准（行业标准化动作）[仅搜索摘要]。

---

## 表 (a) 头部产品对比

| 产品 | 教学理念 | 是否坚持不直接给答案 | 多代理/角色 | 可见的学习科学依据 | 价格/中国大陆可得性 | 证据（效果研究） |
|---|---|---|---|---|---|---|
| **ChatGPT Study Mode**（OpenAI） | Socratic 提问+提示+知识检查；"learn not just finish" | 名义上是（提示级软约束，可切换/绕过） | 否（单代理） | 官方声明五原则（主动学习/认知负荷/元认知/好奇心/反馈）；实现=system instructions | ChatGPT 中国大陆不可官方订阅；Free 起可用 | OpenAI 自家 RCT：微观经济学考试调整均分 +15%（神经科学不显著）；Estonia 2 万人 RCT 进行中 [已读原文] |
| **Claude Learning Mode**（Anthropic） | guide rather than solve、苏格拉底、核心概念、模板 | 名义上是（风格开关，用户可切） | 否 | 四原则公开；Education Report 显示教师用法 | Claude 中国大陆不可官方订阅；高教机构采购为主 | 无公开效果 RCT；有使用行为研究（74k 对话）[已读原文] |
| **Gemini Guided Learning**（Google） | LearnLM 教学原则；提问式引导+多模态可视化 | 是（产品定位如此；可对话中脱离） | 否（但 Learn Your Way 内部用多 agent pipeline） | LearnLM 论文 + 学习科学团队；ICAP 引用（生成式 UI） | Gemini 免费层可用；中国大陆不可官方订阅 | Sierra Leone 预注册 RCT 宣称数学增益（PDF 未核实）；Learn Your Way RCT：+9% 即时/+11pt 保持 [已读原文（Learn Your Way）/仅搜索摘要（RCT）] |
| **Khanmigo**（Khan Academy） | Bloom 2 Sigma；不直接给答案、hint 分级、防"help abuse"、SymPy 隐式验算 | 是（系统提示词硬性要求，有泄露文本佐证；配置为 coach 模式） | 弱（教师/家长工具是独立 persona） | 7 步提示工程公开；学习科学引用明确 | $4/月（学习者/家长，仅美国）；教师免费；**大陆不可用** | 田纳西 18 校 2 年 RCT：+0.06–0.08 SD/学年，与无 AI 练习相近；瓶颈=使用率（17% 出错练习有对话）[已读原文] |
| **Duolingo Max**（含 Video Call/Birdbrain） | 语言习得：角色扮演+即时解释；Birdbrain 难度适配；课程=人写场景+AI+人审 | 不适用（语言练习不"给答案"但也不苏格拉底） | 弱（Lily/Falstaff 角色，非多 agent 编排） | HLR 论文（2016）+ Birdbrain 官宣；无教学 RCT 公开 | 订阅制（Super/Max 双档；Max 价格未核实）；大陆可下载 App 但支付/内容受限 | 无公开学习效果 RCT；Birdbrain 有工程指标 |
| **Speak / Praktika** | 会话输出优先的口语 AI 家教 | 不适用 | 单 agent+角色扮演 | 未公开 | 订阅制；Speak 大陆受限；Praktika 主打全球移动 | 无公开 RCT；OpenAI 客户故事口径 [仅搜索摘要] |
| **Synthesis Tutor** | 游戏化对话数学（K-5），Astra Nova 血统 | 部分（对话式引导） | 否 | 未公开 | ~$119/年；大陆不可用 | 无独立研究；家长口碑/神经多样性好评 [仅搜索摘要] |
| **Squirrel AI 学习机** | LAM 三层：知识图谱纳米级拆分+KT+错因诊断+推荐；MCM/L5 | 部分：官方研究方向含"safe Socratic dialogue"，产品主打精准补漏 | 专用 agent 矩阵（模型层） | 官网宣称学习科学框架（MCM/L5）+ZPD 类逻辑；学术合作多 | 学习机硬件+服务，大陆全渠道 | 自报：吉尼斯 1,662 人实验、150+ 论文；**独立 RCT 缺**[已读原文（官网自述）] |
| **豆包老师（豆包爱学）** | 多模态板书+语音互动，模拟线下教室；按学段切换解法 | 部分：分步讲解+确认理解，非严格苏格拉底 | 否 | 未公开（多模态理解/教育语义建模/实时渲染） | 免费；**大陆全量可用** | 无公开 RCT；媒体实测报道 [已读原文（多知网）] |
| **夸克学习/夸克老师** | 拍照解题+深度思考讲解 | 部分（"启发解题思路"宣传口径） | 否 | 未公开 | 免费；大陆可用 | 无 [仅搜索摘要] |
| **学而思学习机（小思 AI 1对1）** | 苏格拉底式讲题+学情推题+情绪支持（微表情） | 是（宣传与认证口径） | 否 | 信通院 4+ 级认证；参与制定 AI 家教标准 | 学习机硬件（数千元档）；大陆可用 | 无公开 RCT [仅搜索摘要] |
| **科大讯飞 AI 学习机（晓悦/T90）** | 测-学-练闭环；ZPD 路径；先错因后启发；超拟人语音打断 | 是（官方口号"辅导的核心不是给答案"） | 弱（学伴/分学科 agent） | 引 Vygotsky ZPD/Bloom；与华东师大/北师大共建 | 学习机硬件；大陆可用 | 自报运营数据（64% 时间节省/3.1x 掌握率），无独立 RCT [已读原文（官网）] |
| **OpenMAIC**（开源，非商业产品） | 多 agent 课堂：教师/助教/同学+板书+讨论/圆桌辩论 | 否（讲授型为主） | **是（最强多代理代表）** | 引 ICAP/课堂研究（论文线） | 开源自部署；可接国产模型（DeepSeek 等） | JCST 论文：500+ 学生 10 万记录（增益细节待读全文）[已读原文（官网/摘要）] |
| **DeepTutor**（开源） | agent-native 学习工作区：六模式路由+证据引用+难度校准出题+记忆 | 部分（研究模式带引用；教学策略未强制） | 单 agent loop+capability 路由 | 未公开教学理论 | 开源免费自部署 | 论文 arXiv:2604.26962（细节待读）[已读原文（官网文档）] |

---

## 表 (b) 架构模式对比

| 模式 | 代表项目/论文 | 好处 | 坏处 | 适用学段 |
|---|---|---|---|---|
| **① 单代理提示脚手架**（system instructions + Socratic 规则） | ChatGPT Study Mode；Claude Learning Mode；Guided Learning；Khanmigo Lite（泄露提示词） | 迭代最快、成本最低；Study Mode 承认此法便于快速学习学生反馈 | 行为不一致（OpenAI 自认）；可切换/越绕过；sycophancy 风险；无状态 | 全学段兜底；高中学以上自控力更好 |
| **② 多代理角色扮演**（教师/助教/同学/辩论） | OpenMAIC/SimClass（LangGraph 编排）；Classroom Simulacra；GPTeach；MAIC | 课堂社交动力、辩论多视角、可模拟学生做教师培训 | 成本高、编排复杂、噪音风险（角色抢话）；效果证据以模拟质量为主、学习增益 RCT 缺 | 大学/职教课堂复刻；教师培训；家庭场景可做"同学+家长"轻量版 |
| **③ 状态机 + 知识图谱门控**（KT/错因诊断驱动下一步） | Squirrel AI LAM；讯飞精准学（ZPD 路径）；LearnLM"pedagogical instruction following"（模型级）；MathTutorBench scaffolding reward model | 可解释、可审计、家长可见性强；与课标对齐容易；硬件产品验证了商业闭环 | 冷启动与图谱维护贵；灵活性差于纯 LLM；图谱质量决定上限 | K12 应试主线（中国）；标准化学科 |
| **④ 工具增强**（代码沙箱/SymPy/仿真/生成式 UI） | Khanmigo Lite 的 SymPy 验算（泄露提示词）；BEA 2023 code scratchpad；Google learning interactives（agentic 自评）；PhET 研究线；MCP Apps 生态 | 数学准确率与辅导质量直接提升（有证据）；可交互课件=探究载体；一次开发多端（SEP-1865） | 沙箱安全与成本；生成 UI 质量参差；需要教师/家长审核流 | 理科全学段；动手学科（3D 打印=仿真+代码+实体的天然接口） |
| **⑤ 记忆 + 调度**（learner model + 长期记忆 + 间隔复习） | DeepTutor Memory/Mastery Path；FSRS×LLM（LECTOR）；Mem0/Zep/Letta；Birdbrain/HLR | 长期陪伴感与个性化；复习调度有成熟算法（FSRS） | 教育场景无独立评测；隐私敏感（儿童数据）；记忆错误会累积误导 | 长周期学科（语言/数学）；家庭场景核心壁垒 |

> 组合建议（笔记观点）：产品级最优解大概率是 **③ 门控 + ④ 工具 + ⑤ 记忆的三层混合**，用 ① 做 UX 外层、② 做家庭角色（家长 agent 可见性/同伴 agent 激励），而不是五选一。

---

## 7. 把 Voyager 式自动课程搬到正式学习的难点（分析节，笔记观点+引用证据）

Voyager 的三组件（automatic curriculum / skill library / iterative prompting）在教育语境的一一对应与难点：

1. **"环境反馈"的缺失：现实学习没有 Minecraft 的即时可执行信号。** Voyager 的迭代 prompting 靠执行错误/自验证闭合回路；学业任务里"做对了"往往要教师/评分器判断，评分器本身有噪声（TutorBench 显示 LLM-judge 可行但 16 个模型教学能力全不达标）。→ 需要可验证任务格式（代码、仿真、可交互课件、符号计算）才能落地"迭代提示"，这解释了为什么 Google learning interactives 要让 agent 开 Chrome 对抗式自检可解性。
2. **课程生成的"新颖+可学"双约束难同时满足。** POET 与 Hughes et al. 给出理论框架（novelty + learnability；stepping stones），但教育里"learnability"是相对特定学习者的 ZPD——而 LLM 的 ZPD 估计本身没有成熟方法（见 5.1 未核实项）。纯 LLM 生成课程易滑向两种失败：太新颖（超出 ZPD，挫败）或太收敛（复读课标，无聊）。DeepTutor 的 difficulty-calibrated question generation 是工程化尝试，但没有公开 RCT。
3. **技能库的可组合性依赖"技能=代码"这个载体。** 学业技能（如"列方程"）不是可执行程序，需要先形式化（思维步骤模板/解题策略库）。Squirrel AI 的纳米级知识点是知识侧的对应物，但"方法库"侧在中国产品里多写成套路（讯飞自言"不教套路重育思维"正是对此的反弹）。
4. **动机与使用率是比架构更硬的约束。** Khanmigo RCT 的核心发现：中位数学生只用 1/3 练习日、17% 出错练习有对话——再好的 curriculum agent 也救不了不用的人。Voyager 不需要动机（agent 自己想探索），人需要。家庭场景反而可能是解决动机的正确切口（家长共学、实体作品如 3D 打印成品作为"探索奖励"），这也是把"自动课程"用于 PBL 而非刷题的理由。
5. **安全与课程边界的仲裁成本。** 自动生成课程意味着内容不可预算；中文语境需要课标对齐与未成年人合规（北京导引把"启发式一对一"列为推荐范式，等于给了产品边界），多 agent 课堂（OpenMAIC）的经验是编排复杂度随角色数超线性增长。
6. **没有可直接引用的教育版 Voyager。** 检索未发现把 automatic curriculum+skill library 完整搬进课堂并有学习增益证据的系统；最接近的是 Learn Your Way（多表征+个性化，但课程来自教材而非生成）与 MAIC（多 agent 讲授，课程来自文档）。这是一个真空地带——对新产品是机会，也是"无先例风险"。

---

## 8. 未核实 / 没找到清单（重要：主笔引用前必须二次确认）

### 8.1 被证伪或需纠正的线索（委托方记忆 vs 实证）

| 线索 | 实际情况 |
|---|---|
| "Claude Learning Mode（2025-08 上线）" | Learning Mode **2025-04-02 随 Claude for Education 首发**；2025-08-14 才扩展到全部用户。8 月是推广日 [已读原文（4月官方公告）+仅搜索摘要（8月日期）] |
| "LearnLM 与人类导师对比的评估" | LearnLM 论文对比的是 **GPT-4o / Claude 3.5 Sonnet / Gemini 1.5 Pro 的专家偏好**，非真人导师 [已读原文（arXiv 摘要）] |
| "Khanmigo 泄露的系统提示词" | 泄露的是 GPT Store 的 **Khanmigo Lite（Tutor Me）**提示词，非主产品 [已读原文（gist）] |
| "SocraticLM（Krishna 2023）" | 未命中 Krishna 2023；检索到 **Liu et al., NeurIPS 2024** 的 SocraticLM [仅搜索摘要] |
| "MathDial（ACL 2023）" | 实为 **Findings of EMNLP 2023** [仅搜索摘要] |
| "夸克'超能老师'" | 官方名未找到；实际是"夸克老师"（2025-06）/夸克学习 APP（2025-09）；"超能老师"近似名出现在**作业帮**"AI超级老师1对1" [仅搜索摘要] |
| "科大讯飞 2025-06 夏季发布会发布 T90" | 官方页面显示 T90 于 **2026-02-28 春季发布会**发布 [已读原文] |
| "OpenAI 学习报告（Study Mode 迭代）" | 未找到名为"学习报告"的功能；ChatGPT for Teens 有 quizzes/learning visualizations，无独立学习报告 [已读原文] |
| "OpenMAIC 有 Socratic 教学模式" | openmaic.io 官方页面列了讨论/圆桌辩论/问答三模式，**无 Socratic 模式名** [已读原文] |
| "Duolingo Video Call 基于 OpenAI Realtime API" | 官方博客超时未打开，未核实 [仅搜索摘要] |
| "'Judging the Judges' 论文" | 未找到该标题；替代=TutorBench 的 judge 一致性验证 [未核实] |
| "STEP 框架 / UniTutor / Tutor-R1 / EduAgent（Sonkar 系）" | STEP/UniTutor/Tutor-R1 未命中同名论文；EduAgent 命中的是 Xu et al. 2024（非 Sonkar）[仅搜索摘要] |

### 8.2 存在但未打开原文（引用需先读）

- Sierra Leone Guided Learning RCT PDF（storage.googleapis.com/deepmind-media/LearnLM/learnLM_sierraleone_may26.pdf）——只有检索摘要；且有一次检索怀疑与尼日利亚 World Bank 试点混淆。**高优先补读**。
- LearnLM 报告全文 PDF 的五原则清单与认知负荷研究（services.google.com v7 PDF）——五原则来自检索摘要。
- MAIC JCST 全文（agent 编排与学习增益数据）。
- DeepTutor 论文 arXiv:2604.26962 全文（GraphRAG/KT 机制）。
- Khanmigo 价格/美国限定（khanmigo.ai/pricing、support 文档）——来自检索摘要。
- Google Classroom MCP 官方文档（developers.google.com）——URL 真实但页面超时。
- 开源 Anki/Obsidian/Moodle MCP server 的逐一存在性。
- Generative Agents（Park 2023）原论文——本次未打开（常识存在，引用无风险，但按规则标注）。
- Duolingo "AI 生成 148 门课程"的官方声明——未检索到。
- NUMI EdWorkingPaper 26-1552、CLASS rubric 论文（arXiv:2503.06424）等 [仅搜索摘要] 级。

### 8.3 没找到（可能不存在或极新）

- AI Scientist/Agent Laboratory/Deep Research 用于高中探究式项目学习的实证案例。
- 多代理辩论/同伴互教的学习增益 RCT。
- "LLM 估计学习者 ZPD"的定量论文。
- 3D 打印 × AI agent 教育的严肃研究（本次未检索，如需可补一轮）。
- Khanmigo 主产品（非 Lite）完整系统提示词的可靠泄露。
- 中国产品（豆包/夸克/学而思/讯飞）的独立效果 RCT（全部为厂商自报数据）。

### 8.4 检索环境说明

WebSearch 多次 429 限流，部分查询依赖模型记忆的回答已按 `[凭记忆未核实]` 降级处理，未计入证据。arXiv ID 2604.26962 的"不存在"判断来自检索模型（它以为 2026-04 未到），实际今天是 2026-12-14，该 ID 合法（2026 年 4 月）。
