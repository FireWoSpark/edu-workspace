# 原始证据笔记 06：3D 打印等"动手制作"类学科与 AI 学习的结合
## ——教学法定义、实证、成本、安全、工具链、中国供应链

- 调研员：AI 调研员（原始证据笔记，供主笔撰写正式文档引用）
- 查询日期：2026-12-14（价格如无特别注明均为该日查询；促销价时效性极强，引用时务必注明"查询日/促销口径"）
- 核实标注体系：
  - `[已读原文]` = 调研员用 WebFetch/webReader 打开并读过该 URL 的正文；
  - `[仅搜索摘要]` = 在 WebSearch 结果块（含链接）中直接看到的内容，未打开原文；
  - `[凭记忆未核实]` = 常识性/记忆性信息，本轮未找到可打开的来源，**引用前必须自行核实**；
  - `[未核实]` = 线索明确给了但本轮没有核实到，不能进入正式文档。
- 预算使用：约 50 次搜索/抓取。

---

## 0. 给主笔的 5 句话摘要

1. 委托方给的文献线索 **"Ford & Minshall 2019《Inviting Strategic Thinking…: A Proposed Taxonomy of 3D Printing Pedagogies》查无此篇"**——同名作者的真实论文是《Invited review article: Where and how 3D printing is used in teaching and education》（Additive Manufacturing, 2019，六大应用类目），"五类教学法分类"的出处未找到，疑为与其他文献混淆（见 §1.1）。
2. 定量证据最强的一篇：Lee 2023 对韩国 K-12 3D 打印研究的元分析，**总效应量 g≈0.759（中等）** `[仅搜索摘要]`；创客/机器人方向有综述但效应量证据分散、质量参差。
3. 成本门槛在 2026 年已极低：**拓竹 A1 mini 单机京东原价约 1299 元、国补+券后实付约 750 元** `[已读原文·什么值得买]`；"一间 30 人教室"的合理预算约 3–8 万元（自算，见 §3.6）。
4. 安全上最重要的事实：**FDM 打印会释放 UFP/VOC（ABS 显著高于 PLA）**，NIOSH 2025 年发表的 11 所学校实测研究证实排放存在、通风普遍不足 `[已读原文]`；测试标准为 ANSI/CAN/UL 2904（2019 首版/2023 第 2 版），光固化树脂不适合低龄/家庭场景。中国侧的"创客教室装备规范"具体标准编号**本轮未核实到**。
5. AI 结合点里商业成熟度最高的不是"文生 CAD"，而是：LLM 生成参数化建模代码（OpenSCAD/CadQuery，研究活跃）、打印失败检测（Obico/厂商 AI 摄像头）、以及**用 LLM agent 经 MCP 协议直接查/控打印机**（OctoEverywhere、开源 mcp-3d-printer-server，2025 年已出现）。

---

## 1. 教学法与实证

### 1.1 Ford & Minshall 2019（线索核实：题目有误）

| 项目 | 线索说法 | 核实结果 |
|---|---|---|
| 作者/年份 | Ford & Minshall 2019 | ✅ 属实 |
| 标题 | "Inviting Strategic Thinking in Maker Education: A Proposed Taxonomy of 3D Printing Pedagogies" | ❌ **查无此篇** |
| 真实论文 | — | **《Invited review article: Where and how 3D printing is used in teaching and education》**, Additive Manufacturing, 2019（剑桥 IfM），系统综述，约 654 次被引 [仅搜索摘要] |
| 结论 | "5 类教学法" | 真实论文提出的是 3D 打印在教育中的**六大用途**：教学生 3DP、教教师 3DP、教设计/创造力方法、制作助学习教具、制作辅具/辅助技术（+学生自用制造）[仅搜索摘要] |

- 来源：
  - ScienceDirect 出版社页：https://www.sciencedirect.com/science/article/abs/pii/S2214860417304815 `[仅搜索摘要]`
  - 剑桥 Apollo 开放仓储（可免费下载）：https://www.repository.cam.ac.uk/items/882326a5-bffa-4012-a7df-5e6a8941786f `[仅搜索摘要]`
- 对"5 类教学法"的替代检索：搜 "taxonomy 3D printing pedagogy maker education strategic thinking" 无同名文献；最接近的是 Ng 2022 数学 3D 打印教学 scoping review（对所用教学法做了归类）与 Elmoazen 2026 学段 makerspace 元系统综述（建议建立 taxonomy）[仅搜索摘要]。**结论：该"五分类"出处未核实，不要写进正式文档。**

### 1.2 3D 打印教育效果的定量证据（2019–2026）

| 研究 | 类型 | 关键数字/结论 | 来源与核实 |
|---|---|---|---|
| Lee 2023, *Education and Information Technologies*（韩国 K-12） | 元分析 | **总效应量 g = 0.759（中等）**，各学段/学科有分解 | https://dl.acm.org/doi/10.1007/s10639-023-11644-5 `[仅搜索摘要]` |
| Salazar 2022（解剖学复杂结构教学，10 组） | 元分析 | 3D 打印模型组客观测试成绩**约高 11%** | https://pmc.ncbi.nlm.nih.gov/articles/PMC9583986 `[仅搜索摘要]`（医学教育，可作"具象化收益"旁证） |
| Lin 2018, EURASIA J. | 准实验 | 3D 打印融入 STEM PBL 有效（91 次被引） | https://www.ejmste.com/download/the-effectiveness-of-using-3d-printing-technology-in-stem-project-based-learning-activities-5592.pdf `[仅搜索摘要]` |
| Khurma et al. 2023, CEDTech | 实验 | 小学 3D 打印整合提升 STEM 态度（45 次被引） | https://www.cedtech.net/article/exploring-the-impact-of-3d-printing-integration-on-stem-attitudes-in-elementary-schools-13568 `[仅搜索摘要]` |
| Ng 2022（数学 3D 打印 scoping review，81 次被引） | 系统综述 | 归类了数学中的 3D 打印教学法 | https://journals.sagepub.com/doi/10.1177/27527263221129357 `[仅搜索摘要]` |
| Elmoazen et al. 2026, *Int. J. Technology and Design Education* | 元系统综述 | 学校 makerspace 研究地图化，提出应建立 taxonomy | https://link.springer.com/article/10.1007/s10798-026-10093-8 `[仅搜索摘要]` |
| Munir 2025, *Innovations in Education and Teaching International* | 综述 | 3D 打印在工程教育中的角色 | https://www.tandfonline.com/doi/full/10.1080/14703297.2024.2346554 `[仅搜索摘要]` |

> 证据质量提示：Lee 2023 的 g=0.759 来自韩国样本（多为短期干预+满意度/态度类结果），主笔引用时应写"中等效应、证据多为准实验、长期学业成绩证据薄弱"。

### 1.3 创客教育综述与教育机器人元分析

