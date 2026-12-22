# 31 · 像 WeduBoard 这样的开源项目：教师白板、AI 出题与组卷，各有哪些 Top 10

> 调研日：2026-12-21 至 12-22。星数、fork 数、建仓月份、许可证由主笔用 GitHub 仓库 API 逐一复核（入围 129 个，复核 128 个）；各项目的功能来自主笔读的 128 份 README（其中 1 个仓库没有 README），28 个关键项目的功能行逐条读过。WeduBoard 另读了它的规划文档、三份设计文档、安全与许可说明、官网，以及 `server/src/figure/expr.ts` 的开头。没有安装、没有运行任何项目，导出效果都没有实测。
> 证据标注：`✔` 主笔亲自读到；`○` 只见仓库描述、搜索摘要或转述；`?` 未核实或没找到。
> 相关：[30 文档](./30-socratic-scaffold-skills-open-source-top-20.md)（"不给答案"的 AI 导师，其中 Lynote 和 whiteboard-ai-tutor 是同一个团队）、[01 文档](./01-github-top-repos.md)（DeepTutor 等大型学习平台）、[21 文档](./21-openmaic-with-openbmb-local-models.md)（OpenMAIC）、[08 文档](./08-china-context.md)（中国的边界）、[调研脚本](./playbook/README.md)、[原始数据](./data/teacher-whiteboard-exam-tools/README.md)

## 1. 结论先行

1. **定位完全一样的开源项目没有。** 两轮 152 组 GitHub 搜索、去重后 2,093 个候选仓库里，没有第二个"在白板上圈板书 → AI 出题 → 组卷导出"的项目。网页搜索给出的结论相同 ✔○。
2. **相似的项目分三簇，各排一个榜。** 出题组卷这一半（§4）是 10 个给老师或家长用的 AI 工具，星数最高的是小马错题本（893 星，家长端）和教师班主任工作台（614 星）。白板这一半（§6）是 10 个课堂白板和屏幕批注工具，都不带 AI，最大的是 OpenBoard（3,143 星），面向国内一体机的是智绘教 Inkeys（1,251 星）和 Ink Canvas 一族。AI 在白板上讲课（§7）面向学生，最大的是伴学空间（1,031 星）和 whiteboard-ai-tutor（642 星）✔。
3. **五项能力全有的只有 SmartKBS（138 星），但它是整校部署的教学平台**，课程、作业、考试、学情都在里面，不是个人备课工具 ✔。
4. **出题组卷这一半最挤。** 主榜 10 个里 8 个是 2026 年建的，做法大同小异：导入试卷或拍照 → AI 识别 → 老师审校 → 题库 → 组卷 → 导出 Word 或 PDF。WeduBoard 的不同只在入口（白板圈选），后段和它们一样 ✔。
5. **许可差别很大。** WeduBoard 是 AGPL-3.0 加商业双许可。主榜里 MathBank、SmartKBS、ChalkLee 也是 AGPL；教师班主任工作台是自写的非商业许可，禁止任何商业使用；MathCyclus 和拣题没有许可证文件；宽松的只有小马错题本、知题、K12 题库工厂（都是 MIT）和 Exameow（Apache-2.0）✔。
6. **WeduBoard 的三处关键说法在源码和设计文档里对得上**：作图不让模型写代码（表达式解析器是自写的，不用 `eval`）；学生版走不含答案字段的渲染分支；白板引擎自研，规划文档里比较过 tldraw 和 Excalidraw。它的公开历史只有一天：2026-12-17 建仓，当天 17 次提交、9 个版本，到 12-21 是 260 星、64 个 fork ✔。
7. **想自己做一套类似的**（判断，§9）：白板底座选 MIT 许可的 Excalidraw、drawnix 或 quickdraw，不要选 tldraw（生产环境要 license key）；题库和组卷可以照 MathBank、拣题、ChalkLee 的做法。

## 2. 口径

