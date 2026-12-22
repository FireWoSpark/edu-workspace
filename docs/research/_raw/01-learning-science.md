# 原始证据笔记 01：学习科学经典理论及其证据强度

- 调研日期：2026-12-14（调研员执行日）
- 用途：为「AI 教育 × 家庭场景 × 3D 打印动手学科」深度报告提供原始证据；主笔将据此撰写正式文档
- 方法：WebSearch + 直接抓取一手来源（Nature/PubMed/ERIC/PMC/arXiv/出版社页面），预算约 35–50 次搜索/抓取，实际约 47 次
- 标注体系：
  - `[已读原文]` = 调研员真实打开并读取了该页面/摘要全文（WebFetch 或 webReader）
  - `[仅搜索摘要]` = 在 WebSearch 返回结果（含链接）中直接看到的信息，未打开原文
  - `[凭记忆未核实]` = 仅出现在搜索工具自己的"知识性回答"中（多为限流时的兜底生成），无真实链接支撑，**不可直接引用**
- 重要警示：调研中发现 WebSearch 的摘要（尤其是限流时生成的"知识总结"）出现多处与原文不符的数字（详见第 14 节），所有关键数字务必以本笔记标注为准。

---

## 1. 一对一辅导与掌握学习

### 1.1 Bloom 1984 "The 2 Sigma Problem"（原始说法）
| 项目 | 内容 |
|---|---|
| 原始出处 | Bloom, B. S. (1984). *The 2 Sigma Problem: The Search for Methods of Group Instruction as Effective as One-to-One Tutoring*. Educational Researcher, 13(6), 4–16. |
| 来源 | https://web.mit.edu/5.95/readings/bloom-two-sigma.pdf `[已读原文（通过 webReader 读取，实际返回的正文为标题与 JSTOR 引文页：确认标题、期刊、卷期页码无误）]` |
| 原始说法 | 标题即核心主张：寻找"与一对一辅导同样有效的群体教学方式"；辅导组比常规课堂高约 2 个标准差 |
| 核实情况 | 论文标题/出处已核实。正文细节（"受辅导学生的平均成绩超过 98% 的常规班学生"、辅导+掌握学习组合可达 2 sigma 等）本次**未能读到全文正文**，属常识性转述，标注 `[凭记忆未核实]` |
| 局限 | Bloom 的 2 sigma 来自 1970 年代–80 年代初的小样本实验室式研究（多数为短期、研究者自任辅导者、结果测量与教学内容高度对齐），Bloom 本人也在文中承认规模化与成本是未解问题 `[凭记忆未核实（Bloom 原文细节）]` |

### 1.2 VanLehn 2011（对 2 sigma 的重估，本专题最关键证据）
| 项目 | 内容 |
|---|---|
| 出处 | VanLehn, K. (2011). *The Relative Effectiveness of Human Tutoring, Intelligent Tutoring Systems, and Other Tutoring Systems*. Educational Psychologist, 46(4), 197–221. |
| 来源 | https://eric.ed.gov/?id=EJ946764 `[已读原文（ERIC 摘要页全文）]` |
| 核心的发现（摘要原文确认） | 既往"共识"认为：无辅导对照 d=0.3、ITS d=1.0、人类辅导 d=2.0；VanLehn 对比实验综述**否定了这一分层**：人类（成人导师）辅导实测 **d=0.79**，智能辅导系统（ITS，多为 step-based/substep-based 交互粒度）**d=0.76**，两者几乎无差距 |
| 设计 | 对"人类辅导 vs 计算机辅导 vs 无辅导"的对照实验进行系统综述；按交互粒度把系统分为 answer-based / step-based / substep-based |
| 含义 | "2 sigma"在更严格的对照实验中从未复现；好的 ITS ≈ 人类辅导（相对无辅导基准） |
| 局限 | 研究多为短期实验室/准实验；"无辅导"基线质量参差；d 值为跨研究汇总，异质性大 |

### 1.3 ITS 两个元分析
| 研究 | 出处 | 关键数字 | 标注 |
|---|---|---|---|
| Kulik & Fletcher 2016 | *Effectiveness of Intelligent Tutoring Systems: A Meta-Analytic Review*. Review of Educational Research, 86(1), 42–78. https://journals.sagepub.com/doi/abs/10.3102/0034654315581420 ；ERIC EJ1090502 | 50 项对照评估，**中位效应量约 0.66** | `[仅搜索摘要]` |
| Ma, Adesope, Nesbit & Liu 2014 | *Intelligent Tutoring Systems and Learning Outcomes: A Meta-Analysis*. Journal of Educational Psychology, 106(4), 901–918. https://psycnet.apa.org/record/2014-25074-001 ；Visible Learning MetaX 汇总 https://www.visiblelearningmetax.com/influences/view/intelligent_tutoring_systems | MetaX 数据库口径：107 项研究、14,321 人，**g≈0.41** | `[仅搜索摘要]` |
| 差异说明 | 0.66 vs 0.41 的差距主要来自纳入研究、对照条件（vs 一般课堂 vs 无处理）与结果测量对齐度的不同 | — | `[仅搜索摘要]` |

### 1.4 掌握学习元分析
| 项目 | 内容 |
|---|---|
| 出处 | Kulik, C.-L. C., Kulik, J. A., & Bangert-Drowns, R. L. (1990). *Effectiveness of Mastery Learning Programs: A Meta-Analysis*. Review of Educational Research, 60(2), 265–299. |
| 来源 | https://journals.sagepub.com/doi/abs/10.3102/00346543060002265 ；全文 PDF https://www.uky.edu/~gmswan3/575/kulik_kulik_Bangert-Drowns_1990.pdf |
| 关键数字 | 108 项对照评估；掌握学习对考试成绩有正面效应 `[仅搜索摘要]` |
| 争议 | 与 Slavin 的论战：Slavin 认为掌握学习的效应被"改变合格标准/重考"的方法学夸大；Kulik & Kulik (1990) 回应 *Is There Better Evidence on Mastery Learning? A Response to Slavin* `[仅搜索摘要]` |
| 含义 | 掌握学习"有效"但效应量取决于合格标准怎么定——AI 产品做"不达标不放行"时要意识到：测什么决定效应多大 |