- **Halverson & Sheridan 2014**《The Maker Movement in Education》，*Harvard Educational Review* 84(4): 495–504，DOI: 10.17763/haer.84.4.34j1g681403068506（约 2166 次被引）——创客运动进入教育的奠基性框架文 [仅搜索摘要]（DOI 与期刊卷期来自搜索结果；PsycNet: https://psycnet.apa.org/record/2014-57195-004）
- **Lu（X.）**：maker-centered learning 对 K-12 结果的元分析（JSTOR）：https://www.jstor.org/stable/48810708 `[仅搜索摘要，具体效应量未读到原文]`
- **Davies et al.（2024）**：2021–2023 年 K-12 创客教育系统综述，*IJTDE*：https://link.springer.com/article/10.1007/s10798-024-09921-6 `[仅搜索摘要]`
- 教育机器人：
  - Benitti 2012, *Computers & Education* 58(3):978–988（系统综述：对科学/数学学习有贡献，部分研究结果混合）[仅搜索摘要，PDF 镜像见 INTEF]
  - Anwar et al. 2019, *J-PEER*（147 项 K-12 研究，2000–2018）：https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1223&context=jpeer `[仅搜索摘要]`
  - Wang et al. 2023, *Sustainability*（元分析：对**态度**效果最强、对理论知识较弱）：https://www.mdpi.com/2071-1050/15/5/4637 `[仅搜索摘要]`
  - Mukhasheva et al. 2023（小学生认知结果元分析）：https://www.eu-jer.com/the-impact-of-educational-robotics-on-cognitive-outcomes-in-primary-students-a-meta-analysis-of-recent-studies `[仅搜索摘要]`

### 1.4 MIT FabLearn / Paulo Blikstein 的批判

- Blikstein 2013《Digital Fabrication and 'Making' in Education: The Democratization of Invention》（书章，2000+ 被引；PDF: https://tltlab.org/wp-content/uploads/2019/02/2013.Book-B.Digital.pdf ）[仅搜索摘要]
- 线索中的"打印一个现成模型几乎学不到东西"的**准确出处未核实**：检索 Blikstein "Sirens' Song" 无同名论文（我记忆中 FabLearn 2013 有 Blikstein & Krannich 关于学生对数字制造期望的论文，但本轮未检索到，**标 [未核实]**）。可用的可靠表述来自 EdSurge 2016 访谈：Blikstein 主张 maker-ed 的成效在**过程而非产品**："it's about process, not products"：https://www.edsurge.com/news/2016-05-26-stanford-fablearn-s-paulo-blikstein-on-the-efficacy-of-maker-ed-it-s-about-process-not-products `[仅搜索摘要]`
- FabLearn 会议/实验室主页：https://fablearn.org/labs `[仅搜索摘要]`

### 1.5 哈佛 Project Zero "Agency by Design"（已读官方页面）

- 官方页：https://pz.harvard.edu/projects/agency-by-design `[已读原文]`
- 起于 2012 年（奥克兰学区起步，后扩至 Pittsburgh/香港/DC），研究对象是 "maker-centered learning"。
- **三种 maker capacities（原文用词）**：**looking closely / exploring complexity / finding opportunity**。
- 核心概念：**maker empowerment**（"individual and collective agency seen through the lens of making"）、**sensitivity to design**、把世界看作 "malleable"（可塑）；配套 30+ 教师工具；Documentation + Assessment 部分 "Inquiry Cycle" = Design–Do–Document–Reflect。
- **"Beyond Rubrics" 不在 PZ 该页面上**：它是 **MakerEd 组织 × MIT Playful Journey Lab** 的合作项目（嵌入式评价工具包，三阶段活动：setting context / capturing evidence / reflection）：
  - MakerEd 官方工具包页：https://makered.org/resource/beyond-rubrics-toolkit `[仅搜索摘要]`
  - MIT Open Learning 项目页：https://openlearning.mit.edu/beyond-rubrics `[仅搜索摘要]`
  - 2024 年 Boise State 试点研究（课后 makerspace 中的信效度）：https://scholarworks.boisestate.edu/td/2160 `[仅搜索摘要]`

### 1.6 课程框架

| 框架 | 核心内容 | 来源与核实 |
|---|---|---|
| PBLWorks（原 Buck Institute）黄金标准 PBL | 7 个" Essential Project Design Elements"：Challenging Problem or Question / Sustained Inquiry / Authenticity / Student Voice & Choice / Reflection / Critique & Revision / Public Product + 7 项教学实践 | 官方页 https://www.pblworks.org/gold-standard/pbl-project-design `[仅搜索摘要]`（7 要素清单来自搜索结果正文） |
| EiE（Engineering is Elementary，波士顿科学博物馆，2003 起，现 PreK–8） | 5 步工程设计流程（Ask→Imagine→Plan→（Create/Test）→Improve），面向 K-5 | 搜索确认（STEMAK/NAE "The Bridge"/eie.org）；**建议主笔引用前打开 eie.org 复核** `[仅搜索摘要]` |
| NASA 工程设计流程 | 教育版 EDP（Define/Plan/Build/Test/Improve 等变体） | 搜索结果间接提及 `[仅搜索摘要]`；NASA 官方页面未打开 → 引用需复核 |
| Resnick 创造性学习螺旋 | imagine→create→play→share→reflect（循环）；" kindergarten approach"（Projects, Peers, Passion, Play） | Resnick 本人 Medium（五要素原文）：https://mres.medium.com/ten-tips-for-cultivating-creativity-fe79e7ebb83e `[仅搜索摘要]`；MIT 论文 PDF：https://web.media.mit.edu/~mres/papers/constructionism-2014.pdf `[仅搜索摘要]` |
| IB 设计循环 / PLTW | 本轮**未单独检索**，标 [未核实]，正式文档引用前需查 IB 官方与 PLTW 官网 | — |

### 1.7 年龄条款与适龄工具（家庭场景关键）