| 项 | 说明 |
|---|---|
| 题目 | 和 [wy51ai/weduboard](https://github.com/wy51ai/weduboard) 相似的开源项目 |
| WeduBoard 的五项能力 | 白板书写；AI 出题（识图或按知识点）；题库；组卷与卷面排版导出；课堂展示 |
| 主榜入榜条件 | 给老师用（或老师能直接用）、带 AI、五项里重合三项以上，并且 README 对这几项有具体说明（一句话带过的不算）；按仓库星数排，同星数并列 |
| 另外两张榜 | 只做白板这一半的（§6）、AI 在白板上讲课的（§7），各按星数排，不受"重合三项"的限制 |
| 单列不排 | 通用白板引擎、在线课堂、备课与批改、不带 AI 的考试系统、学生端备考、白板加 AI 的非教学项目（§8） |
| 不参与 | 希沃白板等闭源产品；DeepTutor、OpenMAIC 等面向学生的大型学习平台（01、21、30 文档已评） |
| 星数 | 全部取自 2026-12-21 至 12-22 的仓库 API；建仓一栏只写年月 |
| 只读 | 没有安装、没有运行；功能都是读 README 得出的，识别准确率和导出效果没有实测 |
| 方法 | GitHub 搜索两轮共 152 组（第一轮 88、第二轮 64；其中文件名限定的 8 组、限定只搜 README 的 11 组），候选池去重后 2,093 个仓库 → 入围 129 个 → 仓库 API 复核 128 个（1 个仓名已失效）→ 128 份 README 出摘要（1 个仓库没有 README）、28 个关键项目的功能行逐条读 → 顺着一份面向中小学一体机的清单 awesome-iwb 对账，补进 8 个白板批注工具。查询原文和原始结果在 [data/teacher-whiteboard-exam-tools](./data/teacher-whiteboard-exam-tools/README.md) |

## 3. 对照的基准：WeduBoard 是什么

**定位**（README 标题与第一段）：写写画画就能出题的教师白板与教研工作台。老师在无限白板上写例题、画图或贴入题目截图，套索圈选，AI 读懂板书并流式生成可审核的题目草稿，一键保留为题卡 ✔。

**五项能力，以及 README 里对应的说法** ✔：

| 能力 | README 的说法 |
|---|---|
| 白板书写 | 自研无限白板引擎：压感笔锋、仅笔书写与防误触、套索、几何图形、文本与 KaTeX 公式、插图、多标签页、离线自动同步 |
| AI 出题 | 套索圈选 → 预览与涂抹遮挡 → AI 识别与画布核对 → 流式生成题卡 → 逐题审核、版本回退、继续出题（题目扩展树）；支持数理化：分步给分、单位与有效数字检查、化学方程式配平、K12 知识点目录 |
| 题库 | Word（含 OMML 公式）、PDF、Markdown、JSON、试卷图片批量导入，断点续读、指纹去重、一键回滚；力导向知识图谱 |
| 组卷与导出 | 全屏组卷工作台：题源树、大纲拖拽、A4/A3/B4/B5/8 开/16 开、单双栏、密封线、实时分页预览；导出学生版（不含答案）和教师版 PDF、整板 PNG |
| 课堂展示 | 投屏模式：隐藏编辑抽屉和未审核答案，已核对的题逐题揭示；桌面端支持双屏独立投屏窗口 |

**其他事实** ✔：

- **形态**：Web 版（Node.js 22.13 以上）加桌面版（Electrobun，macOS、Windows、Linux 安装包，支持应用内增量热更新）。本地优先，数据在服务端的 SQLite 文件里；默认只监听本机，README 不建议直接暴露到公网。
- **模型**：自己配 OpenAI 兼容的服务商（OpenAI、通义千问、DeepSeek、智谱、Kimi、豆包、Gemini、Claude、OpenRouter、本地 Ollama 或 LM Studio）；新手引导默认用 DeepSeek 的 `deepseek-flash`。没配模型时白板、题卡、投屏、组卷、导出都能离线用。API Key 在服务端加密存储，有 Token 用量统计。
- **作图**：模型只输出受约束的绘图描述 JSON，由本机渲染几何图形、函数图像、立体图、受力图、电路图。
- **许可**：AGPL-3.0 与商业许可双授权；闭源商用、教培机构闭源定制、闭源 SaaS 要买商业授权；贡献代码要先同意贡献者许可协议。
- **历史**：2026-12-17 建仓，当天发布 v0.2.0 到 v0.2.8 共 9 个版本，公开提交 17 次；12-21 复核时 260 星、64 个 fork、1 个未关闭的 issue、2 个未合并的 PR。仓库共 322 个文件。作者是个人开发者，README 末尾留的是个人账号和联系方式。

**三处关键说法的核对** ✔：

| README 的说法 | 主笔读到的 |
|---|---|
| 确定性 AI 作图，"不执行模型代码、白名单函数求值" | `server/src/figure/expr.ts` 开头的注释："自写的词法 + 递归下降解析 → AST → 求值。绝不使用 eval / new Function；只认白名单里的常量、函数与变量 x"。设计文档 `docs/AI-FIGURES.md` 列了备选方案"让模型写 JS / Canvas / SVG 代码"，理由是不采用 |
| 学生版"代码级隔离不含答案" | `docs/EXAM-PAPER.md`："学生版只渲染……不渲染答案、解析、校验警示……实现上学生版走不含答案字段的分支，而不是用样式隐藏" |
| "白板渲染与交互引擎为自研" | 规划文档 `PLAN.md` 比较了 tldraw SDK、Excalidraw、自研三种方案：tldraw 是"非标准开源许可"，Excalidraw 的手绘风格"与本产品气质不符"，所以自研；并把"里程碑 M1"定为引擎的止损点 |

**两点值得知道**：

- 规划文档里 MVP"明确不做"的清单包含"题库与组卷"，而 README 的 v0.2.8 已经有组卷工作台和题库批量导入。范围超出了当初的规划 ✔。
- 规划文档对 tldraw 许可的判断是对的。主笔读了 tldraw 的 `LICENSE.md`：允许在开发环境使用和修改；生产环境不能用，除非拿到试用或商业许可的 license key；不能单独分发；软件里有技术措施验证 license key 和水印，"可能收集并传输使用数据" ✔。

## 4. 主榜：和 WeduBoard 重合三项以上的教师端 AI 工具 Top 10

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 给谁用 | 和 WeduBoard 重合的部分 | 差别在哪 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 小马错题本（PonyNote） | [margrop/wrong-notebook](https://github.com/margrop/wrong-notebook) | 893 | 193 | 2026-12-21 | 2026-10 | MIT | 家长和学生；老师也能拿来组卷打印 | AI 识题、举一反三变式、真题库、按错题组卷打印 | 入口是拍照不是白板；没有投屏，没有数理化作图 ✔ |
| 2 | 教师班主任工作台 | [cyberdaddyleo/workstation-teacher](https://github.com/cyberdaddyleo/workstation-teacher) | 614 | 161 | 2026-12-10 | 2026-10 | NOASSERTION（自写的非商业许可协议） | 班主任兼任课老师 | AI 出题、出变式、题库、挑题组卷、打印试卷和答题卡、讲义分学生版教师版、班级大屏 | 一个 HTML 文件，数据存在浏览器里；没有白板；禁止任何商业使用 ✔ |
| 3 | MathBank | [JudgePeach/math-question-bank](https://github.com/JudgePeach/math-question-bank) | 490 | 129 | 2026-12-21 | 2026-06 | AGPL-3.0 | 中学数学老师 | 题库、A4 卷面调题序和留白、导出 PDF、Word、LaTeX、A3 答题卡、AI 拆题和选题 | 只做数学；AI 用来识别、解题和选题，不生成新题；没有白板和投屏 ✔ |
| 4 | MathCyclus（Lingxi Question Bank Assistant） | [JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant](https://github.com/JinLingxi/MathCyclus---Lingxi-Question-Bank-Assistant) | 167 | 38 | 2026-12-14 | 2022-05 | 无 | 高中数学老师和教研组 | LaTeX 题库、智能组卷、导出 LaTeX 试卷和 PDF 讲义、AI 辅助录入 | 题源是 LaTeX 文件；AI 只接阿里云百炼的 Qwen-VL-Plus；Streamlit 网页；没有许可证文件 ✔ |
| 5 | Exameow（过了喵） | [heshengtao/exameow](https://github.com/heshengtao/exameow) | 143 | 39 | 2026-11-14 | 2026-07 | Apache-2.0 | 学生为主，另有教师端在线考试 | AI 出题（十多种资料格式）、题库、模拟考自动组卷、导出 Word | 没有白板，没有卷面排版；偏刷题和在线考试 ✔ |
| 6 | SmartKBS | [youufis/SmartKBS](https://github.com/youufis/SmartKBS) | 138 | 51 | 2026-12-21 | 2026-05 | AGPL-3.0 | 中小学整校部署 | 协作白板、AI 出题与图片提取、题库、三种版式导出 Word、课堂抽问投屏、确定性配图 | 是整个学校的教学平台；README 以信息科技、通用技术为例 ✔ |
| 7 | 知题 | [oostart/ZhiTi](https://github.com/oostart/ZhiTi) | 93 | 26 | 2026-12-12 | 2026-11 | MIT | 中小学老师 | PDF 试卷导入、AI 识别与生成答案、题库、题目导出 PDF | 不出新题；导出的是可调顺序、标题和编号的 PDF，README 没有提答题空白、密封线这类卷面排版 ✔ |
| 8 | 拣题（TeacherDB） | [robbinpanda/TeacherDB](https://github.com/robbinpanda/TeacherDB) | 40 | 13 | 2026-12-13 | 2026-08 | 无 | 中小学老师（线上版先做上海高中数理化） | 整卷识题、可控变式、题库、A4 预览、导出 Word 和 PDF（Word 原生公式）、学生卷与解析答案分开下载、Token 成本统计 | 没有白板和投屏；要自己配模型；没有许可证文件 ✔ |
| 9 | ChalkLee | [seven0x16/chalklee](https://github.com/seven0x16/chalklee) | 12 | 3 | 2026-12-20 | 2026-11 | AGPL-3.0 | 老师 | 文件夹即题库、搜题组卷、教师版与学生版切换、A4 和 A3 排版、AI 按教材和"技能"出题改题、导出 PDF | 没有白板和投屏；11 月才建仓 ✔ |
| 10 | K12 题库工厂 | [mtvtopcom/k12-question-bank](https://github.com/mtvtopcom/k12-question-bank) | 12 | 5 | 2026-12-06 | 2026-11 | MIT | 小学和初中的语文、数学、英语老师 | 13 万道选择题、自带 Key 继续出题、按册抽题组卷 | 只有单选题；桌面软件只有 macOS；没有卷面排版和投屏 ✔ |

**读榜要点**：

- **星数最高的是家长端。** 小马错题本的 README 第一句是"拍下孩子做错的题"，没有面向老师的功能。它进主榜是因为"拍照识题 → 举一反三 → 组卷打印"这条链和 WeduBoard 的后半段一样，老师可以直接用 ✔。
- **教师端星数最高的是教师班主任工作台**，但它的主体是班级管理（课表、成绩、考勤、值日），出题组卷是其中一块。它的许可证写明"禁止任何形式的商业使用"，包括"用于营利机构的经营活动" ✔。
- **学科范围要看清。** MathBank 和 MathCyclus 只做中学数学；K12 题库工厂只有小学初中的语文、数学、英语单选题；拣题的线上版先做高中数理化；其余几个不限学科，或者 README 没有写学科限制。WeduBoard 的 README 写的是数学、物理、化学 ✔。
- **Word 导出分两档。** 拣题导出的是 Word 原生公式（OMML），双击还能编辑；WeduBoard 的 README 只写了导出 PDF 和 PNG，没有提 Word ✔。
- **星数与 fork 数之比都在 2–5 之间**（WeduBoard 是 4.1），看不出异常。但除 MathCyclus 和 SmartKBS 之外其中 7 个是 2026 年 7 月之后建的，最年轻的只有几周。
- **主榜第 11 名往后**（和 WeduBoard 重合不足三项，或不是给老师用的）见 §8.3、§8.5。

## 5. 功能对照：WeduBoard 和主榜

"有"表示 README 里写明了；"未见"表示主笔在 README 里没有找到；都没有实测。

| 项目 | 白板书写 | AI 出新题或变式 | 题库 | 组卷与卷面排版 | 学生版与教师版 | 课堂展示 | 模型从哪来 |
|---|---|---|---|---|---|---|---|
| WeduBoard | 有，自研 | 有，圈选板书 | 有，批量导入 | 有，多种纸张，导出 PDF | 有 | 有，投屏模式 | 自配，OpenAI 兼容 |
| 小马错题本 | 无 | 有，拍照识题、举一反三 | 有，错题本加真题库 | 有，按错题组卷打印 | 未见 | 无 | 可接 MiniMax 免费账号，或自配 |
| 教师班主任工作台 | 无 | 有，AI 出题、出变式 | 有 | 有，挑题组卷，导出 Word | 有，讲义和试卷都分 | 有，班级大屏、互动课件 | 设置里自配 |
| MathBank | 无 | 不出新题，只检索已有变式 | 有 | 有，A4 卷面，导出 PDF、Word、LaTeX | 有答题卡 | 无 | 自配；手动功能不用 Key |
| MathCyclus | 无 | 部分，AI 辅助录入和解答生成 | 有 | 有，导出 LaTeX 和 PDF | 未见 | 无 | 只接阿里云百炼 |
| Exameow | 无 | 有 | 有 | 部分，模拟考自动组卷，导出 Word | 未见 | 无，另有在线考试 | 自配 |
| SmartKBS | 有，协作白板 | 有，题库优先 | 有 | 有，三种版式导出 Word | 有，教师版 | 有，抽问放大投屏 | 通义、DeepSeek、本地 Ollama |
| 知题 | 无 | 不出新题，只识别和生成答案 | 有 | 部分，题目导出 PDF | 可选是否附答案 | 无 | 自配，或交给支持 MCP 的 agent |
| 拣题 | 无 | 有，整卷识题、可控变式 | 有 | 有，A4 预览，导出 Word 和 PDF | 有，学生卷与答案分开 | 无 | 自配 |
| ChalkLee | 无 | 有，按教材和技能出题、改题 | 有 | 有，A4 和 A3，导出 PDF | 有，一键切换 | 无 | 多家服务商和 Ollama |
| K12 题库工厂 | 无 | 有 | 有，13 万道 | 部分，按册抽题 | 未见 | 无 | 自带 Key |

一眼能看出的：**白板一栏只有 WeduBoard 和 SmartKBS 是"有"**；"课堂展示"一栏只有 WeduBoard、教师班主任工作台和 SmartKBS 是"有"。这两格就是 WeduBoard 在开源项目里的独特之处。

## 6. 白板这一半：课堂白板与屏幕批注 Top 10（都不带 AI 出题）

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 平台 | 是什么 |
|---|---|---|---|---|---|---|---|---|
| 1 | OpenBoard | [OpenBoard-org/OpenBoard](https://github.com/OpenBoard-org/OpenBoard) | 3,143 | 548 | 2026-12-09 | GPL-3.0 | Windows 10 以上、macOS 12 以上、Debian 12 | 为学校设计的跨平台课堂互动白板，源自 Open-Sankoré，当前稳定版 1.7.7 ✔ |
| 2 | gInk | [geovens/gInk](https://github.com/geovens/gInk) | 2,635 | 435 | 2025-02-11 | MIT | Windows | 老牌屏幕批注：点托盘图标或按热键就能在屏幕上画 ✔ |
| 3 | ppInk | [pubpub-zz/ppInk](https://github.com/pubpub-zz/ppInk) | 1,337 | 112 | 2026-11-07 | MIT | Windows | 从 gInk 派生，功能更多；README 置顶提醒 Windows 24H2 更新带来手写回归，附了修复脚本 ✔ |
| 4 | MarkerOn | [ifer47/markeron](https://github.com/ifer47/markeron) | 1,288 | 91 | 2026-12-21 | MIT | Windows、macOS | 约 3 MB 的屏幕批注工具，键盘优先，带屏幕缩放和窗口贴图，自称适合演示和教学 ✔ |
| 5 | 智绘教 Inkeys | [Alan-CRL/Inkeys](https://github.com/Alan-CRL/Inkeys) | 1,251 | 101 | 2026-12-21 | GPL-3.0 | Windows | 屏幕批注、自由白板、PPT 批注；对一体机大屏和触控单独优化 ✔ |
| 6 | Aboard | [lifeafter619/Aboard](https://github.com/lifeafter619/Aboard) | 554 | 23 | 2026-12-09 | MIT | 网页，可装成 PWA | 为国内初高中一体机设计的网页白板，带计时器、随机点名、计分板 ✔ |
| 7 | Ink Canvas | [WXRIW/Ink-Canvas](https://github.com/WXRIW/Ink-Canvas) | 382 | 70 | 2026-03-31 | GPL-3.0 | Windows | 对希沃一体机支持好的画板；awesome-iwb 清单里它的名字已被划掉，由下面的衍生版接续 ✔ |
| 8 | WBoard | [sining1989/WBoard](https://github.com/sining1989/WBoard) | 219 | 46 | 2021-09-09 | 无 | Windows | 面向学校交互式电子白板的白板教学软件，2021 年后没有更新 ✔ |
| 9 | ICC-CE | [InkCanvasForClass/community](https://github.com/InkCanvasForClass/community) | 190 | 48 | 2026-12-20 | GPL-3.0 | Windows | InkCanvasForClass 的社区版 ✔ |
| 10 | Ink Canvas Artistry | [InkCanvas/Ink-Canvas-Artistry](https://github.com/InkCanvas/Ink-Canvas-Artistry) | 98 | 22 | 2025-07-31 | GPL-3.0 | Windows | 基于 Ink Canvas 的衍生版 ✔ |

- **第 11 名往后**：Ink Canvas Plus 59 星、Ink-Canvas-Ultra 50 星、TeacherYO 课堂互动工具 14 星、Ink Canvas Better 13 星、ICC-Re 10 星、InkTeach 7 星、ShowWrite 视频展台 7 星、LanStartWrite 6 星。其中 InkTeach 值得数学老师看一眼：它是贴在 PPT 上面的板书层，自带函数图像和立体几何，还有计时器和随机点名 ✔。
- **Ink Canvas 一族有 7 个仓库**， awesome-iwb 清单把原版划掉后，排在最前的是 Ink Canvas Artistry 和 ICC-CE。这份清单（568 星）是给中小学电教老师的一体机软件清单，主笔用它对账，补进了 gInk、ppInk、ICC-CE 等 8 个搜索漏掉的工具 ✔。
- **这些工具和 WeduBoard 的关系**：它们是 WeduBoard"白板书写"和"课堂展示"两格的现成替代，都不接 AI。课堂上只用批注，选它们更轻；要出题和组卷，才需要 WeduBoard 或 §4 的工具（判断）。

## 7. AI 白板老师：AI 在白板上讲课（面向学生为主）

| 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 是什么 |
|---|---|---|---|---|---|---|
| 伴学空间 | [Johnson-Durui/Companion-Space](https://github.com/Johnson-Durui/Companion-Space) | 1,031 | 126 | 2026-12-13 | Apache-2.0 | 本地优先的一对一 AI 课堂：导入自己的课件，19 位 AI 导师陪你逐页讲，"在白板上逐行推导"，再用间隔复习巩固 ✔ |
| whiteboard-ai-tutor | [molly554/whiteboard-ai-tutor](https://github.com/molly554/whiteboard-ai-tutor) | 642 | 34 | 2026-12-18 | MIT | AI 导师边讲边写边画，学生可以打断；附一份基准：同一个提示词、6 个模型、288 次生成、64 块盲评板书。和 30 文档里的 Lynote 是同一个团队 ✔ |
| WenFlow 问流 | [wenflow-org/wenflow](https://github.com/wenflow-org/wenflow) | 75 | 26 | 2026-12-21 | MIT | 可自托管的 AI 学习平台，带随堂白板的回合制教学 ✔ |
| pencil | [VBS2004/pencil](https://github.com/VBS2004/pencil) | 9 | 2 | 2026-11-22 | MIT | 旁白白板课：LLM 写严格的 JSON，校验器修复，浏览器播放器画出来 ✔ |
| InkSolver | [sx4im/InkSolver](https://github.com/sx4im/InkSolver) | 7 | 1 | 2026-08-16 | MIT | 在无限画布上画方程或电路，视觉模型读笔迹给分步解答，再用符号计算引擎验算 ✔ |
| 智教白板 EduBoard | [yinj-sq/Eduboard](https://github.com/yinj-sq/Eduboard) | 2 | 0 | 2026-09-22 | 无 | 面向老师：上传一道试题，AI 老师给分步解析，并在白板上生成可调参数的交互图形。这一簇里唯一给老师用的 ✔ |
| Chalk | [danish-ship-it/ai-whiteboard-tutor](https://github.com/danish-ship-it/ai-whiteboard-tutor) | 0 | 0 | 2026-11-16 | 无 | 输入一个主题，得到约两分钟的手绘白板课，作者自述"一个下午做的" ✔ |

这一簇凑不满 10 个。它们和 WeduBoard 的方向相反：WeduBoard 是老师写、AI 出题给学生；它们是 AI 写、讲给学生听。共有的是"白板"这个界面。

## 8. 另列的几类

### 8.1 通用白板引擎（开发者拿来做底座）

| 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 一句话 |
|---|---|---|---|---|---|---|
| Excalidraw | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 137,778 | 16,705 | 2026-12-21 | MIT | 手绘风格的虚拟白板，可嵌入 React 应用 ✔ |
| tldraw | [tldraw/tldraw](https://github.com/tldraw/tldraw) | 51,928 | 3,641 | 2026-12-18 | NOASSERTION（tldraw 自己的许可） | 无限画布 SDK；生产环境要 license key，见 §3 ✔ |
| drawnix | [plait-board/drawnix](https://github.com/plait-board/drawnix) | 15,190 | 1,343 | 2026-12-09 | MIT | 中文开源白板，含思维导图、流程图、自由画 ✔ |
| Lorien | [mbrlabs/Lorien](https://github.com/mbrlabs/Lorien) | 6,921 | 315 | 2025-09-22 | MIT | 无限画布的手写笔记应用，笔迹存成点集而不是位图；2025 年 9 月后没有更新 ✔ |
| WBO | [lovasoa/whitebophir](https://github.com/lovasoa/whitebophir) | 2,705 | 490 | 2026-12-21 | AGPL-3.0 | 可自建的多人协作白板 ✔ |
| quickdraw | [quickdrawjs/quickdraw](https://github.com/quickdrawjs/quickdraw) | 664 | 55 | 2026-12-20 | MIT | 2026 年 7 月建仓的白板 SDK，自称"MIT 许可的 tldraw 替代，没有许可费" ✔ |
| InkTack | [hellojuantu/InkTack](https://github.com/hellojuantu/InkTack) | 473 | 82 | 2026-12-16 | 无 | 草图、示意图和流程图的无限白板；没有许可证文件 ✔ |
| Nextcloud Whiteboard | [nextcloud/whiteboard](https://github.com/nextcloud/whiteboard) | 235 | 48 | 2026-12-21 | AGPL-3.0 | Nextcloud 里的无限画布 ✔ |

### 8.2 在线课堂（自带白板）

[Agora Flat](https://github.com/netless-io/flat) 6,445 星（MIT，网页和桌面的开源课堂）、[WebRTC-Classroom](https://github.com/RobbieXie/WebRTC-Classroom) 110 星、[腾讯云互动课堂 Electron 版](https://github.com/TencentCloud/trtc-education-electron) 74 星、[Agora 白板官方应用](https://github.com/netless-io/netless-app) 63 星、[腾讯云 TIC](https://github.com/tencentyun/TIC) 63 星、[网易云信智慧云课堂](https://github.com/netease-kit/WisdomEducation) 46 星。它们是在线授课的整套系统，白板只是其中一块 ✔。

### 8.3 备课、讲评与批改

| 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 是什么 |
|---|---|---|---|---|---|---|
| AI 批改助手 | [five-plus-one/AI-Marker-Suite](https://github.com/five-plus-one/AI-Marker-Suite) | 256 | 56 | 2026-12-20 | GPL-3.0 | 面向教师的浏览器脚本，识别手写答卷并按评分标准给分 ✔ |
| hermes-edu-skills | [hezkvectory/hermes-edu-skills](https://github.com/hezkvectory/hermes-edu-skills) | 160 | 69 | 2026-05-21 | MIT | 中文教育 Agent Skill 包，含教师工具 ○（只读了描述） |
| eduNest | [tubban1/eduNest](https://github.com/tubban1/eduNest) | 106 | 1 | 2026-11-09 | MIT | AI 互动教育与自动课件生成平台 ○ |
| EduForge 教铸 | [WF749/EduForge](https://github.com/WF749/EduForge) | 105 | 0 | 2026-11-04 | NOASSERTION | 本地优先的备课工作台：描述一节课，拿到可编辑的教案、PPT、动画、游戏 ✔ |
| AutoPPT | [xingjunm/autoppt](https://github.com/xingjunm/autoppt) | 73 | 4 | 2026-11-02 | MIT | 一键生成可交互的讲课课件 ○ |
| 讲卷鸭 | [hututu-ai/english-exam-studio](https://github.com/hututu-ai/english-exam-studio) | 71 | 4 | 2026-12-05 | MIT | 英语试卷讲评 Skill：把试卷、答案和听力做成可离线投屏的交互课件 ✔ |
| Stellarc | [BeiChen-CN/Stellarc](https://github.com/BeiChen-CN/Stellarc) | 68 | 2 | 2026-12-04 | MIT | 课堂点名与评价工具 ○ |
| exam-paper-word | [howardhyx/exam-paper-word](https://github.com/howardhyx/exam-paper-word) | 62 | 2 | 2026-10-10 | MIT | 给 Codex 用的中文 Skill：按要求组卷，输出可编辑的 Word 试题卷和答案卷 ✔ |
| 高校教师技能包 | [EtherealMingo/university-teacher-skills](https://github.com/EtherealMingo/university-teacher-skills) | 26 | 2 | 2026-10-21 | NOASSERTION | 22 个子技能，覆盖教学、科研、指导、行政 ○ |
| exam-paper-skill | [haitanghuaweimianTom/exam-paper-skill](https://github.com/haitanghuaweimianTom/exam-paper-skill) | 24 | 3 | 2026-08-20 | 无 | 出题、讲义、试卷生成 Skill，输出 MD 和 PDF ○ |

讲卷鸭和 WeduBoard 的"投屏"最接近：都是把卷面上的内容投到教室大屏上讲，一个讲整份英语卷，一个讲白板上的题卡。

### 8.4 不带 AI 的考试系统与组卷

[学之思考试系统](https://github.com/mindskip/xzs-mysql) 3,597 星（AGPL-3.0）、[math-worksheet-generator](https://github.com/januschung/math-worksheet-generator) 544 星（GPL-2.0，四则运算口算卷）、[exam-platform](https://github.com/Alanosy/exam-platform) 888 星（MIT）、[java-exam](https://github.com/mikemelon/java-exam) 833 星（GPL-3.0）、[yf-exam-lite](https://github.com/yf-team/yf-exam-lite) 178 星（MIT）、[TestPapaerGen](https://github.com/yx8118/TestPapaerGen-WebApp) 145 星（遗传算法自动组卷，导出 docx）、[BCTK TK 试题题库](https://github.com/BBkjdayup/BCTK) 67 星（MIT，Windows 桌面的本地题库与组卷，README 里没有 AI）。除了口算卷生成器是按规则出题，其余都是从已有题库抽题，不生成新题 ✔。

### 8.5 学生端备考（不进主榜）

[智能错题本](https://github.com/wttwins/wrong-notebook) 916 星（和小马错题本同名，是另一个项目，没有许可证文件）、[ExamPass Assistant](https://github.com/WUBING2023/ExamPass-Assistant) 831 星（把课件变成知识清单和测试题）、[CogniLoop](https://github.com/itsmorninghao/CogniLoop) 497 星（AGPL-3.0，第二版改成以学习者为中心的社区）、[数鉴 MathInsight](https://github.com/maxingan2412/MathInsight) 344 星（高中数学学情分析，带梯度组卷）、[PhysicsOS](https://github.com/122-syf-wcy/PhysicsOS) 296 星（Apache-2.0，初高中物理实验平台，README 说教师可以"结合题库、组卷、画布和课件组织讲解"，但只有这一句，没有进主榜）、[ZError](https://github.com/Miaozeqiu/ZError) 203 星、[yu-ai-learn](https://github.com/liyupi/yu-ai-learn) 161 星。它们都带 AI 出题，但面向学生自己练，没有组卷导出或课堂展示 ✔。

### 8.6 白板加 AI，但不是给教学用的

[smart-excalidraw-next](https://github.com/liujuntao123/smart-excalidraw-next) 3,551 星（自然语言画专业图表，没有许可证文件）、[mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) 2,772 星（MIT，给 Excalidraw 的 MCP 服务器）、[excalidraw-cn](https://github.com/hijoebon/excalidraw-cn) 2,467 星（MIT，支持中文手写字体的 Excalidraw，README 说已升级到另一个仓库 ReveZone）、[artideck](https://github.com/Innei/artideck) 1,282 星（给编程 agent 画的画板和设计稿）、[ai-draw](https://github.com/bugkeep/ai-draw) 994 星（MIT，对话式画图）、[gpt-image-canvas](https://github.com/mrslimslim/gpt-image-canvas) 742 星（MIT，在 tldraw 画布上生成和排布 AI 图片）。想给白板加 AI，可以看它们怎么接 ✔。

### 8.7 出题的研究代码与语料

[question_generation](https://github.com/patil-suraj/question_generation) 1,138 星（MIT，transformers 的神经出题代码，2024 年后没更新）、[Questgen.ai](https://github.com/ramsrigouthamg/Questgen.ai) 951 星（MIT，2023 年后没更新）、[lm-question-generation](https://github.com/asahi417/lm-question-generation) 366 星（MIT）、[DataFlow-EDU](https://github.com/Heartune/DataFlow-EDU) 292 星（给教师出题用的学科语料库生成流水线）、[bloomsburyai/question-generation](https://github.com/bloomsburyai/question-generation) 211 星（MIT，2020 年后没更新）。现在的出题工具都直接调多模态大模型，不再用这一类模型 ✔。

## 9. 按手头的需求怎么选（判断）

| 你要做什么 | 先看 | 备选 | 为什么 |
|---|---|---|---|
| 直接用，只要出题和组卷 | 数学老师先试 MathBank；其他学科试拣题或 ChalkLee | 知题、K12 题库工厂 | 三个都能在本机跑、导出带公式的文件；拣题的 Word 是原生公式 |
| 不想装环境，打开就用 | 教师班主任工作台 | Exameow 的桌面版 | 前者是一个 HTML 文件；后者有各平台安装包 |
| 整所学校一起用 | SmartKBS | 没有第二个同时有白板、题库、组卷、投屏的 | 它五项全有，但要部署 |
| 只要课堂上的白板和批注 | Windows 一体机用智绘教 Inkeys 或 ICC-CE；跨平台用 OpenBoard；网页用 Aboard | ppInk、gInk、MarkerOn | 都比 WeduBoard 轻，不配模型也能用 |
| 想自己做一个类似 WeduBoard 的产品 | 白板底座选 Excalidraw、drawnix 或 quickdraw；后段照 MathBank、拣题、ChalkLee | 不要选 tldraw | 前三个是 MIT；tldraw 在生产环境要 license key |
| 做学生端的"白板老师" | whiteboard-ai-tutor、伴学空间 | WenFlow | 它们已有"边讲边画"的实现和一份模型基准 |

第三行和第五行是判断，依据是 §5 的对照表和 §8.1 的许可证。

## 10. 对外围说法的核对

| 说法 | 出处 | 核对结果 |
|---|---|---|
| "wy51ai 团队开发" | kgabc.com 的介绍页、搜索摘要 | GitHub 账号是个人开发者，README 末尾是"关注我"和个人联系方式 ✔ |
| "2025 年末才发布" | 搜索摘要 | 建仓和全部 9 个版本都在 2026-12-17 ✔ |
| "没有找到定位几乎一致的替代品" | 搜索摘要 | 和本次两轮 152 组搜索的结论一致 ✔ |
| "断网也能备课组卷" | kgabc.com、官网 | README 和官网常见问题都这么写：没配模型时白板、题卡、投屏、组卷、导出可离线用；识图和出题要联网或本地模型 ✔ |
| "上了 GitHub Trending" | 搜索摘要 | 没有核实 ? |
| "AI 在白板上像老师一样授课的 Whiteboard AI Tutor 可以当白板引擎参考" | 搜索摘要 | 它是给学生讲课的 whiteboard-ai-tutor（§7），不是引擎；引擎见 §8.1 ✔ |

## 11. 落选与撞名

- **撞名：两个 wrong-notebook。** [wttwins/wrong-notebook](https://github.com/wttwins/wrong-notebook) 叫"智能错题本"，916 星，2025 年 11 月建，没有许可证文件；[margrop/wrong-notebook](https://github.com/margrop/wrong-notebook) 叫"小马错题本"，893 星，MIT。搜"AI 错题本"两个都会出来，认仓名 ✔。
- **撞名：Ink Canvas 一族 7 个仓库**，见 §6。
- **撞名：两个"AI whiteboard tutor"。** molly554 的 642 星，danish-ship-it 的叫 Chalk，0 星，是两个项目 ✔。
- **撞名：EduBoard、Aboard、WeduBoard** 是三个不相干的项目，分别见 §7、§6、§3 ✔。
- **落选：白板动画视频类。** [srt-whiteboard-animation](https://github.com/geeklee/srt-whiteboard-animation) 6,237 星、[whiteboard-teacher-video](https://github.com/liangdabiao/whiteboard-teacher-video) 660 星、[cs-board](https://github.com/ChenShuo2004/cs-board) 823 星，按仓库描述都是把讲解稿做成手绘动画视频的 Skill，不是白板工具 ○。
- **落选：一体机管家的破解和改版工具。** awesome-iwb 清单收录的 SeewoKiller、seewo_jailbreak 一类不在本题范围。
- **落选：大型学习平台。** DeepTutor（12-22 复核 68,580 星，30 文档第 1 名）、OpenMAIC（21 文档）面向学生，不是教师的备课工具。
- **落选：LanStartWrite** 6 星，README 写明"已实质上停止了更新" ✔。

## 12. 难点与现实差异

1. **"相似"是拼出来的。** 没有哪个项目同时做白板和出题组卷。想要 WeduBoard 的全部，要么用它，要么拿 §6 的一个白板工具加 §4 的一个题库工具拼起来。
2. **出题组卷这一半同质化。** 主榜 10 个里 8 个是 2026 年建的，流程都是"导入、识别、审校、题库、组卷、导出"。差别在格式（Word 原生公式还是 LaTeX）和学科范围，不在思路。
3. **识别和出题的质量，没有一家给出可复核的数字。** 所有项目都把最后一道关交给老师：WeduBoard 写"AI 生成的题目、答案、解析与作图可能存在错误，请教师务必人工核对"；拣题的变式要"人工采用"；MathBank 写"最终入库仍由你决定" ✔。
4. **许可决定了能不能拿来做产品。** AGPL 的四个（WeduBoard、MathBank、SmartKBS、ChalkLee）改了代码对外提供服务就要开源，或者买授权；教师班主任工作台禁止商业使用；MathCyclus、拣题、WBoard、InkTack 没有许可证文件，默认保留所有权利。
5. **白板这一半的国内生态是 Windows 加一体机。** Ink Canvas 原版 2026 年 3 月后没有推送，靠 Artistry、Plus、Ultra、ICC-CE 这些衍生版接续；awesome-iwb 清单里有专门的一节。做一个新的课堂白板，要在这个生态里和免费工具竞争。
6. **数学之外的学科支持很少。** 明写支持物理、化学的只有 WeduBoard 和 SmartKBS（拣题的线上版计划做高中数理化）；其余要么只做数学，要么没有说明。
7. **数据都要发给模型。** 识图和出题要把板书、试卷发给模型服务商。WeduBoard 有"上传前预览与遮挡"；拣题、知题把 Key 存在系统凭据管理器或加密落盘。用国内模型还是本地模型，是学校和老师自己的选择。
8. **新项目的星数说明不了太多。** 主榜里最新的只有几周历史，星数每天都在变；本文的数字是 12 月 21 到 22 日的快照。

## 13. 中国特殊情况

- **一体机是既成事实。** 国内课堂的白色大屏多是希沃、鸿合的一体机，系统是 Windows。WeduBoard 提供桌面版，也支持设在局域网里用 `HOST=0.0.0.0` 让一体机的浏览器访问；Aboard、Inkeys、Ink Canvas 一族都是按这个场景做的 ✔。
- **模型用国内的就能跑。** 这些工具都接 OpenAI 兼容接口。WeduBoard 的 README 列了通义千问、DeepSeek、智谱、Kimi、豆包，引导默认用 DeepSeek，也可以接本地 Ollama；小马错题本可以用 MiniMax 的免费账号；ChalkLee 列了国内外的十几家 ✔。
- **下载渠道。** WeduBoard 在 GitCode 有镜像，安装包走 Cloudflare R2；主榜其他项目有没有国内镜像，主笔没有逐个核对 ?。
- **和学科培训监管的关系。** 这些是给学校老师的备课工具，不是面向学生的培训课程。08 文档的结论是学科类 AI 培训基本关门、空间在非学科（○，这里只引用，没有重新核对）。把工具卖给学校做备课，和卖课给学生是两件事。
- **题库的版权。** 组卷工具导入的真题，版权归原出题方。K12 题库工厂的 13 万道题是模型生成的，README 有一节"来源与许可（使用前必读）"，主笔没有逐字读 ?。

## 14. 未能核实的部分

- 没有安装、没有运行任何项目。功能都是读 README 得出的，各项目导出的 Word 和 PDF 里公式、配图是否完整，没有实测。
- WeduBoard 的识别准确率、出题质量、真实用户数没有数据；官网的桌面安装包没有下载检查；它的 GitHub 页面是否上过 Trending 没有核实。
- tldraw 许可全文只读了"定义、许可、条件、试用与商业许可"几节，后面的"知识产权"等没有读。
- MathCyclus 和拣题的许可证：仓库里没有许可证文件，README 里有没有另行说明，没有逐字核对。
- K12 题库工厂"来源与许可"一节、SmartKBS 的部署要求（一体机能不能跑）、Exameow 的教师端功能，都只读了 README 的描述。
- awesome-iwb 清单里的 ShowWrite、LanStartWrite 等工具，README 很短或没有，功能只按清单和仓库描述。
- 网页搜索摘要里提到的"多智能体 Exam Generator"没有找到仓库；hotrepo.ai 的页面抓取失败。
- 搜索引擎脚本（读 Bing RSS）这次 6 组查询全部不对题（搜"开源 AI 出题"出来 WhatsApp 的问答），没有采用，改用网页搜索工具和 GitHub 搜索。

## 15. 用过的搜索词

| 类别 | 组数 | 代表查询 |
|---|---|---|
| 白板加 AI | 9 | `AI whiteboard`、`智能白板`、`无限白板 AI`、`excalidraw ai`、`whiteboard agent` |
| 教学白板 | 12 | `教学白板`、`教师白板`、`电子白板`、`interactive whiteboard`、`板书`、`白板 授课` |
| 通用白板 | 8 | `无限白板`、`infinite whiteboard`、`excalidraw in:name`、`tldraw in:name`、`digital whiteboard` |
| 出题 | 16 | `AI 出题`、`自动出题`、`题目生成`、`question generator`、`quiz generator`、`exam generator`、`worksheet generator` |
| 组卷 | 10 | `组卷`、`组卷系统`、`试卷生成`、`试卷 排版`、`exam paper generator`、`latex exam` |
| 备课教研 | 12 | `备课`、`教研`、`教师工具`、`lesson plan generator`、`AI teacher assistant`、`课件生成` |
| 手写投屏、题库考试 | 11 | `handwriting canvas`、`ink canvas`、`手写板`、`classroomscreen`、`题库`、`在线考试`、`错题本` |
| 限定只搜 README | 11 | `"无限白板" in:readme 出题`、`"AI 出题" in:readme 白板`、`"变式题" in:readme`、`"组卷" in:readme 白板`、`"题卡" in:readme AI` |
| 第二轮：讲题变式、组卷、课堂 | 29 | `变式题`、`举一反三`、`题卡`、`板书 识别`、`智能组卷`、`试卷 生成 word`、`课堂互动`、`电子教鞭`、`一体机 教学`、`smartboard` |
| 第二轮：白板、AI 出题、备课、点名 | 26 | `teacher whiteboard`、`AI quiz generator`、`generate quiz from pdf`、`exam question generator`、`lesson plan`、`教案`、`课件 PPT 生成`，以及 `whiteboard-ai-tutor`、`exameow`、`chalklee` 等仓名 |
| 文件名限定的代码搜索 | 8 | `filename:README.md 白板 组卷`、`filename:README.md "AI 出题"`、`filename:README.md "变式题"`、`filename:README.md "智能组卷"` |
| 清单对账 | 1 份 | awesome-iwb（中小学一体机软件清单）的"屏幕批注与白板软件"一节 |
| 网页 | 5 次 | 网页搜索工具：WeduBoard 的介绍、类似项目、AI whiteboard question generation、Whiteboard AI Tutor、开源 AI 出题组卷；官网、kgabc 介绍页读了原文 |