### 1.5 真实世界规模化证据
| 研究 | 出处 | 关键数字 | 标注 |
|---|---|---|---|
| RAND 对 Cognitive Tutor Algebra I | Pane, Griffin, McCaffrey & Karam (2014). *Effectiveness of Cognitive Tutor Algebra I at Scale*. Educational Evaluation and Policy Analysis. RAND 简报 https://www.rand.org/pubs/research_briefs/RB9746.html ；论文 https://journals.sagepub.com/doi/10.3102/0162373713507480 | 约 147 所学校的随机现场实验；结论：数学成绩正面效应、足以抵偿其额外成本 | `[仅搜索摘要]`（RAND 官网页面两次抓取失败，未读到原文） |
| ASSISTments 家庭作业 RCT | Roschelle, Feng, Murphy & Mason (2016). *Online Mathematics Homework Increases Student Achievement*. AERA Open, 2(4). https://journals.sagepub.com/doi/10.1177/2332858416673968 | RCT，**d = 0.18**（七年级数学，及时反馈+提示的家庭作业系统） | `[仅搜索摘要]` |
| 复制研究 | WestEd/Feng 在缅因州的复制：显著正效应与长期效应 https://www.wested.org/support/efficacy-of-assistments-online-homework-support-for-middle-school-mathematics-learning | — | `[仅搜索摘要]` |
| 家教/辅导规模化元分析 | Nickow, Oreopoulos & Quan (2020). *The Impressive Effects of Tutoring on PreK–12 Learning*. NBER w27476. https://www.nber.org/papers/w27476 ；PDF https://www.nber.org/system/files/working_papers/w27476/w27476.pdf | 工作论文口径汇总效应约 **0.37 SD**（后正式发表版约 0.29 SD）；一对一形式最大（约 0.38） | `[仅搜索摘要]` |
| 更保守的重估 | Kraft (2024, Review of Educational Research)：*What Impacts Should We Expect from Tutoring at Scale?* https://journals.sagepub.com/doi/10.3102/00346543261446660 | 若采用更严格的"目标等效"对照，效应降至 **0.16–0.22 SD** | `[仅搜索摘要]` |

**小结（本节）**：真实世界的"辅导类干预"效应集中在 0.2–0.8 SD 区间；"2 sigma"是被高估的传说。一对一真人辅导规模化后约 0.3 SD 上下；软件系统 0.2–0.7 SD（取决于口径）。家庭作业场景的 ASSISTments RCT（d=0.18）说明：在真实学校里，很便宜的改动（作业及时反馈+提示）也能拿到真实但小的效应。

---

## 2. 最近发展区（ZPD）与脚手架

| 项目 | 内容 |
|---|---|
| Vygotsky 1978 | *Mind in Society*（Harvard University Press），ZPD 概念在西方普及的主要载体。注意：**"scaffolding"一词不是 Vygotsky 提的**，是 Wood, Bruner & Ross (1976)。`[仅搜索摘要]` |
| Wood, Bruner & Ross 1976 | *The Role of Tutoring in Problem Solving*. Journal of Child Psychology and Psychiatry, 17(2), 89–100. https://acamh.onlinelibrary.wiley.com/doi/10.1111/j.1469-7610.1976.tb00381.x 。提出 scaffolding 一词与六种支持功能（兴趣吸引、简化任务、维持目标、标记关键特征、控制挫折、示范）。`[仅搜索摘要]` |
| Puntambekar & Hübscher 2005 | *Tools for Scaffolding Students in a Complex Learning Environment: What Have We Gained and What Have We Missed?* Educational Psychologist, 40(1), 1–12. PDF: https://www.compassproject.net/Sadhana/teaching/711readings/Puntambekar.pdf 。指出脚手架概念从"一对一导师互动"被扩展/稀释到"任何支持工具"，淡化了 VanDerVen/动态诊断（student–tool 交互中的动态评估与 fading）等原始要素，主张"分布式脚手架"。`[仅搜索摘要]` |
| Koedinger & Aleven 2007（assistance dilemma） | *Exploring the Assistance Dilemma in Experiments with Cognitive Tutors*. Educational Psychology Review, 19(3), 239–264. PDF: https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf 。核心问题：何时给帮助（样例/提示）优于让学生独立解题，没有普适答案，需实验迭代。`[仅搜索摘要]` |

### 2.1 "85% 规则"（Wilson et al. 2019）——本次唯一逐字读完的原始论文
| 项目 | 内容 |
|---|---|
| 出处 | Wilson, R. C., Shenhav, A., Straccia, M., & Cohen, J. D. (2019). *The Eighty Five Percent Rule for optimal learning*. Nature Communications, 10, 4646. https://www.nature.com/articles/s41467-019-12552-4 `[已读原文（全文）]` |
| 结论 | 对**二分类任务 + 随机梯度下降类学习规则**，训练错误率最优值在**高斯噪声下 ≈15.87%**（即准确率 ~85%）；拉普拉斯噪声下 ~82%、柯西噪声下 75%；在最优错误率下学习速度比固定难度快得多（精度随 √t 增长 vs √(log t)） |
| 验证对象 | 三个**模拟**：单层感知机（每档 1000 次模拟）、两层网络 + MNIST 二分类（5000 trial × 1000 次重复）、Law & Gold 猴子知觉学习模型。**没有任何人类被试实验** |
| 作者自述局限 | 假设噪声为高斯/只影响尺度；批量学习、多类别任务尚未推广；作者明确说这是"迈向合意困难与最近发展区数学化的第一步" |
| 调研员注 | 该文常被自媒体引申为"人类应该把正确率控制在 85%"——原文只做了机器/神经模型模拟，人类外推缺乏直接实验证据。对 AI 产品可用作"动态难度目标"的启发式（把练习错误率目标设为 ~15%），但应作为假设而非定律 |

**fading（逐渐撤除）**：脚手架撤除是 Wood et al. 1976 框架与 Puntambekar & Hübscher 2005 批评的核心；系统性实证主要在 ITS 文献里（assistance dilemma 系列），未找到独立的"fading 元分析"（见第 15 节清单）。

---

## 3. 认知负荷理论（CLT）