| 工具/产品 | 官方年龄信息 | 来源与核实 |
|---|---|---|
| Tinkercad（Autodesk） | 13 岁以上可自注册；**13 岁以下走 COPPA"child account"：临时受限账号 14 天有效，需家长/教师批准激活**；教师班级码/链接是推荐入口 | 官方 Privacy FAQ https://www.tinkercad.com/privacy-faq ；官方帮助"Signing up as a student under 13" https://www.tinkercad.com/help-center/signing-up-as-a-student-under-13 `[均仅搜索摘要，URL 为官方域名]` |
| Onshape 教育版 | 学生 Plan "any age"；13 岁以下在教育场景+家长同意下可用（COPPA 合规声明） | https://www.onshape.com/en/education/sign-up ；论坛 https://forum.onshape.com/discussion/9733/under-13-accounts-age-restriction `[仅搜索摘要]` |
| 中望 3D One 系列 | **"专为 8~18 岁青少年打造"**（官网原文）；含 3D One / Plus / Cut（激光切割）/**AI**（物理仿真+机器人仿真+AI）四个产品；积木编程↔Python 互换；输出接 3D 打印/激光/CNC | 官网产品页 https://www.zwsoft.cn/product/edu/3done `[已读原文]` |
| LEGO SPIKE Essential | 官方页面标 **Grades 1–5**（官方 successor 线覆盖 K-2 / 3-5 / 6-8） | https://education.lego.com/en-us/products/lego-education-spike-essential-set/45345/ `[已读原文]`（注：该页为已退役产品页） |
| BBC micro:bit | 官网首页无明确年龄（"every child"）；流传的 "8+" 说法本轮**未核实**到官方页面 | https://microbit.org `[已读原文·首页无年龄]` |
| Machine Learning for Kids（Dale Lane/IBM 开源 taxinomitis） | 面向中小学生；免费；与 Scratch/App Inventor 集成；仓库 IBM/taxinomitis | 站点 https://machinelearningforkids.co.uk `[已读原文·仅导航，正文为 JS 渲染未取到]`；GitHub https://github.com/IBM/taxinomitis `[抓取超时，未读原文]` → **免费/年龄说法标 [仅搜索摘要]** |
| Teachable Machine（Google） | 免费、浏览器内、无需账号/编码，训练图像/声音/姿态三类模型，可导出 TensorFlow.js | 官方 https://teachablemachine.withgoogle.com ；Google Creative Lab 页 https://experiments.withgoogle.com/teachable-machine `[均仅搜索摘要]` |
| Makeblock mBot 系列 | 媒体/测评口径 8 岁以上（"年龄小的当遥控玩具，大的学编程"） | 知乎测评 https://zhuanlan.zhihu.com/p/90349059 `[仅搜索摘要]`；果壳（三场景：学校/教培/家庭）https://m.guokr.com/article/458067 `[仅搜索摘要]` |

---

## 2. 安全与规范

### 2.1 FDM 排放物（UFP/VOC）代表研究

| 研究 | 发现 | 来源与核实 |
|---|---|---|
| Stephens et al. **2013**, *Atmospheric Environment*（被引 ~755） | 桌面 3D 打印释放 UFP；PLA 与 ABS 排放率差异巨大 | 论文 PDF 镜像 http://built-envi.com/portfolio/ultrafine-particle-emissions-from-3d-printers/ （作者实验室页）`[仅搜索摘要]` |
| Azimi et al. **2016**, *Environ. Sci. Technol.*（被引 ~564） | UFP + VOC（含乳酸/甲醛类）系统测量 | https://pubs.acs.org/esthag/article/50/3/1260/825584/ `[仅搜索摘要]` |
| **Steinle 2016**（不是 2013！），*J. Occup. Environ. Hyg.*（被引 ~246） | 办公室实测；打印机使用 7 个月后排放率上升（PLA×2、ABS×4）；2.5 m 外未检出、近源浓度升高 | https://pubmed.ncbi.nlm.nih.gov/26550911 `[仅搜索摘要]` |
| Dunn et al. 2020（CDC/NIOSH） | 多台打印机场景：ABS 高于 PLA；降低喷嘴温度可减排 | https://stacks.cdc.gov/view/cdc/223801/ `[仅搜索摘要]` |
| **Glassford & Li 2025**, *Journal of School Health* 95(4-5):307–316 | **11 所大学与 K-12 学校现场评估**：打印期间检出 VOC 与 UFP；多数点位通风不足；建议工程控制/行政控制/PPE | https://stacks.cdc.gov/view/cdc/208674 `[已读原文]` |
| Zhang et al. 2017、Stabile et al.（线索） | Zhang 2017 具体篇目**未核实**；Stabile 确为该领域作者（意大利学校场景 UFP 研究）但具体论文本轮未打开 | — `[未核实]` |

要点（供主笔）：**"家庭/教室默认可安全使用"没有证据支持**；共识是 PLA 低排放≠零排放、ABS 不建议无通风使用、打印机应放通风处/封闭舱内，儿童在旁时长要控制。

### 2.2 标准

- **ANSI/CAN/UL 2904**《Standard Method for Testing and Assessing Particle and Chemical Emissions from 3D Printers》：2019 首版，**2023 第 2 版**；覆盖 FDM 与光聚合两类、颗粒（粗/细/超细）+VOC+醛类（含甲醛）；对应 **UL GREENGUARD 3D 打印机认证**（学校/办公低排放阈值）。标准 PDF（UL Chemical Insights）：https://chemicalinsights.ul.org/wp-content/uploads/2022/12/ANSI-UL-2904_1_en.pdf ；UL 公告 https://ulse.org/news/news-ul-publishes-ansicanul-2904-standard-3d-printers ；GREENGUARD 公告 https://www.ul.com/news/ul-announces-greenguard-certification-3d-printers `[均仅搜索摘要]`
- UL 2904 是**排放测试方法**，不是整机电气安全认证 `[仅搜索摘要]`。
- **中国侧**：《中小学创客教室建设/装备规范》类标准——本轮检索到线索（教育装备行业协会团体标准、JY/T 装备配置标准体系、GB 50099-2011《中小学校设计规范》），但**未能核实任何专门针对创客教室/3D 打印教室的国家/行业标准编号与名称** → 进 §9 未核实清单。查询入口：全国团体标准信息平台 www.ttbz.org.cn、全国标准信息公共服务平台 std.samr.gov.cn、中国教育装备行业协会 ceeia.cn。

### 2.3 光固化（树脂）打印的毒性

- 厂商/渠道共识（均为厂商技术博客，非同行评审）：
  - Formlabs：液态树脂是**致敏物（sensitizer）**，反复接触可致敏；皮肤接触立即清洗 https://formlabs.com/blog/resin-safety-resin-terms-faq `[仅搜索摘要]`
  - AmeraLabs（树脂厂）：未固化树脂中的**丙烯酸酯**导致刺激性/过敏性皮炎；澄清+破除误区 https://ameralabs.com/blog/resin-safety-myths-3d-printing `[仅搜索摘要]`
  - MatterHackers：未固化树脂有毒、属**危废**（沾树脂的纸巾/失败件需先固化再按危废处置）https://www.matterhackers.com/articles/photopolymer-resin-3d-printing-safety `[仅搜索摘要]`
- 教育场景含义：树脂打印需要手套+通风+危废处置+成人全程操作，**不适合小学家庭场景**（小学段建议只做 FDM）；中学可教师演示。此为据上推理，非独立来源。

### 2.4 厂商教育安全功能（2026 现状）

| 厂商 | 教育相关安全/产品信息 | 核实 |
|---|---|---|
| 拓竹 Bambu Lab | 官网设 STEAM/素质教育页；北美 2026-05 起"School Ambassador"学生大使计划（3druck.com 报道）；P 系列**全封闭机箱**被视为学校更安全选择；A1/A1 mini 开放框架需成人监督 | `[仅搜索摘要·无逐一链接]`；wiki 安全页 https://wiki.bambulab.com 存在 `[凭记忆未核实]` |
| 创想三维 Creality | GS-01 高速全封闭机型面向教育（重庆教育装备展展示，600mm/s、300³ 成型仓）；K2 Plus/K 系列 K 系列**封闭机箱**+CFS 多色；未见正式命名的"教育版"安全计划 | `[仅搜索摘要·无逐一链接]` |
| xTool | M2 多合一为**封闭式机身、开盖即停、双摄定位**（10W 基础款等配置）；"S1 教育版"专属价格未检索到 | 京东页 https://www.jd.com/jiage/16723d8d91ff95c34b38.html `[仅搜索摘要]` |

### 2.5 陪护与年龄的通行做法

- 综合以上：FDM 小学段可在成人看管下使用（热端 200℃+、热床 60℃+ 是主要烫伤源）；切片/建模全年龄；**树脂与激光切割小学段不建议、初中以上教师操作为主**——此段为调研员综合判断，建议主笔引用时标注"综合判断"。

---

## 3. 工具链与成本（2026-12-14 查询）

### 3.1 入门 FDM 打印机零售价（中国大陆）

| 型号 | 渠道/口径 | 价格 | 核实 |
|---|---|---|---|
| 拓竹 A1 mini 单机 | 京东拓竹官方旗舰店，原价 | **1299 元**（页面标价 1229 元）；国补 15%+券后**实付 750.55 元**（页面标"365天新低"，日期 10-20，优惠已过期） | https://www.smzdm.com/p/184243655 `[已读原文]` |
| 拓竹 A1 mini 多色套装（含 AMS lite） | 市场价 | 约 2799 元 | `[仅搜索摘要]`（知乎评测口径，未打开） |
| 拓竹 A1 / A1C | 京东自营在售（A1 单机、A1C 多色版、"A1C STEM 教育组合+LED 灯"均 20000–50000+ 条评价） | 页面为动态加载**未显示数字** | https://www.jd.com/jiage/6708a8e02e6bceb7721.html `[已读原文·无价格数字]` |
| 拓竹 H2D（2025-03-25 发布） | 官方发售价 | 单机 **¥11,999**；多色套装 ¥13,999；激光 10W 全能 ¥17,999；激光 40W ¥21,999（国际起价约 $1,729） | `[仅搜索摘要]`（官网产品页 https://bambulab.cn/zh-cn/h2d 未含价格） |
| 创想 Hi | 618 促销报道 | 低至 **799 元**（单机） | `[仅搜索摘要]` https://www.nanjixiong.com/thread-180520-1-1.html |
| 创想 Ender-3 V3 Plus | 官网新品预售 | **2099 元**（前 50 名返 100 → 1999）；300×300×330mm，600mm/s | `[仅搜索摘要]` https://www.creality.cn/cn/blog/news-4637 |
| 创想 K1C | — | 本轮未获可靠价 → 未核实 | — |
| Anycubic Kobra 3 Combo（含 ACE Pro） | 多色 FDM | 约 **¥1549 起**（2024-05 发布，四色可扩 8 色） | `[仅搜索摘要]` |
| Anycubic Photon Mono M7 Pro / P1（光固化） | 旗舰树脂机 | 价格未获可靠数 → 未核实 | `[仅搜索摘要·无数]` |

### 3.2 耗材与配件

- PLA 1kg：本轮**未核实到可靠单价**（京东动态页无价格；搜索引擎限流）。搜索摘要中的"30–80 元/国产、80–150 元/品牌"为模型生成内容，**不可引用** → 进未核实清单。京东页面上可见"彩多屋 PLA+ 1.75mm 1kg"等商品存在 `[已读原文·仅商品名]`。
- 3D 扫描仪（先临三维 EinScan）：淘宝价格区间 **¥15,999–31,999**（不同型号）；EinScan Libre（内置 AI 处理器、无线一体、无需电脑）官方定位适合教育；桌面型 EinScan SE/SP V2 为常见教育机型；"教育版专属价"未检索到 | https://www.shining3d.cn `[仅搜索摘要]`
- 激光切割/雕刻（xTool）：M2 封闭式、开盖即停、双摄定位 `[仅搜索摘要]`；**教育入门款具体价格未核实**。

### 3.3 CAD 工具

| 工具 | 价格/年龄/系统 | 核实 |
|---|---|---|
| Tinkercad | 免费；网页端；13 岁以下 child account（见 §1.7）；**中国访问不稳定**（国内论坛有"注册可用但时好时坏"的反馈） | https://www.tinkercad.com/privacy-faq `[仅搜索摘要]`；访问性：https://www.3dzyk.cn/thread-1642-1-1.html `[仅搜索摘要]` |
| Fusion 360 | **学生/教育者免费**（每年续期，SheerID 认证）；教学机构免费 | https://www.autodesk.com/in/education/edu-software/fusion ；资格 https://www.autodesk.com/support/account/education/students-educators/eligibility `[仅搜索摘要]` |
| Onshape | 学生/教育者免费；13 岁以下+家长同意可用；非教育 Free plan（公开文档）仍可用 | https://www.onshape.com/en/education/plans `[仅搜索摘要]` |
| FreeCAD / OpenSCAD / Blender | 均免费开源 | `[凭记忆未核实]`（官网 freecad.org / openscad.org / blender.org） |
| **中望 3D One** | 8~18 岁；教育版按授权规模定价（第三方报价平台显示 ¥58/144/288/576 多档——**未经官方确认**）；3D One Plus 华为云市场报价约 ¥5,800；"家庭版免费"说法出自搜索摘要（官网产品页未提及免费，xxkj.i3done.com 打开 502） | 产品页 `[已读原文]`；价格 `[仅搜索摘要·第三方]` |

### 3.4 切片软件

- Bambu Studio（拓竹官方）、OrcaSlicer（社区分叉）、Cura（UltiMaker）为当前主流 `[凭记忆未核实·官网 bambulab.com / github.com/SoftFever/OrcaSlicer / ultimaker.com/software]`。
- **云端/账号依赖与隐私**：拓竹 2025-01 固件引入 "Authorization Control System"，第三方工具需经 Bambu Connect 通信，引发社区反弹（云依赖、LAN 模式限制、摄像头隐私）：
  - 官方公告 https://blog.bambulab.com/firmware-update-introducing-new-authorization-control-system-2 `[仅搜索摘要]`
  - 拓竹回应称 Live View 走 **P2P 而非云服务器** https://3dprintingindustry.com/news/bambu-lab-responds-to-backlash-over-new-firmware-update-235771 `[仅搜索摘要]`
  - Jeff Geerling 2026 批评文 https://www.jeffgeerling.com/blog/2026/bambu-lab-abusing-open-source-social-contract `[仅搜索摘要]`
  - 家庭场景含义：摄像头画面、打印记录默认经厂商云，产品化时必须考虑"局域网模式/隐私开关/未成年人画面"。

### 3.5 课堂/家庭的操作现实

- 教师侧障碍（来自 14 位先行教师调查、CITE Journal 研究、Robocamp 等）：**备课/打印排队时间、失败打印、教师认为"打印本身无教学价值"、技术故障、学习曲线陡**：
  - https://weareprintlab.com/blog/the-challenges-of-3d-printing-in-education `[仅搜索摘要]`
  - Maloy et al., CITE Journal（历史课 3D 建模打印，106+ 被引；指出打印因设计错误或机器故障而失败）https://citejournal.org/volume-17/issue-2-17/social-studies/3d-modeling-and-printing-in-historysocial-studies-classrooms-initial-lessons-and-insights `[仅搜索摘要]`
  - STEL 2021（中学打印站经验：许多教师不认同 3D 打印的价值）https://stel.pubpub.org/pub/01-02-eldebeky-2021 `[仅搜索摘要]`
  - Edutopia"Year One With a 3D Printer: 17 Tips" https://www.edutopia.org/blog/year-one-with-3d-printer-vicki-davis `[仅搜索摘要]`
  - Robocamp（课堂 3D 打印的迷思与现实：备课时间/失败/热情衰减）https://www.robocamp.eu/en/blog/3d-printing-in-school `[仅搜索摘要]`
- 时间量级：一个 10–30g 的小教具在 0.2mm 层高下典型打印 40–90 分钟，一节 40–60 分钟课**不可能"当堂打完"**——通行做法是"课上设计、课后/隔天取件"。此段为**调研员经验估算 [凭记忆未核实]**，正式文档引用前请实测或找来源。
- 多机教室配置：调研未获系统性来源；国内采购公告见"63 套"（大学）与"数台/教室"（中小学）两个量级（见 §6.1）。

### 3.6 两档预算估算（人民币，调研员自算，非报价）

> 依据 §3.1–3.3 已核实/搜索摘要价格 + 经验假设（标注★的为假设）。为"估算"，不构成采购依据。

**档 A：家庭入门（1 名小学生 + 家长）**
| 项 | 估 | 说明 |
|---|---|---|
| 打印机 | 750–2,800 | A1 mini 国补后 ~750（已核）～ A1 mini 多色套装 ~2,800（搜索摘要） |
| 耗材首年 | 300–800★ | PLA 3D One/Tinkercad 教学+打印失败损耗，按 3–8 卷×(50–100 元/卷)★，单价未核实 |
| 软件 | 0 | Tinkercad 免费（需网络）/ 3D One 家庭版（免费说法待核） |
| 配件（罩、工具、垫） | 100–300★ | 京东页可见防尘罩/脚垫类商品存在 [已读原文·仅商品名] |
| **合计** | **约 1,200–3,900 元** | |

**档 B：学校一间 30 人教室（创客/科学教室）**
| 项 | 估 | 说明 |
|---|---|---|
| FDM 打印机 6–8 台（封闭式为佳） | 8,000–24,000 | 6×A1 mini（~7,800）至 8×K1C/封闭机★ |
| 电脑 | 0–30,000★ | 复用机房为 0；新配 30 台为上限 |
| 软件/平台 | 0–6,000 | Tinkercad 免费；3D One 教育授权数百元/档（第三方报价）或谈判价 |
| 通风/围罩/烟净化 | 2,000–10,000★ | 开放框架机需集中通风；参考 UL 2904 意义 |
| 耗材年费 | 3,000–8,000★ | 6–8 台×年 3–5 卷×50–100 元★ |
| 教师培训/课程包 | 10,000–30,000★ | 参照国内厂商课程服务模式（§6.2） |
| **合计** | **约 3–10 万元** | 对照实拍：西外 STEAM 设备中标 **1.8148 万**（小规模）[仅搜索摘要]；黄冈职院 3D 打印创新中心 **355 万**（大学级）[仅搜索摘要] |

---

## 4. AI × 3D 打印 / 制作的结合点（2024–2026 现状）

### 4.1 文本生成 CAD（text-to-CAD）

| 产品/研究 | 现状 | 来源与核实 |
|---|---|---|
| **Zoo**（原 KittyCAD）Text-to-CAD | 已商用：文本→可编辑 STEP；API 免费额度约 20 分钟/月，**$0.0083/秒（≈$0.50/分钟）**，Pro $99/月 | https://zoo.dev/zoo-pricing ；计费公告 https://zoo.dev/blog/turning-on-billing-for-text-to-cad `[均仅搜索摘要]` |
| **Autodesk Project Bernini** | 2024-05 公开的**研究原型**：文本/图像/体素/点云→功能 3D 形状，多候选；非商品 | https://www.research.autodesk.com/projects/project-bernini ；https://adsknews.autodesk.com/en/news/research-project-bernini `[仅搜索摘要]` |
| **Text2CAD**（Khan et al., **NeurIPS 2024 Spotlight**） | 学术 SOTA：新手→专家级文本提示生成**参数化 CAD 序列**（基于 DeepCAD 数据） | https://arxiv.org/abs/2409.17106 ；代码 https://github.com/SadilKhan/Text2CAD `[均仅搜索摘要]` |
| **Text-to-CadQuery**（2025, IEEE T-ASE 接收） | 预训练 LLM 直接生成 CadQuery Python 代码，跳过中间表示 | https://arxiv.org/html/2505.06507v1 ；https://github.com/Text-to-CadQuery/Text-to-CadQuery `[仅搜索摘要]` |
| 线索"CADmium" | **与 Text2CAD 不是同一论文**——线索混淆；CADmium 为另一参数化 CAD 项目，本轮未核实其与 Text2CAD 的关系 → 未核实 | — |
| Adam CAD | 本轮未核实 | — |
| 成熟度结论 | 文本→"可打印且尺寸正确的功能件"仍是**早期**；演示级成功率高，工程级（公差/装配）不可靠 | 综合 Zoo 计费、Bernini"研究项目"定位、Text2CAD 学术指标 `[调研员判断]` |

### 4.2 LLM 生成参数化建模代码（OpenSCAD / CadQuery / Build123d）

- 这是当前**研究最活跃、与教学最契合**的切入点（代码可读、可教、可改参数）：
  - 《Generating CAD Code with Vision-Language Models for 3D Designs》arXiv 2024：https://arxiv.org/html/2410.05340v1 `[仅搜索摘要]`
  - Text-to-CadQuery（同上）
  - 《LLM-based 3D Model Generation of MHE for OpenSCAD》*Procedia Computer Science*（2026）：训练 LLM 生成可复用参数化 OpenSCAD 模型 https://www.sciencedirect.com/science/article/pii/S1877050926000773 `[仅搜索摘要]`
  - 工程实践对比（LLaMA 3.1 / GPT-4 / Claude 3.5 生成 OpenSCAD→STL 原型）：https://www.zenml.io/llmops-database/llm-powered-3d-model-generation-for-3d-printing `[仅搜索摘要]`
  - TalkCAD（LLM agent 写 OpenSCAD→渲染→校验尺寸→自修复）：https://github.com/outerreaches/talkcad `[仅搜索摘要]`
- 教学含义：**"AI 写参数代码 + 学生改参数 + 打印验证"**可把 AI 定位在"教练/脚手架"而非"代做"——这是调研员判断，建议作为产品核心循环假说进入 MVP 验证。

### 4.3 AI 打印失败检测与远程监控

- **Obico**（开源，前身 Spaghetti Detective）：网络摄像头帧分析检测 spaghetti/离板/层错/堵料；可本地跑在树莓派 | https://www.obico.io/failure-detection.html ；原理 https://www.obico.io/blog/how-obico-ai-failure-detection-works `[均仅搜索摘要]`
- 线索"Obi 1.5B 模型"**未证实**（搜索无此官方发布）→ 未核实。
- Bambu/Creality 机内 AI 检测：社区对比文存在（Obico 博客对比 Obico/Bambu/Creality/OctoEverywhere）https://www.obico.io/blog/best-3d-printer-failure-detection `[仅搜索摘要]`；两家第一性（first-party）功能清单未逐条核实。
- 摄像头隐私：见 §3.4（2025-01 拓竹授权事件、P2P 回应、GitHub #529 讨论 https://github.com/bambulab/BambuStudio/issues/529 `[仅搜索摘要]`）。

### 4.4 LLM agent 控制打印工作流（MCP / 开放 API）

- **OctoEverywhere MCP Server**（自称第一个 3D 打印云 AI MCP）：支持 OctoPrint/Klipper/**Moonraker**/Mainsail/Fluidd/Bambu；向 AI 提供打印机状态、摄像头快照、开始/取消打印 | https://blog.octoeverywhere.com/mcp-server-for-3d-printing ；https://glama.ai/mcp/servers/OctoEverywhere/mcp `[仅搜索摘要]`
- **DMontgomery40/mcp-3D-printer-server**（开源）：Claude 等 agent ↔ OctoPrint/Klipper/Moonraker/Mainsail/Fluidd/PrusaLink；状态查询、上传、开始/取消、**STL/3MF/STEP 处理** | https://github.com/DMontgomery40/mcp-3D-printer-server `[仅搜索摘要]`
- OctoPrint/Klipper 本身开放 REST API（社区集成基础）[凭记忆未核实]；Home Assistant 侧有 moonraker-home-assistant 集成 https://github.com/marcolivierarsenault/moonraker-home-assistant `[仅搜索摘要]`
- 含义：**"孩子对 AI 助手说'帮我检查打印进度/把模型发到打印机'"在技术上已可行**（成熟度：早期可用，家庭安全兜底需自建）。