| 项目 | 内容 |
|---|---|
| Sweller 1988 | *Cognitive Load During Problem Solving: Effects on Learning*. Cognitive Science, 12(2), 257–285. https://onlinelibrary.wiley.com/doi/10.1207/s15516709cog1202_4 。认为新手用"手段-目的"解题占用大量工作记忆，阻碍图式习得。`[仅搜索摘要]` |
| Sweller & Cooper 1985 | *The Use of Worked Examples as a Substitute for Problem Solving in Learning Algebra*. **Cognition and Instruction, 2(1), 59–89**（注意：不是 JEP）。5 个实验：学习样例组用时约为解题组一半、后续测试成绩更好（worked example effect）。https://www.tandfonline.com/doi/abs/10.1207/s1532690xci0201_3 `[仅搜索摘要]` |
| Sweller, Ayres & Kalyuga 2011 | *Cognitive Load Theory*. Springer, New York. ISBN 978-1-4419-8125-7. https://link.springer.com/book/10.1007/978-1-4419-8126-4 `[仅搜索摘要（出版信息核实，内容未读）]` |
| 专长逆转效应 | Kalyuga, Ayres, Chandler & Sweller (2003). *The Expertise Reversal Effect*. Educational Psychologist, 38(1), 23–31. https://www.tandfonline.com/doi/abs/10.1207/S15326985EP3801_4 。对新手有效的支持，对熟手变成冗余负担甚至反效——教学必须随学习者水平调整。`[仅搜索摘要]` |
| Mayer 多媒体学习原则 | 分段（segmenting）、空间邻近（spatial contiguity）、冗余（redundancy：图形+解说优于图形+解说+屏幕文字）、一致性、信号化等，见 Mayer *Multimedia Learning*（2001/2009）与 Cambridge Handbook of Multimedia Learning 章节 https://www.cambridge.org/core/books/cambridge-handbook-of-multimedia-learning/ `。`[仅搜索摘要（原则名称与方向核实，具体效应量未读原文）]` |
| Kirschner, Sweller & Clark 2006 | *Why Minimal Guidance During Instruction Does Not Work*. Educational Psychologist, 41(2), 75–86. https://www.tandfonline.com/doi/abs/10.1207/s15326985ep4102_1 。以工作记忆限制论证最小引导教学（建构主义/发现/问题式）低效。`[仅搜索摘要]` |
| Hmelo-Silver, Duncan & Chinn 2007 | *Scaffolding and Achievement in Problem-Based and Inquiry Learning: A Response to Kirschner, Sweller, and Clark (2006)*. Educational Psychologist, 42(2), 99–107. https://www.tandfonline.com/doi/abs/10.1080/00461520701263368 。回应：PBL/探究式并非"最小引导"，而是高度脚手架化的。`[仅搜索摘要]` |

**小结**：CLT 是教育心理学里证据链最长的理论之一（样例效应、专长逆转、多媒体原则都有大量实验复制），但注意：多数实验是实验室/短期、以"结构良好领域"（代数、机械、科学概念）为主；对开放性、创造性任务（如 3D 打印项目）的直接证据弱。

---

## 4. 提取练习与间隔

| 项目 | 内容 |
|---|---|
| Roediger & Karpicke 2006 | *Test-Enhanced Learning: Taking Memory Tests Improves Long-Term Retention*. Psychological Science, 17(3). https://journals.sagepub.com/doi/10.1111/j.1467-9280.2006.01693.x ；PubMed https://pubmed.ncbi.nlm.nih.gov/16507066 。一周后自由回忆：重复测试组约 61% vs 重复学习组约 40%。`[仅搜索摘要]` |
| Adesope, Trevisan & Sundararajan 2017 | *Rethinking the Use of Tests: A Meta-Analysis of Practice Testing*. Review of Educational Research, 87(3). https://journals.sagepub.com/doi/10.3102/0034654316689306 。118 项研究、217 个效应量，练习测试平均 **g ≈ 0.50**，优于重学与各类其他策略；跨题型/学科稳健。`[仅搜索摘要]` |
| Cepeda, Pashler, Vul, Wixted & Rohrer 2006 | *Distributed practice in verbal recall tasks: A review and quantitative synthesis*. Psychological Bulletin, 132(3), 354–380. https://pubmed.ncbi.nlm.nih.gov/16719566/ `[已读原文（PubMed 摘要）]`。**839 个评估、317 个实验、184 篇文献**；核心结论：学习间隔（ISI）与保持间隔（retention interval）**共同**决定保持率——保持期越长，最优间隔越长。注意：题目明确限定"verbal recall tasks"（言语回忆），不能无限外推到技能学习 |
| Bjork & Bjork 2011 | *Making things hard on yourself, but in a good way: Creating desirable difficulties to enhance learning*. In *Psychology and the Real World* (pp. 56–64). PDF: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf 。"合意困难"：间隔、提取、变式等短期降低表现、长期提升保持的策略。`[仅搜索摘要]` |

### 4.1 FSRS 间隔重复算法——委托方线索部分证伪
| 项目 | 内容 |
|---|---|
| 线索 | "Novikov 2024 arXiv *FSRS: A Modern, Efficient Spaced Repetition System*" |
| 核实结果 | **未能找到**该题名/该作者的 arXiv 论文。尝试核验 arXiv:2504.18271（一次搜索建议的"FSRS 论文"）结果是一篇大语言模型天线设计论文，与 FSRS 无关 `[已读原文（证伪）]` |
| 可核实的 FSRS 学术脉络 | ① Ye, J. & Su, J. 等，*A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling*（SSP-MMC），KDD 2022，代码 https://github.com/maimemo/SSP-MMC `[仅搜索摘要]`；② Su, J., Ye, J., Nie, L., Cao, Y., & Chen, Y. (2023). *Optimizing Spaced Repetition Schedule by Capturing the Dynamics of Memory*，KDD 2023（三组件记忆模型：难度/稳定性/可提取性），开源组织 open-spaced-repetition `[仅搜索摘要]`；③ FSRS 已被 Anki（23.10+）作为 SM-2 之外的调度器采用 `[仅搜索摘要]` |
| 与 SM-2 的对比 | 第三方基准（Expertium benchmark，用真实复习日志比较 RMSE/LogLoss/AUC）显示 FSRS 预测准确度优于 SM-2 https://expertium.github.io/Benchmark.html `[仅搜索摘要（页面抓取超时，未读到具体数字）]` |
| 局限 | KDD 论文的数据来自 MaiMemo（成人词汇学习 app）场景；对儿童/家庭场景、非词汇学科未见独立验证；"对比 SM-2"的优势幅度本次未读到一手数字 |

---

## 5. 自我解释、生成、教别人（门生效应）