### 4.5 多模态"拍照识别作品并给反馈"

- **Zhao et al. 2026（ACM）**：LLM 多模态实时反馈系统——**学习增益与教师反馈等效、学生感知更好**（Stanford SCALE 仓库收录）| https://dl.acm.org/doi/10.1145/3785022.3785124 `[仅搜索摘要]`
- **Küchemann et al. 2025（PMC）**：多模态基础模型在教育中的机会，含**实验操作中的错误检测** | https://pmc.ncbi.nlm.nih.gov/articles/PMC11861286 `[仅搜索摘要]`
- GPT-4V 对课堂视觉数据（作品照片）的问答研究：https://arxiv.org/html/2405.07163v1 `[仅搜索摘要]`
- 结论：技术可行性有研究支持，但"对**实体打印作品**给教学性反馈"的专门研究仍少 → 研究阶段偏早期可用。

### 4.6 AI 生成课件/任务单/量表

- 本轮未做专门检索（属另一专题）。MakerEd "Beyond Rubrics" 工具包（§1.5）可作为"嵌入式评价"的现成工具；AI 生成部分标 [未核实]。

### 4.7 "设计—打印—测试—迭代"工程循环 PBL 案例

- 青岛黄岛区第五中学"榫卯结构与 3D 打印"项目式教学案例（含教学流程）：https://www.bilibili.com/video/BV1CV411Y7Q3 `[仅搜索摘要]`
- 北京朝阳区实验小学：2014 年引入 3D 打印机开综合实践课，学生设计打印**鲁班锁（榫卯）获国家专利**（2017 报道）| https://edu.sina.cn/zxx/zxxzx/2017-09-13/detail-ifykuffc5646785.d.html `[仅搜索摘要]`
- 高校×中小学跨学科：Frontiers in Education 2026（几何+化学整合 STEM 模块，师范生课程）https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1719764/full `[仅搜索摘要]`
- Maloy et al.（CITE Journal，历史/社会科课堂的 3D 建模打印迭代）见 §3.5。