| 项目 | 内容 |
|---|---|
| Bisra, Liu, Nesbit, Salimi & Winne 2018 | *Inducing Self-Explanation: a Meta-Analysis*. Educational Psychology Review. https://link.springer.com/article/10.1007/s10648-018-9434-x ；ERIC EJ1186664。64 项研究；自我解释提示带来强学习收益（约 g≈0.55，不同子集有波动）。`[仅搜索摘要]` |
| Chase, Chin, Oppezzo & Schwartz 2009 | *Teachable Agents and the Protégé Effect: Increasing the Effort Towards Learning*. Journal of Science Education and Technology. ERIC: https://eric.ed.gov/?id=EJ855299 ；PDF: https://aaalab.stanford.edu/assets/papers/2009/Protege_Effect_Teachable_Agents.pdf 。Betty's Brain 可教学代理：两个实验显示学生为"教自己的代理"付出更多努力、学到更多（门生效应）。`[仅搜索摘要]` |
| "Learning by teaching" 元分析 | Kobayashi (2019) 关于"准备教学 + 实际教学"对教学者自身学习的元分析存在（经 Lachner et al. 2022 *Educational Psychology Review* 引用链确认存在性）：https://link.springer.com/article/10.1007/s10648-021-09643-4 。**注意**：委托方线索中"Kobayashi 2019/2022 在 Psychonomic Bulletin & Review"有误——检索显示 2022 年该刊的相关论文是 Wong & Lim (2022, 29(1), 220–229)，不是 Kobayashi。`[仅搜索摘要]` |
| Nestojko, Bui, Kornell & Bjork 2014 | *Expecting to teach enhances learning and organization of knowledge in free recall of text passages*. Memory & Cognition, 42(7), 1038–1048. https://pubmed.ncbi.nlm.nih.gov/24845756 。仅仅是"预期要教别人"就改善学习与知识组织（根本没教）。`[仅搜索摘要]` |
| "费曼技巧" | **没有找到以"费曼技巧"为对象的严格同行评审实证研究**。通俗版本（fs.blog、Ali Abdaal 等）均为二手传播；能查到的实证只有零星小样本研究（如菲律宾 CALA 2022 K-12 在线学习研究、Adeoye 2023 "Feynman Techniques' Revolutionary Impact on Slow Learners"），质量与规模都不足以支撑"费曼技巧有效"的独立结论。其有效成分应归因于已被证实的自我解释（Bisra 2018）+ 预期教学效应（Nestojko 2014）+ 提取练习。`[仅搜索摘要]` |

---

## 6. 反馈与形成性评价

| 项目 | 内容 |
|---|---|
| Hattie & Timperley 2007 | *The Power of Feedback*. Review of Educational Research, 77(1), 81–112. DOI 10.3102/003465430298487. https://journals.sagepub.com/doi/abs/10.3102/003465430298487 。四层反馈模型：任务(task)/过程(process)/自我调节(self-regulation)/自我(self)。`[仅搜索摘要]` |
| Wisniewski, Zierer & Hattie 2020 | *The Power of Feedback Revisited: A Meta-Analysis of Educational Feedback Research*. Frontiers in Psychology, 10:3087. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.03087/full ；免费全文 PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC6987456/ `[已读原文（PMC 全文数据提取）]` |
| 实测数字（重要，网络流传版本常错） | 435 项研究、**k=994 个效应量**、N>61,000；全样本加权 **d=0.55**（95%CI 0.48–0.62）；剔除 35 个极端离群值后 **d=0.48**；按反馈类型：**高信息量反馈（任务+过程）d=0.99**、纠正性反馈 d=0.46、强化/惩罚 d=0.24；发表偏倚严重（Egger z=9.52, p<0.001；期刊研究驱动不对称、学位论文无）；异质性极高 I²≈86% |
| 注意 | 该元分析**没有**按 Hattie 四层分别报告效应量（编码的是反馈类型而非四层）；网上流传的"d=0.70、13,673 个效应量"版本是错的 |
| Black & Wiliam 1998 | *Assessment and Classroom Learning*. Assessment in Education: Principles, Policy & Practice, 5(1), 7–74. https://www.tandfonline.com/doi/abs/10.1080/0969595980050102 ；PDF: https://assess.ucr.edu/sites/default/files/2019-02/blackwiliam_1998.pdf 。形成性评价带来可观学习增益的名篇；常被引"效应量 0.4–0.7"——该数字区间本次只在工具知识性回答中出现 `[凭记忆未核实]`，原文以定性+叙事汇总为主 |

---

## 7. 发现式/探究式/项目式学习 vs 直接教学

| 项目 | 内容 |
|---|---|
| Alfieri, Brooks, Aldrich & Tenenbaum 2011 | *Does discovery-based instruction enhance learning?* **Journal of Educational Psychology, 103(1), 1–18**。https://psycnet.apa.org/record/2010-23599-001 ；ERIC EJ933606。元分析：**无辅助发现式**不优于甚至劣于直接讲授；**增强型发现**（反馈/样例/脚手架/诱发解释）优于其他条件。`[仅搜索摘要]` |
| Kirschner vs Hmelo-Silver 之争 | 见第 3 节；结论可归纳为"辩论焦点错位：真正变量是引导量，而非教学方法标签" |
| Lazonder & Harmsen 2016 | *Meta-Analysis of Inquiry-Based Learning: Effects of Guidance*. Review of Educational Research, 86(3), 681–718. DOI 10.3102/0034654315627366. PDF: https://pure.rug.nl/ws/files/81069469/Meta_analysis_of_inquiry_based_learning_Effects_of_guidance.pdf 。结论：探究式学习整体有正效应，**引导（尤其过程性脚手架与学习期反馈）一致提升效果**。`[仅搜索摘要（出处核实；具体效应量数字未读到一手）]` |
| Pedaste et al. 2015（非 2012） | *Phases of inquiry-based learning: Definitions and the inquiry cycle*. Educational Research Review, 14, 47–61. https://www.sciencedirect.com/science/article/pii/S1747938X15000068 。**委托方线索的"2012"有误**：该综述（五阶段探究循环：定向/概念化/调查/结论/讨论）发表于 2015。`[仅搜索摘要]` |
| Kapur 2008 | *Productive Failure*. Cognition and Instruction, 26(3), 379–424. https://www.tandfonline.com/doi/abs/10.1080/07370000802212669 。`[仅搜索摘要]` |
| Kapur & Bielaczyc 2012 | *Designing for Productive Failure*. Journal of the Learning Sciences, 21(1), 45–83（PF 四条设计原则）。`[仅搜索摘要]` |
| Sinha & Kapur 2021 | 元分析出处为 **Review of Educational Research, 91(5), 761–798**（DOI 10.3102/00346543211019105），标题 *When Problem Solving Followed by Instruction Works: Evidence for Productive Failure*。**委托方线索中的 "Psychological Bulletin 147(9) 910–929" 未获证实**。结论：先解题后教学（PS-I/productive failure）在概念理解与迁移上优于先教后练，优势集中在 6 年级以上。`[仅搜索摘要]` |

### 7.1 项目式学习（PBL）
| 研究 | 出处 | 关键数字 | 标注 |
|---|---|---|---|
| Chen & Yang 2019 | *Revisiting the Effects of Project-Based Learning on Students' Academic Achievement: A Meta-Analysis Investigating Moderators*. Educational Research Review. https://www.sciencedirect.com/science/article/abs/pii/S1747938X19300211 | 20 年文献元分析，学业成绩平均 **ES≈0.71**（中-大效应）；信息技术支持的 PBL 更强 | `[仅搜索摘要]` |
| 新近元分析 2023–2025 | Zhang et al. (2023, Frontiers in Psychology, 66 项研究) https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1202728/full ；Zhang (2024, Education and Information Technologies，PBL 与计算思维) https://link.springer.com/article/10.1007/s10639-023-12392-2 ；Kwon (2025, STEM Education，PBL 与创造力) https://www.aimspress.com/article/doi/10.3934/steme.2025014 | 均报告正效应 | `[仅搜索摘要]` |
| 更保守的综述 | Condliffe, Quint, Visher, Bangser, Drohojowska, Saco & Nelson (2017). *Project-Based Learning: A Literature Review*. MDRC Working Paper. https://www.mdrc.org/sites/default/files/Project-Based_Learning-LitRev_Final.pdf ；ERIC ED578933 | 叙事综述（非元分析），指出 PBL 证据基座薄、严格实验少、实施保真度是关键 | `[仅搜索摘要]` |
| 调研员注 | PBL 元分析的 0.7 量级效应普遍来自自愿采用/非随机对照研究，选择偏倚与发表偏倚未充分校正，应按"上界"而非"期望值"对待 | — | — |

### 7.2 教育机器人 / 创客 / 3D 打印
| 研究 | 出处 | 关键数字 | 标注 |
|---|---|---|---|
| Ouyang & Xu 2024 | *The effects of educational robotics in STEM education: a multilevel meta-analysis*. International Journal of STEM Education. https://link.springer.com/article/10.1186/s40594-024-00469-4 | 21 项研究 30 个效应量：知识 **g=0.528**、技能 **g=0.600**、态度 ≈0.5+ | `[仅搜索摘要]` |
| Lu 2025 | 创客学习（maker-centered learning）K-12 元分析 https://www.jstor.org/stable/48810708 | 总效应小-中：**g≈0.369** | `[仅搜索摘要]` |
| Lee 2023 | 韩国 K-12 3D 打印教育元分析（*Education and Information Technologies*）https://dl.acm.org/doi/10.1007/s10639-023-11644-5 | 报告正效应（具体数字未读原文） | `[仅搜索摘要]` |
| Papavlasopoulou, Giannakos & Jaccheri 2017 | 创客运动实证研究系统综述 https://www.sciencedirect.com/science/article/abs/pii/S1875952116300301 | 指出实证研究多为小样本、短周期、参与式设计取向 | `[仅搜索摘要]` |
| 调研员注 | 动手/机器人/创客方向存在元分析但证据等级普遍低于 CLT/提取练习一类：样本小、多为自选样本、常以态度与兴趣为主要结果；"3D 打印提升学科成绩"方向未见高质量 RCT 元分析 | — | — |

---

## 8. 教学代理（pedagogical agents）

| 项目 | 内容 |
|---|---|
| 委托方线索 | "Schroeder, Adesope & Barroso 2017 元分析" |
| 核实结果 | **未找到**该作者组合的 2017 教学代理元分析（Barroso 与 Schroeder 合著的是概念图方向论文）。真实存在的是：**Schroeder, Adesope & Gilbert (2013)**. *How Effective are Pedagogical Agents for Learning? A Meta-Analytic Review*. Journal of Educational Computing Research, 49(1). https://journals.sagepub.com/doi/10.2190/EC.49.1.a ；PDF: http://debdavis.pbworks.com/w/file/fetch/96898947/schroeder%20adesope%20gilbert%20--%20how%20effective%20are%20pedagogical%20agents.pdf 。43 项研究、3,088 名被试；教学代理对学习有**小而显著**的正效应。另有后续元分析（45 项研究、3,282 人，华盛顿州立大学图书馆记录 https://rex.libraries.wsu.edu/esploro/outputs/graduate/Pedagogical-agents-effects-on-learning-a/99900524806701842 ） | `[仅搜索摘要]` |
| 形象/语音/人形化的细分证据 | 本次未读到一手元分析数字；一般结论（来自 Mayer 多媒体与 persona 原则文献）：代理"存在感"有小效应，过度拟人化收益不明确——此判断在本次调研中**未经一手核实**，见第 15 节 | `[凭记忆未核实]` |

---

## 9. 动机与自我调节

| 项目 | 内容 |
|---|---|
| Su & Reeve 2011（自主支持干预元分析） | *A Meta-Analysis of the Effectiveness of Intervention Programs Designed to Support Autonomy*. Educational Psychology Review, 23, 159–188. PDF: https://selfdeterminationtheory.org/wp-content/uploads/2017/04/2011_Su_Reeve_Educ_Psych_Rev.pdf 。19 项研究：教师/家长等权威人物的自主支持行为**可被训练**，训练后向学生的自主支持迁移 d≈0.63。`[仅搜索摘要]` |
| Vasconcellos et al. 2020 | SDT 在学校情境的系统综述+元分析，*Journal of Educational Psychology*, 112(7), 1444–1469. https://psycnet.apa.org/journals/edu/112/7/1444 。注意：**主研究是体育课（PE）情境**，不宜直接外推全部学科。`[仅搜索摘要]` |
| Sisk et al. 2018（成长型思维元分析） | *To What Extent and Under Which Circumstances Are Growth Mind-Sets Important to Academic Achievement? Two Meta-Analyses*. Psychological Science. https://journals.sagepub.com/doi/10.1177/0956797617739704 ；PubMed https://pubmed.ncbi.nlm.nih.gov/29505339 。两个元分析：思维模式与成绩的相关很小；干预效应总体弱，仅对高风险/低 SES 学生有小效应。`[仅搜索摘要]` |
| Yeager et al. 2019（Nature 全国实验） | *A national experiment reveals where a growth mindset improves achievement*. Nature, 573, 364–369. https://www.nature.com/articles/s41586-019-1466-y ；PubMed https://pubmed.ncbi.nlm.nih.gov/31391586 。全国代表性样本（约 12,000+ 美国九年级学生）在线成长型思维干预：GPA 小幅提升，效应集中于低成绩与低 SES 学生，且依赖学校情境支持。`[仅搜索摘要]` |
| 争议后续 | Macnamara & Burgoyne (2022) 对成长型思维研究的批评、Yeager & Dweck (2020, *American Psychologist*) 的回应均存在（经搜索摘要确认存在性，未读原文）。`[仅搜索摘要]` |
| Dignath, Büttner & Langfeldt 2008（SRL 元分析） | *How Can Primary School Students Learn Self-Regulated Learning Strategies Most Effectively?*（Metacognition and Learning, 3, 231–264 https://link.springer.com/article/10.1007/s11409-008-9029-x ；另有 Educational Research Review 姊妹篇）。小学阶段 SRL 训练有效但效应小于中学。`[仅搜索摘要]` |