---

## 5. 跨学科项目案例清单

> 每条尽量给：来源、适用年龄、学科、时长。时长多为来源缺失项 → 标"—"。

| 学科 | 案例 | 年龄 | 时长 | 来源与核实 |
|---|---|---|---|---|
| 数学（证明/可视化） | 《Illustrating Mathematics using 3D Printers》（arXiv） | 大学/高中 | — | https://arxiv.org/html/1306.5599v1 `[仅搜索摘要]` |
| 数学（GeoGebra→打印） | JKU Linz 数学教学（Prusa 官方博客） | 高中/大学 | — | https://blog.prusa3d.com/teaching-mathematics-redefined-with-3d-printing-at-jku-linz_123196 `[仅搜索摘要]` |
| 数学（几何/体积/截面） | 《Expanding Geometry Understanding with 3D Printing》 | 初中 | — | https://www.researchgate.net/publication/301799066 `[仅搜索摘要]` |
| 数学（家庭） | Mike's Math Page：三角/几何/代数打印项目（家长带娃实践，含家庭场景样本） | 小学-初中 | 每次约 1-2 小时 | https://mikesmathpage.wordpress.com/tag/3d-printing `[仅搜索摘要]` |
| 化学（分子模型） | Ultimaker：数学×化学教师协作打印分子 | 高中 | — | https://ultimaker.com/learn/a-unique-3d-printing-collaboration-between-mathematics-and-chemistry-faculty `[仅搜索摘要]` |
| 化学+数学 | Frontiers 2026 整合模块（师范） | 大学师范 | 模块制 | §4.7 同 URL `[仅搜索摘要]` |
| 生物/医学 | 解剖结构 3D 打印元分析（+11%） | 医学教育 | — | https://pmc.ncbi.nlm.nih.gov/articles/PMC9583986 `[仅搜索摘要]` |
| 地理（等高线地形） | **本轮未找到直接来源**（搜索明示无 contour 结果）→ 建议引用"tactile maps"侧证据 | — | — | 进 §9 |
| 历史/人文（榫卯/鲁班锁） | 朝阳区实验小学鲁班锁获专利；青岛五中 PBL 案例 | 小学/高中 | 课例 | §4.7 两条 URL `[仅搜索摘要]` |
| 文物复刻 | "三维扫描→数字复原→光固化打印"流程报道（2025） | 中学拓展 | — | http://wap.jcgov.gov.cn/dtxx/sxyw/202511/t20251121_2288395.shtml `[仅搜索摘要]`；高校案例（古代家具榫卯）https://zhuanlan.zhihu.com/p/371061730 `[仅搜索摘要]` |
| 特教/无障碍（假手） | **e-NABLE**（enablingthefuture.org）：志愿者网络 9 年 3D 打印数万只手/臂；官方**教育课程材料**（学生原型上肢假肢挑战） | 小学 3-4 年级可装配（实例）→ 大学工程 | 数周项目 | 官网 http://enablingthefuture.org ；课程 https://enablingthefuture.org/e-nable-curriculum-materials ；小学实例（Peck Elementary，3/4 年级装 50 套）https://shop3duniverse.com/blogs/digital-fabrication-in-education/making-3d-printed-e-nable-hands-with-peck-elementary-school ；ASEE 论文 https://peer.asee.org/an-undergraduate-engineering-service-learning-project-involving-3d-printed-prosthetic-hands-for-children.pdf `[均仅搜索摘要]` |
| 特教（盲文/触觉地图） | Rutgers 盲文地图；CHI 2024 盲文朝向可读性；Touch Mapper（地址→触觉地图） | 全年龄 | — | https://www.rutgers.edu/news/braille-maps-blind-and-visually-impaired-created-3-d-printing-technology-rutgers ；https://dl.acm.org/doi/10.1145/3613904.3642719 ；https://www.pathstoliteracy.org/a-beginners-guide-to-3d-printing-for-tsvis `[均仅搜索摘要]` |
| 艺术/音乐/语言/家庭实用 | **本轮未专项检索**，无来源 → 进 §9 | — | — | — |