---

## 10. 建构主义 / 建造主义

| 项目 | 内容 |
|---|---|
| Papert 1980 | *Mindstorms: Children, Computers, and Powerful Ideas*. Basic Books（LOGO 语言、"mathland"隐喻）。`[仅搜索摘要（存在性核实）]` |
| Harel & Papert 1991 | *Constructionism*（Ablex），其中 *Situating Constructionism* 一章 https://web.media.mit.edu/~calla/web_comunidad/Reading-En/situating_constructionism.pdf 。`[仅搜索摘要]` |
| Resnick 2017 | *Lifelong Kindergarten: Cultivating Creativity through Projects, Passion, Peers, and Play*. MIT Press. https://mitpress.mit.edu/9780262037297/lifelong-kindergarten 。4P（项目/热情/同伴/玩）与创造性学习螺旋（属于设计哲学而非实证理论）。`[仅搜索摘要]` |
| 实证证据强度 | **弱-中**。可核实的批判性/系统综述：Papavlasopoulou et al. 2017（创客实证研究系统综述：小样本、短周期、以参与式设计为主）https://www.sciencedirect.com/science/article/abs/pii/S1875952116300301 ；*A Critical Review of Constructivist Theory and the Emergence of Constructionism*（arjonline）https://arjonline.org/article/a-critical-review-of-constructivist-theory-and-the-emergence-of-constructionism/abstract 。1980–90 年代 LOGO 效果之争（Roy Pea "Beyond the Metaphor of Learning"、DeCorte 等、LOGO 元分析只发现小的认知收益）只在工具知识性回答中出现，本次未打开原文。`[凭记忆未核实]` |
| 调研员注 | 建造主义更像"课程设计哲学"而非可检验理论；与 PBL 元分析证据嫁接时可引用 Chen & Yang 2019 / Ouyang & Xu 2024，但应声明证据等级差异 |

---

## 11. 家长参与与成人学习

### 11.1 家长参与
| 研究 | 出处 | 关键数字 | 标注 |
|---|---|---|---|
| Fan & Chen 2001 | *Parental Involvement and Students' Academic Achievement: A Meta-Analysis*. Educational Psychology Review | 25 项研究（1982–1999），家长参与与成绩的平均相关 **r≈0.25**（相关，非因果） | `[仅搜索摘要]` |
| Castro et al. 2015 | *Parental involvement on student academic achievement: A meta-analysis*. Educational Research Review. https://www.sciencedirect.com/science/article/abs/pii/S1747938X15000032 | 37 项研究（K-12）：**家长期望与直接学业支持关联最强；家庭监督、学校侧参与关联弱/不一致** | `[仅搜索摘要]` |
| Wilder 2014 | *Effects of parental involvement on academic achievement: a meta-synthesis*. Educational Review, 66(3), 377–397. https://www.tandfonline.com/doi/abs/10.1080/00131911.2013.780009 | 52 项研究的元合成；结论与上接近（期望类最强） | `[仅搜索摘要]` |
| Robinson & Harris 2014 | *The Broken Compass: Parental Involvement with Children's Education*. Harvard University Press. https://aaas.duke.edu/books/broken-compass-parental-involvement-childrens-education | 用纵向数据检验 60+ 种参与行为：多数常见形式（辅导作业、当志愿者、联系学校）**对成绩无正效应甚至负相关**；与元分析传统直接冲突 | `[仅搜索摘要]` |
| 调研员解读 | 两派并不完全矛盾：元分析多为相关设计（高期望家庭本来孩子成绩就好）；Robinson & Harris 强调因果。对产品的含义：家长"陪伴/共同学习"的因果收益未经证实，"家长设定期望与结构"（期望、氛围、规律）是相对最被支持的参与形式 | — | — |

### 11.2 成人学习 / Andragogy
| 项目 | 内容 |
|---|---|
| Knowles 的 andragogy | 1968 年提出；核心批评：Hartree (1984)、Merriam (1985, 2001)、Davenport (1987) 指其**缺乏实证检验**、介于"理论/原则/意识形态"之间、"成人自我导向"等假设描述的是理想情境而非可检验命题。此部分只在限流时的工具知识性回答中出现，**未打开原文**。`[凭记忆未核实]` |
| 自我导向学习（SDL） | 存在大量描述性研究与 SDLRS 量表传统，但因果证据弱——同上 `[凭记忆未核实]` |
| 调研员注 | 成人学习方向本次证据最薄弱，正式报告若引用需二次核实 Hartree/Merriam 原文 | — | — |

---

## 12. 学习者建模 / 知识追踪

| 项目 | 内容 |
|---|---|
| Corbett & Anderson 1995（BKT） | *Knowledge tracing: Modeling the acquisition of procedural knowledge*. User Modeling and User-Adapted Interaction, 4, 253–278. https://link.springer.com/article/10.1007/BF01099821 ；PDF: http://act-r.psy.cmu.edu/wordpress/wp-content/uploads/2012/12/893CorbettAnderson1995.pdf 。二节点动态贝叶斯网络（初始掌握/学习/猜测/失误四参数），支撑 Cognitive Tutor。`[仅搜索摘要]` |
| 知识空间理论（KST） | Doignon & Falmagne 1985 (*Spaces for the assessment of knowledge*, International Journal of Man-Machine Studies) 与后续专著；数学化建模"知识状态"，支撑 ALEKS 自适应测评。**本次只在限流兜底回答中出现，未打开原文**。`[凭记忆未核实]` |
| Piech et al. 2015（DKT） | *Deep Knowledge Tracing*. NIPS 2015. https://papers.nips.cc/paper/5654-deep-knowledge-tracing ；arXiv https://arxiv.org/abs/1506.05908 。LSTM 建模学生知识状态，在 ASSISTments 等基准上优于 BKT；后续学界指出其在曲线拟合与外推上的问题（本次未深挖）。`[仅搜索摘要]` |
| Koedinger, Corbett & Perfetti 2012（KLI 框架） | *The Knowledge-Learning-Instruction Framework: Bridging the Science-Practice Chasm to Enhance Robust Student Learning*. Cognitive Science, 36(5), 757–798（页码以论文为准）. PDF: https://pact.cs.cmu.edu/pubs/Koedinger,%20Corbett,%20Perfetti%202012-KLI.pdf ；PubMed https://pubmed.ncbi.nlm.nih.gov/22486653 。知识类型×学习事件×教学条件三 taxonomy 的桥接框架。`[仅搜索摘要]` |

---

## 13. 总表：理论 → 产品机制 → 证据强度 → 关键数字 → AI 辅导含义

| # | 理论/机制 | 可落地的产品机制 | 证据强度 | 关键数字与来源 | 对 AI 辅导（家庭+3D打印）的含义 |
|---|---|---|---|---|---|
| 1 | 一对一辅导（Bloom 2σ） | 真人/ Approximate "tutoring every student" | **中弱（2σ 高估）** | VanLehn 2011：人类 0.79 / ITS 0.76 `[已读原文]`；Nickow 2020 约 0.29–0.37；Kraft 2024 严格口径 0.16–0.22 `[仅搜索摘要]` | 不要以"复现 2σ"为目标宣讲；规模化后 0.2–0.3 SD 是现实预期 |
| 2 | ITS / 自适应系统 | 题目级提示、步骤级反馈、知识追踪 | **中-强** | Kulik & Fletcher 2016 中位 0.66；Ma et al 2014 g≈0.41；ASSISTments RCT d=0.18 `[仅搜索摘要]` | AI 导师的真实卖点：把"辅导级反馈"以极低成本铺开，期望值定在 0.2–0.5 SD |
| 3 | 掌握学习 | 不达标不放行 + 重学循环 | **中（受测量口径影响大）** | Kulik et al 1990（108 项）正效应；Slavin 质疑测量口径 `[仅搜索摘要]` | 掌握标准的设定即产品价值观：测什么、何时算掌握，决定"效果" |
| 4 | ZPD/脚手架 + fading | 动态难度、提示逐级撤除 | **中（概念强、定量弱）** | Wood/Bruner/Ross 1976；Puntambekar & Hübscher 2005（概念被稀释）`[仅搜索摘要]` | AI 天然适合做"逐级提示→撤除"，但需要把 fading 变成可评估的实验闭环 |
| 5 | 85% 规则 | 动态难度校准（目标错误率 ~15%） | **中弱（纯理论+模拟，无人类实验）** | Wilson et al 2019 Nat Commun `[已读原文]`：15.87%（高斯），82%/75%（拉普拉斯/柯西） | 可作为自适应难度默认参数与 A/B 假设来源，不能当"科学定律"宣传 |
| 6 | 认知负荷/样例/专长逆转 | 新手给样例、熟手撤样例；分段、邻近、去冗余的讲解设计 | **强（结构化领域）** | Sweller & Cooper 1985（5 实验）；Kalyuga 2003；Mayer 原则 `[仅搜索摘要]` | AI 讲解策略按用户熟练度切换"给样例 vs 让他做"；对 3D 打印等程序性内容尤其适用 |
| 7 | 提取练习 + 间隔 | 小测优先、FSRS 式复习调度 | **强（认知心理学最硬证据之一）** | Roediger & Karpicke 2006（61% vs 40%）；Adesope 2017 g≈0.50；Cepeda 2006（839 评估）`[仅搜索摘要/已读 PubMed]` | 产品的"复习引擎"可直接采用 FSRS（开源、KDD 论文、Anki 采用）；但需注意其数据来自成人词汇场景 |
| 8 | 自我解释 / 教别人 / 门生效应 | "讲给 AI 听"、学生教代理、预期教学 | **中-强** | Bisra 2018（64 研究）g≈0.55；Nestojko 2014；Chase 2009 Betty's Brain `[仅搜索摘要]` | "让孩子给 AI 当老师/给家长讲解"是低风险高契合机制（也天然绑定家庭共学场景） |
| 9 | 反馈 | 任务/过程级高信息量反馈；避免纯表扬 | **中-强（注意偏倚）** | Wisniewski 2020 `[已读原文]`：总体 d=0.55（离群后 0.48），高信息量 0.99 vs 强化 0.24；发表偏倚严重 | "夸夸式"反馈近乎无效；AI 反馈要给信息（哪错、为什么、下一步），人格表扬降级为氛围功能 |
| 10 | 无引导 vs 有引导 | 引导式探索：先给脚手架的自由探索 | **强（反对纯发现式）** | Alfieri 2011；Kirschner 2006 vs Hmelo-Silver 2007；Lazonder & Harmsen 2016 `[仅搜索摘要]` | "让孩子随便玩 3D 打印机"不会自动产生学习；探索环节要嵌入任务卡/提示/复盘 |
| 11 | Productive failure | 先让孩子试错，再给标准讲法 | **中-强（6 年级+）** | Kapur 2008；Sinha & Kapur 2021 RER 元分析 `[仅搜索摘要]` | 打印失败是最廉价的 productive failure 素材——把失败件变成教学事件 |
| 12 | PBL / 创客 / 机器人 | 项目制 + 实体产出 | **中（元分析数字偏高，需打折）** | Chen & Yang 2019 ES≈0.71 `[仅搜索摘要]`；Ouyang & Xu 2024 机器人 g≈0.53–0.60；创客 g≈0.369；MDRC 2017 提醒证据薄 | 3D 打印方向的直接证据量级约 0.3–0.6 SD、质量中等；立项时按保守值做规划 |
| 13 | 教学代理 | 虚拟角色/同伴陪伴学习 | **弱-中（小效应）** | Schroeder, Adesope & Gilbert 2013：43 研究、小而显著 `[仅搜索摘要]`；"Barroso 2017"线索未找到 | 代理形象是辅助功能，别把它当核心学习机制投入 |
| 14 | 自主支持（SDT） | 给选择权、解释理由、家长/系统少控制 | **中** | Su & Reeve 2011：19 研究 d≈0.63（训练权威人物变自主支持）`[仅搜索摘要]` | 对家长做"自主支持辅导训练"可能是差异化卖点（家庭场景独有杠杆） |
| 15 | 成长型思维 | 干预短片/语言重构 | **弱-中（效应小且集中）** | Sisk 2018（两元分析：总体弱）；Yeager 2019 Nature（低成绩/低 SES 学生小幅 GPA 提升）`[仅搜索摘要]` | 不宜作为主卖点；可作为低成绩用户的辅助模块，措辞避免"改变思维就能逆袭" |
| 16 | 自我调节学习（SRL）/元认知提示 | 计划-监控-复盘提示 | **中** | Dignath 2008：小学有效但效应小于中学 `[仅搜索摘要]` | 家庭场景可把 SRL 提示做给家长（引导式提问），而非直接做给孩子 |
| 17 | 建造主义 | 动手做作品、分享 | **弱-中（哲学>实证）** | Papavlasopoulou 2017 综述（小样本短周期）；PBL/机器人元分析间接支持 `[仅搜索摘要]` | 用建造主义讲故事可以，但效果主张应挂靠第 12 行的元分析并注明证据等级 |
| 18 | 家长参与 | 家长共同学习、期望管理 | **中（相关为主，因果弱）** | Fan & Chen 2001 r≈0.25；Castro 2015（期望>监督/学校参与）；Robinson & Harris 2014 反例 `[仅搜索摘要]` | 产品应优化"家长设定结构与期望"的机制，对"家长辅导作业"本身效果保持谦逊 |
| 19 | 学习者建模 | BKT/DKT/KST 驱动自适应 | **中（工程成熟、外显学习收益与模型精度脱钩的证据在积累）** | Corbett & Anderson 1995；Piech 2015；KLI 2012 `[仅搜索摘要]`；KST/ALEKS `[凭记忆未核实]` | 模型精度≠学习效果；以"教学决策质量"而非 AUC 为北极星指标 |
| 20 | 成人学习/andragogy | 成人版学习体验 | **弱（理论缺乏实证）** | Hartree/Merriam 批评 `[凭记忆未核实]` | 面向家长的"成人学习科学"宣称要克制 |