**其他"动手"媒介与 AI 结合点（快查表）**

| 媒介 | 年龄（核实情况） | AI 结合点 | 核实 |
|---|---|---|---|
| micro:bit | 官网无明确年龄页 `[已读原文·无年龄]`；"8+"为流传口径 [凭记忆未核实] | + Teachable Machine/ML for Kids 做"分类器控制硬件" | — |
| LEGO SPIKE Essential | Grades 1–5 `[已读原文]`（退役产品页） | SPIKE+AI 课未核实 | 官网 URL 见 §1.7 |
| Makeblock mBot2 | 8+（媒体/测评口径）| 慧课堂：图形化→代码编程过渡；童芯派百元级 AI 编程硬件 | https://m.guokr.com/article/458067 ；https://cloud.tencent.com/developer/news/684910 `[仅搜索摘要]` |
| Teachable Machine | 全年龄、免费、无账号 | 图像/声音/姿态三类模型，导出 TF.js | §1.7 `[仅搜索摘要]` |
| Machine Learning for Kids | 中小学（官网正文未取到） | Scratch 集成、文本/图像/数字分类 | §1.7 `[仅搜索摘要]` |
| HuskyLens / 边缘 AI 套件 | 未检索 | 视觉传感器接入 Arduino/micro:bit | `[凭记忆未核实]` |
| xTool 激光切割 | 小学不建议 | 3D One Cut 输出激光切割文件（官网 [已读原文]） | §2.4/§3.2 |
| 纸艺/木工/烹饪/种植 | 未专项检索 | AI 生成任务单（证据缺） | — |

---

## 6. 中国供应链与课程生态