---

## 14. 被证据削弱的流行说法（直接给主笔）

1. **"一对一辅导=2 sigma"**：被 VanLehn 2011 重估为 0.79（人类）[已读原文]；真实世界规模化约 0.16–0.37 SD（Nickow 2020；Kraft 2024）[仅搜索摘要]。Bloom 原研究小样本、测量对齐。
2. **"ITS 效果接近魔法（d=1.0）"**：0.41–0.66 区间，且 ASSISTments 真实学校 RCT 只有 0.18。
3. **"反馈总有用"**：Wisniewski 2020 [已读原文]：强化/表扬类 d=0.24，仅高信息量反馈 d=0.99；发表偏倚严重。
4. **"无引导发现式学习培养创造力"**：Alfieri 2011 元分析：无辅助发现式劣于直接教学；只有"增强型发现"有效。
5. **"成长型思维改变成绩"**：Sisk 2018 元分析总体弱；Yeager 2019 全国实验仅低成绩/低 SES 小幅改善，且依赖学校配合。
6. **"学习风格（视觉型/听觉型）匹配教学"**：Pashler, McDaniel, Rohrer & Bjork 2008（Psychological Science in the Public Interest, 9(3), 105–119）：meshing 假设几乎无严格证据支持 https://journals.sagepub.com/doi/abs/10.1111/j.1539-6053.2009.01038.x `[仅搜索摘要]`。
7. **"费曼技巧"作为独立方法**：无严格同行评审实证；有效成分=自我解释+预期教学+提取练习（见第 5 节）。
8. **"85% 正确率是学习最优"当作人类定律**：Wilson 2019 是 SGD 二分类理论+模拟，无人类实验 [已读原文]。
9. **"家长多参与（陪写作业/志愿/联系学校）必然提升成绩"**：Robinson & Harris《The Broken Compass》纵向证据不支持；Castro 2015 显示只有"期望与直接学业支持"类关联强 [仅搜索摘要]。
10. **"PBL 效应量 0.7"照抄**：来自非随机对照为主的文献（Chen & Yang 2019）；MDRC 2017 提醒证据基座薄；创客方向更小（g≈0.37）。

---

## 15. 未核实 / 没找到 / 被证伪清单

**被证伪或需要改写的委托方线索：**
1. "FSRS 论文 = Novikov 2024 arXiv *FSRS: A Modern, Efficient Spaced Repetition System*" —— 未找到该论文； arXiv:2504.18271 与 FSRS 无关（天线设计论文）[已读原文，证伪]。可核实脉络为 SSP-MMC（KDD 2022）与 Su et al. 2023 KDD 论文 `[仅搜索摘要]`。
2. "Schroeder, Adesope & Barroso 2017 教学代理元分析" —— 未找到；真实的是 Schroeder, Adesope & Gilbert 2013 `[仅搜索摘要]`。
3. "Sinha & Kapur 2021 在 Psychological Bulletin" —— 元分析实际在 Review of Educational Research 91(5), 761–798 `[仅搜索摘要]`。
4. "Pedaste et al. 2012" —— 探究循环综述实际为 2015（ERR 14, 47–61）`[仅搜索摘要]`。
5. "Kobayashi 元分析在 Psychonomic Bulletin & Review (2022)" —— 2022 该刊相关论文是 Wong & Lim 2022；Kobayashi 2019 存在（经引用链确认）`[仅搜索摘要]`。
6. "Sweller & Cooper 1985 在 Journal of Educational Psychology" —— 实际在 Cognition and Instruction 2(1), 59–89 `[仅搜索摘要]`。

**搜而未得（如实缺口）：**
1. Bloom 1984 全文正文（MIT PDF 只返回标题+引文页）；"98th percentile"等正文细节未直读。
2. RAND Cognitive Tutor 简报正文（rand.org 两次抓取失败）；Year-2 效应量具体数字（约 0.22 的说法）未核实。
3. Kulik & Fletcher 2016 / Ma et al 2014 的原文摘要细读（仅搜索摘要）；两口径差异的作者自述原因。
4. Lazonder & Harmsen 2016 的具体效应量数字（出处已核实，数字未直读）。
5. "Fading" 的独立元分析：未找到。
6. 教学代理形象/拟人化程度的调节效应元分析数字：未找到一手。
7. 2023–2026 年针对"3D 打印教育"的高质量 RCT/元分析：只有韩国 Lee 2023 元分析线索，未读原文。
8. 成人学习：Hartree 1984 / Merriam 对 andragogy 的批评原文未打开（内容来自限流兜底回答，标注 [凭记忆未核实]）。
9. 知识空间理论（Doignon & Falmagne）原文与 ALEKS 验证研究：未直读（[凭记忆未核实]）。
10. Black & Wiliam 1998 的"0.4–0.7"效应区间：出处未核实（工具知识性回答中流传）。
11. Betty's Brain 规模化 RCT / 后续长期研究：本次未系统检索。
12. Wisniewski 2020 网络流传"d=0.70、13,673 效应量"版本：与 PMC 原文（d=0.55/0.48、k=994）不符 [已读原文]，正式报告务必用原文数字。

**标注统计**：`[已读原文]` 5 处核心来源（Wilson 2019 全文、VanLehn 2011 ERIC 摘要、Wisniewski 2020 PMC 全文数据、Cepeda 2006 PubMed 摘要、Bloom 1984 引文页+证伪 arXiv:2504.18271）；其余关键主张多为 `[仅搜索摘要]`；成人学习与 KST 两块最薄弱。

---

*笔记完。主笔引用时：带 `[凭记忆未核实]` 的内容一律不得进入正式报告正文；带 `[仅搜索摘要]` 的数字建议在成稿前抽查一次原文页。*