### 6.1 政府采购/招标（价格区间信号）

| 项目 | 金额/内容 | 核实 |
|---|---|---|
| 西安外国语大学 STEAM 创客教育实验设备 | 中标 **1.8148 万元**（含 K2 Plus Combo 等 3D 打印机） | `[仅搜索摘要·陕西省政府采购网，未获直链]` |
| 黄冈职业技术学院 3D 打印创新中心 | 中标 **355 万元** | `[仅搜索摘要]` |
| 南京理工大学江阴校区 | 63 套 3D 打印设备 | `[仅搜索摘要]` |
| 理县中小学创客教室建设 | 含创想 GS-01 高速 3D 打印机 | `[仅搜索摘要·搜狐转载]` |
| 中国科学院大学"金属 3D 打印机等设备采购"中标公示 | ccgp 正式公告直链（大学级，供口径参照） | http://www.ccgp.gov.cn/cggg/zygg/zbgg/202401/t20240118_21447048.htm `[仅搜索摘要]` |
| 多所小学询价/招标（凤凰河、清溪路、黄陂区实验小学等：含 3D 打印机+PLA 1.75mm≥0.95kg 耗材条款） | 金额未获 | `[仅搜索摘要]`；**说明 ccgp 站内收录对搜索引擎有限制，直链稀缺** |

### 6.2 主要供应商与商业模式

| 公司 | 要点 | 核实 |
|---|---|---|
| 中望软件（3D One） | 8~18 岁；四产品线（One/Plus/Cut/AI）；积木+Python 双编程；输出直连 3D 打印/激光/CNC；社区 xxkj.i3done.com（打开 502） | 产品页 `[已读原文]`；其余 `[仅搜索摘要]` |
| 寓乐湾（北京寓乐世界，2013 成立） | 2B+2C：公立校 STEAM 教室+装备+课程；视频课平台称服务 3000+ 校；C+轮 2019-05 数千万（投 AI 教育）；估值近 10 亿（C 轮）；投资方含新东方、中文在线；与北师大合作测评系统、与培生合作 AI 课程 | `[仅搜索摘要·本轮结果块未附直链，引用前需补链]` |
| 柴火创客空间（chaihuo.org） | 官网确认业务：空间服务/社区/教育（TinkerGen）/IoT 项目；面向教育者的 "M0 for Educators" 工作坊；AI 硬件实战课、XIAO ESP32 机器视觉工作坊；"教育服务约 1000 校/20 万人次"说法出自搜索摘要 | 官网 `[已读原文]`；数字 `[仅搜索摘要]` |
| Makeblock 童心制物 | 学校/教培/家庭三场景；软硬一体 STEAM；慧课堂（图形化→代码）；童芯派（百元级 AI 硬件） | 果壳/腾讯云 `[仅搜索摘要]` |
| 拓竹/创想 | 见 §2.4 | — |

### 6.3 教育部竞赛白名单（2025–2028）[已读原文]

- 《教育部办公厅关于公布2025—2028学年面向中小学生的全国性竞赛活动的通知》（**教监管厅函〔2025〕7号**，2025-10-22 印发/10-29 公布）：确定"全国青少年人工智能创新挑战赛"等 **47 项**竞赛；每学年不超过 1 次、累计不超 3 次；**竞赛结果不得作为招生入学依据和高考加分** | 通知原文：http://www.moe.gov.cn/srcsite/A29/202510/t20251029_1418393.html `[已读原文]`；新闻稿：http://www.moe.gov.cn/jyb_xwfb/gzdt_gzdt/s5987/202510/t20251029_1418395.html `[仅搜索摘要]`
- 与 3D 打印/发明/AI 相关的赛项（名单明细在附件，未逐条打开 → `[仅搜索摘要]`）：全国青少年人工智能创新挑战赛（中国少年儿童发展服务中心）；世界机器人大会青少年机器人设计与信息素养大赛（含 MakeX 等）；全国中小学信息技术创新与实践大赛（中国人工智能学会，含创客/3D 创意设计类）；全国青少年无人机大赛；全国青少年信息素养大赛。
- 政策细节归"政策专题"，此处仅列名称与主办方线索。

### 6.4 "科学教育加法"政策下的需求信号 [已读原文]

《教育部等十八部门关于加强新时代中小学科学教育工作的意见》（教监管〔2023〕2号，2023-05-17，十八部门联合）原文关键条款（供直接引用）：
- "在教育'双减'中做好科学教育加法"；"强化**做中学、用中学、创中学**"（§2 工作原则）
- "落实科学及相关学科教学装备配置标准，**加强实验室建设**。探索利用**人工智能、虚拟现实**等技术手段改进和强化实验教学"（第 5 条）
- "落实**跨学科主题学习原则上应不少于 10%** 的教学要求"；校领导/专家任科学副校长；至少 1 名科技辅导员、至少结对 1 所科普机构（第 6 条）
- **课后服务**将科学教育作为"最基本的、必备的项目"，开展"科普讲座、科学实验、科技创作、**创客活动**、观测研究"（第 7 条）
- "**实施家庭科学教育，促进家校社协同育人**"：家庭科普公开课、"家门口"科学教育阵地（第 19 条）——**与委托方"家庭场景"直接相关**
- 原文 URL：http://www.moe.gov.cn/srcsite/A29/202305/t20230529_1061838.html `[已读原文]`
- 地方落实（广州创新实验室指引、成都复合型实验空间、苏州科学探究实验室全覆盖等）`[仅搜索摘要]`。

---

## 7. 表 (a)：教学法 × 年龄段 × 证据强度

| 教学法/框架 | 典型年龄 | 证据强度（本轮评估） | 关键证据 | 风险/缺口 |
|---|---|---|---|---|
| 3D 打印融入 STEM 教学（一般） | 小学高年级-高中 | **中**（元分析 g=0.759，但样本与结局偏态度/短期） | Lee 2023 `[仅搜索摘要]` | 长期学业成绩证据薄弱 |
| 3D 打印具象化助学科理解（分子/解剖/几何） | 初中-大学 | **中**（解剖 meta +11%；数学 scoping） | Salazar 2022；Ng 2022 `[仅搜索摘要]` | 多为高教样本，K-12 外推需谨慎 |
| Maker-centered learning（AbD 三能力+思维常规） | K-12 全段 | **中低**（框架成熟、工具成熟；因果证据少；有 meta 但未读到效应量） | PZ 页 `[已读原文]`；Lu meta `[仅搜索摘要]` | 评价依赖教师文档化能力 |
| 嵌入式评价（Beyond Rubrics 工具包） | K-12（课后为主） | 低-中（有试点研究） | Boise State 2024 `[仅搜索摘要]` | 规模化证据缺 |
| 黄金标准 PBL + 3D 打印 | 3 年级-高中 | **中低**（PBL 本身证据好，但 PBL×3DP 组合证据少） | PBLWorks `[仅搜索摘要]`；Lin 2018 `[仅搜索摘要]` | 教师备课负担大 |
| 教育机器人（mBot/SPIKE 等） | 6-14 | **中**（态度效应强、知识效应弱） | Wang 2023 `[仅搜索摘要]` | "竞赛化"倾向 |
| 创造性学习螺旋（Resnick） | 全年龄（家庭友好） | 框架性（无独立效应量） | Resnick `[仅搜索摘要]` | 需与其他法组合 |
| EiE 5 步 EDP | K-5（PreK-8） | 中（美国大量课堂使用，第三方 RCT 未核） | `[仅搜索摘要]` | 中文本土化材料缺 |
| "打印即学习"（打印现成模型） | — | **弱/否定倾向**——社区共识与 Blikstein 立场是"过程重于产品" | EdSurge 访谈 `[仅搜索摘要]`；准确论文出处 `[未核实]` | 最常见误区 |

## 8. 表 (b)：AI 结合点 → 成熟度 → 学习价值 → 风险 → 来源

| AI 结合点 | 成熟度 | 对学习的价值（证据） | 风险 | 来源（核实级别） |
|---|---|---|---|---|
| LLM 生成参数化代码（OpenSCAD/CadQuery） | **早期可用**（开源+研究活跃） | 学生读改参数=可检错的"脚手架"；代码可教学（判断，需实证） | AI 代做→跳过空间思维训练；代码错误需教师兜底 | arXiv 2410.05340；arXiv 2505.06507；Procedia 2026 `[仅搜索摘要]` |
| 商用 text-to-CAD（Zoo/Adam 等） | **已可用但贵/工程性弱** | 低龄段价值存疑（STEP 不可视化编辑） | 成本 $0.5/分钟；输出常需修 | zoo.dev `[仅搜索摘要]` |
| 基础模型文生 3D（Bernini） | **研究阶段** | 演示/灵感 | 几何非精确，不可直接打印功能件 | research.autodesk.com `[仅搜索摘要]` |
| 学术 text-to-parametric-CAD（Text2CAD） | **研究阶段** | 未来教学工具潜力 | 数据集域窄（DeepCAD） | arXiv 2409.17106 `[仅搜索摘要]` |
| 打印失败检测（Obico/厂商） | **已可用** | 减少"失败挫败感"，支持课堂排队管理 | 摄像头隐私；检测召回率有限 | obico.io `[仅搜索摘要]` |
| MCP/agent 控打印机 | **早期可用**（2025 起有现成 MCP） | 家庭"AI 助教"工作流可行 | 安全（agent 误操作热端）、账号/云依赖 | OctoEverywhere MCP；DMontgomery40 `[仅搜索摘要]` |
| 多模态"拍照给反馈" | **早期可用→研究阶段**（通用反馈已有 RCT 级证据；实体作品反馈证据少） | 反馈等效于教师（Zhao 2026）+实验错误检测（Küchemann 2025） | 误评；过度依赖；数据合规（未成年人图像） | ACM/PMC/arXiv 2405.07163 `[仅搜索摘要]` |
| AI 生成课件/任务单/量表 | 未专项检索 | — | — | `[未核实]` |

## 9. 「现实差异」：宣传的 3D 打印课堂 vs 实际教室/家庭

1. **时间错配**：一节 40–60 分钟课只够"设计/切片"，打印要课后进行（小件 40–90 分钟，估算 `[凭记忆未核实]`）；打印排队、多班共享 1–3 台机器时，作品"隔天甚至隔周才能拿到"，迭代感被拉断（CITE Journal、STEL、Robocamp 均述及排队/时间障碍 `[仅搜索摘要]`）。
2. **故障与失败**：打印失败是常态（设计错误+机器故障，CITE Journal `[仅搜索摘要]`）；首年使用者需靠"17 条技巧"类经验帖学习管理（Edutopia `[仅搜索摘要]`）。失败可以是教学法资产（迭代学习），但前提是教师有时间引导。
3. **教师技能与认知**：部分教师不认为 3D 打印有教学价值（STEL 2021 引 Cano 2015 `[仅搜索摘要]`）；NIOSH 2025 发现 11 所学校的健康安全实践普遍有改进空间（通风/控制措施不足）`[已读原文]`。
4. **"打印即学习"误区**：拿现成模型打印≠学习；Blikstein 立场是过程而非产品（EdSurge `[仅搜索摘要]`）；AbD 框架把"学习"定义在 looking closely/exploring complexity/finding opportunity 的过程能力上 `[已读原文]`。宣传图中"每生一台打印机、当堂成品"与现实的机器/课时比相差一个数量级（对照 §3.6 学校配置与 §6.1 采购量级）。
5. **安全合规落差**：开放框架机器放在普通教室、无通风设计的现象普遍（NIOSH 2025 `[已读原文]`）；UL 2904/GREENGUARD 认证产品在国内学校采购中几乎不作为硬指标（本轮采购公告未见提及 `[仅搜索摘要]`）；树脂打印进入校园的毒性/危废问题（MatterHackers/Formlabs `[仅搜索摘要]`）在家庭场景同样成立。
6. **软件主权/网络**：Tinkercad 在国内访问不稳（3dzyk 论坛 `[仅搜索摘要]`），国产替代（3D One）承担兼容与信创角色（官网 `[已读原文]`）；拓竹 2025 固件授权事件说明"云依赖"是家庭产品的真实产品风险（`[仅搜索摘要]`）。

## 10. 未核实 / 没找到清单（正式文档禁引或需补核）

**文献/线索类**
1. "Ford & Minshall 2019《Inviting Strategic Thinking…Taxonomy of 3D Printing Pedagogies》"——**证伪**（应为《Invited review article: Where and how…》；"5 类教学法"出处未找到）。
2. Blikstein "打印现成模型学不到东西"的准确论文（疑为 FabLearn 2013 "Sirens' Song" 类论文）——未核实。
3. Zhang et al. 2017（UFP 排放）具体篇目——未核实；Steinle 年份线索为 2013——**证伪**（实为 2016）。
4. Text2CAD 与 "CADmium" 的关联——证伪（非同一论文/未证关系）。
5. Adam CAD、Obico "Obi 1.5B"——未核实。
6. IB 设计循环、PLTW 官方表述、NASA 官方 EDP 页面——本轮未打开官方页。

**价格类（2026-12-14）**
7. PLA 耗材 1kg 具体单价（京东/淘宝）——未核实（搜索限流+动态页无价）。
8. 创想 K1C 现价——未核实；Anycubic Kobra 3 / Photon 系列精确价——仅搜索摘要无直链。
9. xTool 教育入门款（S1 教育版）价格——未检索到。
10. 拓竹 P1S 现价——本轮未获（京东页无 P1S 条目）；A1/A1C 具体数字——京东动态页无价。
11. 先临三维"教育版"专属价——未检索到（只有淘宝区间）。
12. 中望 3D One"家庭版免费"——仅搜索摘要（第三方），官网产品页未提及；i3done 平台站 502。

**中国标准类**
13. 中小学创客教室/3D 打印教室的国家或行业标准**编号与名称**——未核实（线索：JY/T 装备配置标准体系、教育装备行业协会团体标准、GB 50099-2011 为校舍设计通规）；需上 ttbz.org.cn / std.samr.gov.gov / ceeia.cn 精确检索。

**案例类**
14. 地理（等高线地形）、物理专项（齿轮比/桥梁承重）、艺术、音乐、语言识字教具的家庭/课堂案例来源——本轮没找到（未专项检索或无直接结果）。
15. 寓乐湾详细数据（3000 校、融资）——搜索摘要无直链，引用前必须补官方/权威媒体链接。
16. micro:bit 官方年龄口径——官网首页无；"8+"未核实。
17. maker-centered learning 元分析（Lu, JSTOR）的效应量数字——未读到原文。
18. 中小学 3D 打印采购的 ccgp 直链——仅大学级一条；小学级公告未获直链。
19. "一次打印 20 分钟小模型"等课堂时间量化数据——无来源（估算已标注）。
