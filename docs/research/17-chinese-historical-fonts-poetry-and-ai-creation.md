# 17 · 历史汉字字体、古代诗词与 AI 创作：三张 GitHub 榜单

> 调研日：2026-12-18。星数、fork 数、归档状态、许可证由主笔用 GitHub 仓库 API 逐一复核；字体来源、数据规模、技术路线来自主笔读的 README 原文。字体一张榜由主笔自己完成（派出的子代理启动时被模型服务商的内容过滤拦截）；诗词与 AI 两张榜由 2 个子代理检索，主笔复核后改了 4 处（见 §8）。
> 增补：§9–§11（汉字 × 3D 打印）调研日 2026-12-20，主笔直接完成，没有派子代理：52 组搜索，53 个仓库的数字经仓库 API 复核；OpenSCAD 手册、OFL FAQ、文鼎许可证读的是原文。没有安装或运行任何建模工具，没有打印实物，也没有查模型库网站。
> 证据标注：`✔` 主笔亲自读到（GitHub API、README、仓库描述）；`○` 子代理读原文后转述，主笔未复核；`?` 未核实或没找到。
> 相关：[3D 打印等动手学科怎么和 AI 学习结合](./06-maker-3d-printing.md)（§9–§11 接着它的结论往下写）· [3D 打印的 GitHub 仓库](./19-3d-printing-github-top-repos.md) · [Logo、颜色与纹样的 Skill](./20-logo-and-vi-design-skills-top-10.md) · [按问题看：算命、万能下载、热门领域与技能市场](./13-problem-first-usecases.md) · [UI 设计的 Skill 与风格参考](./16-ui-design-skills-and-style-resources.md) · [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [调研脚本与子代理提示词](./playbook/README.md)

## 1. 结论先行

1. **字体：星数最高的都是现代设计的楷体、宋体。** 霞鹜文楷 27,582 星、思源宋体 9,909 星、朱雀仿宋 3,671 星 ✔。真正"从古代来"的字体最大的是齐伋体（1,707 星，从明代凌闵刻本提取），其余据碑帖、写本、道藏整理的字体和古文字字形库都在 300 星以下 ✔。
2. **字体 Top 10 里只有 1 个来自古代实物**（齐伋体），另有 1 个是工具：vRain 把普通文本排成古籍刻本风格的直排电子书 ✔。
3. **古文字字形库是 2026 年下半年集中冒出来的。** 霞鹜篆书（7 月建）、一个字的一生（10 月）、馆阁楷（10 月）、云篆度人经（10 月）、九成宫欧楷（12 月 17 日建）✔。都小，但方向新。
4. **诗词：chinese-poetry 一家独大**（54,856 星），是整个生态的数据源头。Top 10 里另有 2 个、落榜表里有 7 个是它的移植或二次开发（落榜表里多数是它官方组织下的衍生仓库或 README 自述；Top 10 里那 2 个是子代理读 README 所报 ○）。
5. **AI 创作：诗词生成的主干还停在 2017–2019 年。** seq2seq-couplet 5,472 星（2018 年建）、tensorflow_poems 3,626 星（2017 年建）、GPT2-Chinese 7,593 星 ✔。字体生成的主干是 zi2zi（2,759 星）和它的扩散模型后续 ✔。
6. **"诗词加书法"的项目只找到三个**：hbg-classical-poem-silk-video（395 星，古诗转国风视频的 Agent Skill，兼有毛笔字题写——这一项是子代理读 README 所报 ○）、ai-sfc（301 星，AI 春联配马善政毛笔字体）、刘春霖 AI 小楷书房（291 星，在线诗词书法生成）。"诗词转音乐"没找到。
7. **两张榜各有一个"口径争议项"。** Handright（2,239 星）是规则模拟手写，没有模型；GPT2-Chinese（7,593 星）是通用中文 GPT-2，附带诗词和对联的预训练模型 ✔。
8. **汉字和 3D 打印，GitHub 上没有成熟的专门项目。** 直接把汉字变成可打印的 3D 文件的仓库，星数最高的是 1 星；只做通用字体、没提中文的加桥工具 stencilizer 也只有 7 星 ✔。vYinn（674 星）是唯一过百星的，但它出的是 PNG 印章图，不是 3D 文件 ✔。能用的东西在两头：一头是字体和笔画数据（§3、§4），一头是通用建模工具 → §9
9. **结合方式可以归成三条技术路线、十种编排。** 路线是轮廓挤出、笔画扫掠、灰度浮雕，OpenSCAD 一个工具就能覆盖（手册 ✔，没有运行验证）；编排从单字牌、印章、活字，到笔画积木、字沿轮廓排布、一字两读、透光诗牌、字配纹样 → §10
10. **两道坎是结构上的，和字体好不好看无关。** "回""国"这类全包围的字有孤岛，"三""川""品"这类字由互不相接的几块组成；笔画太细，小尺寸下会断。解法是阳文带底板、镂空加桥、把字做大。带桥的现成汉字字体只找到一款，还是日文的 → §10.3、§12

## 2. 口径

| 项 | 说明 |
|---|---|
| 历史汉字字体 | 以历史上的汉字字体风格为对象：楷、宋（明朝体）、仿宋这类传统印刷与手写风格的字体仓库，据古代碑帖、刻本、写本整理的字体，以及专门做古籍风格排版的工具 |
| 古文字字形资源 | 甲骨文、小篆、云篆等古文字的字形数据、字形对照库和字体文件，单列一张子榜（§4） |
| 不算"历史字体" | 黑体、圆体、像素字等现代风格；现代硬笔手写体；纯字符集；纯笔顺动画工具；泛泛的字体合集。这些都放"另列" |
| 古代诗词 | 先秦到清代的诗、词、曲、赋、对联等古典韵文。入榜：语料、检索服务与 API、阅读应用、背诵与学习应用、以语料为基础的工具（起名、格律检查）。不算：现代诗、外国诗、泛中文 NLP 语料；以 AI 生成为主的项目归 §6 |
| AI 创作 | 仓库的核心是用模型生成或创作，分四类：诗词生成、书法与字体生成、两者结合的综合、诗词转图片或视频等其他媒介 |
| 怎么排 | 三张榜都按 GitHub 星数；同时列 fork 数。字体仓库的星 / fork 比普遍偏高（见 §12） |
| 方法 | 主笔跑了 80 多组 GitHub 搜索（关键词、限定词、topic、作者、星数门槛），复核 130 多个仓库的 API 数据；2 个子代理各跑 30 组以上搜索 |

## 3. 历史汉字字体 Top 10（按星数）

| # | 字体 | 仓库 | Stars | forks | 最后推送 | 许可证 | 风格 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 1 | 霞鹜文楷 | [lxgw/LxgwWenKai](https://github.com/lxgw/LxgwWenKai) | 27,582 | 677 | 2026-11-26 | OFL-1.1 | 楷体 | 现代设计，基于 FONTWORKS 的 Klee One 衍生 ✔ |
| 2 | 思源宋体 | [adobe-fonts/source-han-serif](https://github.com/adobe-fonts/source-han-serif) | 9,909 | 681 | 2024-07-30 | API 标 NOASSERTION | 宋体（明朝体） | 现代设计 ✔ |
| 3 | 朱雀仿宋、朱雀宋朝 | [TrionesType/zhuque](https://github.com/TrionesType/zhuque) | 3,671 | 61 | 2026-07-23 | OFL-1.1 | 仿宋 | 现代设计，以民国仿宋活字「南宋」为蓝本 ✔ |
| 4 | 芫荽 | [ButTaiwan/iansui](https://github.com/ButTaiwan/iansui) | 2,184 | 74 | 2025-05-30 | OFL-1.1 | 楷体 | 现代设计，基于 Klee One 改造的学习用台湾繁体字型 ✔ |
| 5 | 齊伋體 | [LingDong-/qiji-font](https://github.com/LingDong-/qiji-font) | 1,707 | 84 | 2022-12-30 | OFL-1.1 | 明朝体 | **古代实物**：明代凌闵刻本，用半自动计算机视觉和 OCR 提取 ✔ |
| 6 | vRain 兀雨 | [shanleiguang/vRain](https://github.com/shanleiguang/vRain) | 1,707 | 195 | 2026-06-14 | MIT | 古籍刻本风格直排电子书制作工具 | 支持木活字、竹简、棋谱等风格 ✔ |
| 7 | LxgwNeoZhiSong | [lxgw/LxgwNeoZhiSong](https://github.com/lxgw/LxgwNeoZhiSong) | 1,331 | 10 | 2026-11-19 | API 标 NOASSERTION | 宋体 | 现代设计，衍生自 IPAmj 明朝 ✔ |
| 8 | 一點明體 | [ichitenfont/I.Ming](https://github.com/ichitenfont/I.Ming) | 1,113 | 50 | 2024-04-24 | IPA 字体授权 1.0 | 明朝体 | 现代设计，按《传承字形部件检校表》的传承字形 ✔ |
| 9 | 霞鹜臻楷 | [lxgw/LxgwZhenKai](https://github.com/lxgw/LxgwZhenKai) | 970 | 11 | 2026-11-17 | OFL-1.1 | 楷体 | 现代设计，文楷的加粗版；后期由 AI 生成字形辅助补字 ✔ |
| 10 | 文津宋体 | [takushun-wu/WenJinMincho](https://github.com/takushun-wu/WenJinMincho) | 754 | 12 | 2026-11-20 | OFL（README）| 宋体，大字符集 | 现代设计，基于思源宋体和 GlyphWiki、Kage 引擎生成的字 ✔ |

**几点说明（均来自 README 或仓库描述）**

- **齐伋体是 Top 10 里唯一从古代实物来的。** README 写明它是"从明代木刻本提取的明朝体"，用半自动计算机视觉和 OCR，以 16 世纪出版家闵齐伋命名，并且"仍在进行中"。作者特别声明字体名是"齊伋體"，网上流传的"凌东齐伋体"是误传 ✔。
- **朱雀仿宋的蓝本是民国活字。** README 说仿宋体在本世纪初一度品类繁盛，后来收敛到"华丰真宋"一系，朱雀以民国仿宋活字「南宋」为蓝本；还写明"设计师可以直接将人工智能作为设计工具去使用" ✔。
- **一點明體走的是"传承字形"路线。** README 说它按《传承字形部件检校表》的推荐字形制作，目的是示范"传承字形"也能符合 Unicode 和 OpenType ✔。
- **文津宋体是"生成再加工"。** 以思源宋体和 GlyphWiki 数据经 Kage 引擎生成的字为主做二次开发，覆盖 Unicode 全部汉字，按中国大陆字形标准，OFL 协议可免费商用 ✔。

**按星数本可入榜、因口径另列的**

| 仓库 | Stars | forks | 为什么另列 |
|---|---|---|---|
| [wordshub/free-font](https://github.com/wordshub/free-font) | 6,582 | 452 | 免费可商用字体合集（仓库无许可证文件）。README 里列了方正楷体、方正仿宋、全字库正楷体、钟齐志莽行书、演示悠然小楷等 ✔ |
| [jaywcjlove/free-font](https://github.com/jaywcjlove/free-font) | 4,130 | 264 | 字体合集（MIT），按黑体、宋体、楷体、手绘体等分类，收了剔骨仿宋 ✔ |
| [chanind/hanzi-writer](https://github.com/chanind/hanzi-writer) | 5,100 | 750 | 汉字笔顺动画与练习工具（MIT），不是字体 |
| [gkurt/tegaki](https://github.com/gkurt/tegaki) | 3,483 | 148 | 把任意字体变成手写动画（MIT），不是字体 |
| [theajack/cnchar](https://github.com/theajack/cnchar) | 3,114 | 343 | 汉字工具库（拼音、笔画、偏旁），不是字体 |
| [skishore/makemeahanzi](https://github.com/skishore/makemeahanzi) | 2,802 | 627 | 汉字笔画数据，不是字体 |
| [lxgw/LxgwNeoXiHei](https://github.com/lxgw/LxgwNeoXiHei) | 2,779 | 38 | 黑体，现代风格 |
| [lxgw/kose-font](https://github.com/lxgw/kose-font) | 2,409 | 38 | 手写体，衍生自濑户字体 |
| [lxgw/LxgwWenKai-Screen](https://github.com/lxgw/LxgwWenKai-Screen) | 2,298 | 41 | 霞鹜文楷的屏幕阅读版，同一字体的版本 |
| [wy-luke/All-Chinese-Character-Set](https://github.com/wy-luke/All-Chinese-Character-Set) | 1,958 | 213 | 字符集，不是字体 |
| [lxgw/LxgwWenkaiGB](https://github.com/lxgw/LxgwWenkaiGB) | 1,651 | 36 | 霞鹜文楷的 GB 版 |
| [zenozeng/Free-Chinese-Fonts](https://github.com/zenozeng/Free-Chinese-Fonts) | 1,545 | 145 | 免费中文字体合集 |
| [KonghaYao/chinese-free-web-font-storage](https://github.com/KonghaYao/chinese-free-web-font-storage) | 1,503 | 59 | 中文网页字体库"中文网字计划"（MIT） |
| [lxgw/yozai-font](https://github.com/lxgw/yozai-font) | 1,333 | 21 | 手写体 |
| [LingDong-/rrpl](https://github.com/LingDong-/rrpl) | 961 | 48 | 用"递归部件打包语言"描述汉字，不是历史风格 |
| [Buernia/Tiejili](https://github.com/Buernia/Tiejili) | 741 | 7 | 铁蒺藜体，基于 Reggae One 的展示字体 |
| [takushun-wu/WenYuanFonts](https://github.com/takushun-wu/WenYuanFonts) | 516 | 10 | 面向简体中文和 TeX 的字体集（未读 README） |

想一次找到多种古风字体，上表前两个合集最省事；想找真正"从古代来"的，看下一节。

## 4. 来自古代的字体与古文字字形资源（按星数）

| # | 名称 | 仓库 | Stars | forks | 最后推送 | 许可证 | 是什么 |
|---|---|---|---|---|---|---|---|
| 1 | 齊伋體 | [LingDong-/qiji-font](https://github.com/LingDong-/qiji-font) | 1,707 | 84 | 2022-12-30 | OFL-1.1 | 明代凌闵刻本提取的明朝体 ✔ |
| 2 | 霞鹜篆书 | [lxgw/LxgwSeal](https://github.com/lxgw/LxgwSeal) | 168 | 9 | 2026-10-11 | OFL-1.1 | 小篆字体，兼容 Unicode 18.0 的小篆字符；笔画借自 Klee One。2026-10-12 公告：原计划 300 余字，缩减到 200 余字，完成后不再维护 ✔ |
| 3 | 一个字的一生 | [Ivan666jjj/yigezi](https://github.com/Ivan666jjj/yigezi) | 153 | 29 | 2026-12-15 | MIT | 输入一个汉字，一页看完甲骨文、小篆、繁体、简体的演变和音义族。描述称含 10,249 个小篆、1,425 个甲骨文、9,815 条《说文》 ✔ |
| 4 | 月星楷 | [GuiWonder/MoonStarsKai](https://github.com/GuiWonder/MoonStarsKai) | 137 | 1 | 2026-02-06 | OFL-1.1 | 旧字形楷体，基于 Klee One、霞鹜文楷和芫荽，参照明嘉靖本《洪武正韵》的字形结构 ✔ |
| 5 | 剔骨仿宋 | [LingDong-/tk-fangsong-font](https://github.com/LingDong-/tk-fangsong-font) | 131 | 3 | 2021-09-12 | README 称 SIL OFL | 实验性仿宋：骨架追踪加 pix2pix 生成，在 cwTeXFangsong 上加"旧木刻本的观感"，约 13,000 字形，以繁体为主 ✔ |
| 6 | 云篆度人经 | [Lawrence-of-AnKing/yunzhuan-duren](https://github.com/Lawrence-of-AnKing/yunzhuan-duren) | 130 | 14 | 2026-10-24 | 字体 OFL-1.1，代码 MIT | 把《正统道藏》本《元始无量度人上品妙经》的云篆整理成可输入的字体：907 个释文字、4,616 个云篆字形 ✔ |
| 7 | 說文解字檢索數據 | [shuowenjiezi/shuowen](https://github.com/shuowenjiezi/shuowen) | 118 | 28 | 2025-09-05 | Apache-2.0 | 《说文解字》的检索数据 ✔（仅读仓库描述） |
| 8 | 甲骨文对照表 | [Chinese-Traditional-Culture/JiaGuWen](https://github.com/Chinese-Traditional-Culture/JiaGuWen) | 68 | 12 | 2020-02-05 | 无 | 甲骨文汉字对照表数据库，提供 JSON 和 SQLite ✔（仅读仓库描述） |
| 9 | 开元小篆字体 | [frankslin/kaiyuan-small-seal-font](https://github.com/frankslin/kaiyuan-small-seal-font) | 47 | 3 | 2026-09-22 | API 标 NOASSERTION | 仅读了仓库名与描述 |
| 10 | 说文解字段注 | [lagrange-landada/shuowen](https://github.com/lagrange-landada/shuowen) | 45 | 10 | 2026-11-16 | 无 | 说文解字段注（LTSC）✔（仅读仓库描述） |

**星数更少、但来源最"碑帖写本"的两个，和一个更小的字形速查工具**（都是 2026 年下半年新建的）：

- [wainshine/guangeti](https://github.com/wainshine/guangeti) 館閣楷，32 星：三套以明代写本为字形来源的馆阁体，分别取自《四书白文》《史记》《永乐大典》，各覆盖 20,992 字；README 说明合成字的笔画骨架取自霞鹜文楷 ✔。
- [gradetwo/jiuchenggong](https://github.com/gradetwo/jiuchenggong) 九成宫欧楷，14 星：仓库描述称以欧阳询《九成宫醴泉铭》宋拓本为骨，4 套字重、12,222 字形、TTF 和 WOFF2、OFL-1.1；2026-12-17 才建 ✔。
- [Ivan666jjj/zijian](https://github.com/Ivan666jjj/zijian) 字鉴，1 星：汉字历代字形速查，描述称含甲骨文、金文、简帛、小篆、隶书、楷书，做成了桌面和安卓应用 ✔（仅读仓库描述）。

另有两个相关的小项目：[Skr-ZERO/Xuandong-Kaishu](https://github.com/Skr-ZERO/Xuandong-Kaishu) 玄冬楷书（108 星，修复并拓展开源的《马善政毛笔楷书》，加竖排特性）、[bosswnx/huiwenmincho-improved](https://github.com/bosswnx/huiwenmincho-improved) 汇文明朝体符号修正版（284 星，CC0；README 提到有人用扩散模型补了 1.6 万个缺字）✔。这两个的底子是现代字体，所以没放进上表。

## 5. 古代诗词 Top 10（按星数）

| # | 仓库 | Stars | forks | 最后推送 | 许可证 | 类别 | 内容（README 或描述原话） | 标注 |
|---|---|---|---|---|---|---|---|---|
| 1 | [chinese-poetry/chinese-poetry](https://github.com/chinese-poetry/chinese-poetry) | 54,856 | 11,049 | 2026-06-17 | MIT | 语料数据集 | "包含 5.5 万首唐诗、26 万首宋诗、2.1 万首宋词和其他古典文集" | ✔ |
| 2 | [palemoky/chinese-poetry-api](https://github.com/palemoky/chinese-poetry-api) | 3,844 | 508 | 2026-12-01 | GPL-3.0 | API 服务 | Go 语言写的 API，支持 REST、GraphQL 和 MCP；"近 40 万首诗词"，按朝代、作者、类型自动分类 | ✔ |
| 3 | [meetqy/aspoem](https://github.com/meetqy/aspoem) | 2,867 | 285 | 2025-12-15 | 无 | 阅读应用 | 中文诗词阅读网站 aspoem.com，支持拼音显示、免费打印诗词 | ✔ |
| 4 | [holynova/gushi_namer](https://github.com/holynova/gushi_namer) | 2,294 | 398 | 2026-12-16 | 无 | 工具应用 | 古诗文起名：从《诗经》《楚辞》、唐诗、宋词里取字组名并保留出处 | ✔ |
| 5 | [hefengbao/jingmo](https://github.com/hefengbao/jingmo) | 2,268 | 206 | 2026-09-14 | GPL-3.0 | 阅读应用 | 『京墨』中华文化阅读 App：经典诗文 955 篇、诗文 160 万篇、名句 10000 句，另含汉字、成语等 | ✔ |
| 6 | [BinNong/meet-libai](https://github.com/BinNong/meet-libai) | 1,896 | 224 | 2025-07-12 | GPL-3.0 | 学习应用 | 李白知识图谱加大模型智能体，做问答和鉴赏（不生成诗） | ✔ |
| 7 | [Werneror/Poetry](https://github.com/Werneror/Poetry) | 1,820 | 436 | 2023-08-08 | MIT | 语料数据集 | "从先秦到现代的共计 85 万余首古诗词"，含近现代作品 | ✔ |
| 8 | [xenv/gushici](https://github.com/xenv/gushici) | 1,387 | 156 | 2022-02-11 | GPL-3.0 | API 服务 | 一言古诗词 API，随机返回一条古诗词名句 | ✔ |
| 9 | [NanBox/PiPiName](https://github.com/NanBox/PiPiName) | 724 | 203 | 2026-06-04 | MIT | 工具应用 | 本地取名工具：按三才五格筛笔画组合，再从诗经、楚辞、论语、周易、唐诗、宋诗、宋词里生成双字名候选 | ✔ 主笔补入 |
| 10 | [michaelliao/shici.puppylab.org](https://github.com/michaelliao/shici.puppylab.org) | 520 | 187 | 2026-01-25 | Apache-2.0 | 语料与网站 | 中华诗词网站 www.shi-ci.com 的诗词文件和源码 | ✔ |

PiPiName 的 README 写明"结果只作为文化出处和候选筛选辅助，不承诺命理正确性" ✔。

**落榜但值得知道（按星数）**

| 仓库 | Stars | forks | 是什么 |
|---|---|---|---|
| [nslogx/weapp-poem](https://github.com/nslogx/weapp-poem) | 508 | 132 | "诗词墨客"微信小程序，2018 年后停更；被子代理漏掉的 PiPiName 挤出前十 |
| [LingDong-/cope](https://github.com/LingDong-/cope) | 482 | 51 | 格律诗编辑程序（"A modern IDE for writing classical Chinese poetry"），无许可证 |
| [yxcs/poems-db](https://github.com/yxcs/poems-db) | 450 | 135 | 22 万首古诗词加古文，带注释和赏析；README 称数据来自古诗文网 ✔ 主笔补入 |
| [hxgdzyuyi/tang_poetry](https://github.com/hxgdzyuyi/tang_poetry) | 450 | 145 | 全唐诗数据库 |
| [Kooooooma/chinese-poetry-mysql](https://github.com/Kooooooma/chinese-poetry-mysql) | 397 | 150 | chinese-poetry 的 MySQL 移植（MIT） |
| [chinese-poetry/huajianji](https://github.com/chinese-poetry/huajianji) | 371 | 136 | 中文诗歌主页，含唐诗宋词三百首、花间集等 |
| [chinese-poetry/chinese-poetry-zhCN](https://github.com/chinese-poetry/chinese-poetry-zhCN) | 317 | 129 | chinese-poetry 的简体版 |
| [Cohenjikan/shiyun](https://github.com/Cohenjikan/shiyun) | 302 | 42 | 把三千年诗词做成可漫游的三维星系，描述称 32,657 位诗人、933,857 首 |
| [chinese-poetry/poetry-calendar](https://github.com/chinese-poetry/poetry-calendar) | 271 | 77 | 诗词周历 |
| [dhjz/hanzi-study](https://github.com/dhjz/hanzi-study) | 265 | 73 | 儿童学汉字 App，含小学古诗词 ✔ 主笔补入 |
| [chinese-poetry/chinese-poetry-npm](https://github.com/chinese-poetry/chinese-poetry-npm) | 189 | 57 | chinese-poetry 的 npm 包（MIT） |
| [VMIJUNV/chinese-poetry-and-prose](https://github.com/VMIJUNV/chinese-poetry-and-prose) | 155 | 17 | 84 万篇古诗文数据，带译文和赏析 ✔ 主笔补入 |
| [Moriafly/QuanSongCi](https://github.com/Moriafly/QuanSongCi) | 140 | 11 | 全宋词 21,050 首，复刻自 chinese-poetry 并修订（MIT） |
| [snowtraces/poetry-source](https://github.com/snowtraces/poetry-source) | 118 | 29 | 历代诗词曲数据集，整理了两个版本的《全唐诗》（MIT）✔ 主笔补入 |
| [TTNAN/yinshi](https://github.com/TTNAN/yinshi) | 96 | 21 | 吟诗：给古诗自动注拼音的阅读器，支持遮字背诵和飞花令 |

另列：[pwxcoo/chinese-xinhua](https://github.com/pwxcoo/chinese-xinhua)（11,841 星，新华字典数据库，以汉字、成语、歇后语为主）、[JasonWade001/chtxt](https://github.com/JasonWade001/chtxt)（204 星，中华经典古籍精校全文，诗词只是其中一部分）。

## 6. AI 创作 Top 10（按星数）

| # | 仓库 | Stars | forks | 最后推送 | 许可证 | 类别 | 技术路线 | 产出什么 |
|---|---|---|---|---|---|---|---|---|
| 1 | [Morizeyao/GPT2-Chinese](https://github.com/Morizeyao/GPT2-Chinese) | 7,593 | 1,667 | 2024-04-25 | MIT | 诗词生成 | 中文 GPT-2 训练代码；附带古诗词和对联两个预训练模型，诗词模型用约 80 万首古诗词训练 ✔ | 通用文本生成，可写诗、写对联。通用模型附带诗词能力 |
| 2 | [wb14123/seq2seq-couplet](https://github.com/wb14123/seq2seq-couplet) | 5,472 | 1,044 | 2026-12-09 | AGPL-3.0 | 诗词生成 | TensorFlow 的 seq2seq 模型 ✔ | 对对联：输入上联出下联，有在线 demo |
| 3 | [lucasjinreal/tensorflow_poems](https://github.com/lucasjinreal/tensorflow_poems) | 3,626 | 911 | 2024-04-07 | 无 | 诗词生成 | 基于 TensorFlow 1.10；README 称"阅遍了近 4 万首唐诗" ✔ | 古诗自动生成；LSTM 一类 ○ |
| 4 | [kaonashi-tyc/zi2zi](https://github.com/kaonashi-tyc/zi2zi) | 2,759 | 471 | 2019-08-09 | Apache-2.0 | 书法字体生成 | 条件生成对抗网络，pix2pix 的扩展 ✔ | 字到字的风格迁移：给参考字，生成同风格的字 |
| 5 | [GaoPeng97/transformer-xl-chinese](https://github.com/GaoPeng97/transformer-xl-chinese) | 722 | 243 | 2022-04-07 | Apache-2.0 | 诗词生成 | Transformer-XL 的中文文本生成 ✔ | 可写小说、古诗 |
| 6 | [SkyWorkAIGC/SkyChat-Chinese-Chatbot-GPT3](https://github.com/SkyWorkAIGC/SkyChat-Chinese-Chatbot-GPT3) | 686 | 69 | 2023-04-07 | MIT | 诗词生成 | 调用中文 GPT-3 API 的聊天机器人 ✔ | 聊天、翻译、对对联、写古诗。套壳 |
| 7 | [liruifengv/we-drawing](https://github.com/liruifengv/we-drawing) | 631 | 81 | 2025-12-31 | MIT | 诗词转图片 | 302.AI 提供的 Kolors 文生图模型 ✔ | 每天一句古诗词作提示词生成图片，GitHub Actions 自动触发。套壳 |
| 8 | [yeungchenwa/FontDiffuser](https://github.com/yeungchenwa/FontDiffuser) | 595 | 60 | 2024-03-14 | 无 | 书法字体生成 | 扩散模型做一次性字体生成（AAAI 2024）✔ | 生成没见过的字和风格，可跨语言；有 Hugging Face 在线 demo |
| 9 | [hjptriplebee/Chinese_poem_generator](https://github.com/hjptriplebee/Chinese_poem_generator) | 495 | 178 | 2019-12-16 | GPL-3.0 | 诗词生成 | LSTM ✔ | 唐诗、宋词生成器，能写藏头诗 |
| 10 | [Mr-funny/hbg-classical-poem-silk-video](https://github.com/Mr-funny/hbg-classical-poem-silk-video) | 395 | 59 | 2026-08-03 | MIT | 诗词转视频（兼书法） | Agent Skill：把诗句拆成意象，图生视频 ✔ | 把古诗词做成竖屏中国画动态视频，发给 Codex、Claude Code 等就能用 |

**落榜但值得知道（按星数）**

| 仓库 | Stars | forks | 类别 | 是什么 |
|---|---|---|---|---|
| [SkyWorkAIGC/SkyText-Chinese-GPT3](https://github.com/SkyWorkAIGC/SkyText-Chinese-GPT3) | 390 | 20 | 诗词生成 | 中文 GPT-3 预训练大模型，可对对联、写古诗 ✔ 主笔补入 |
| [norybaby/poet](https://github.com/norybaby/poet) | 317 | 99 | 诗词生成 | "小诗姬"：全唐诗训练，写押韵自由诗、藏头诗 ✔ |
| [YunYouJun/ai-sfc](https://github.com/YunYouJun/ai-sfc) | 301 | 43 | 综合 | AI 春联，用马善政毛笔字体竖排呈现；可接兼容 OpenAI 的模型接口 ✔ |
| [dvbs2000/liuchunlin-shufa](https://github.com/dvbs2000/liuchunlin-shufa) | 291 | 53 | 综合 | 刘春霖 AI 小楷书房，在线诗词书法生成系统；声明个人免费、商用收费 ✔ 主笔补入 |
| [clovaai/fewshot-font-generation](https://github.com/clovaai/fewshot-font-generation) | 276 | 49 | 书法字体生成 | 少样本字体生成方法的统一仓库 |
| [kaonashi-tyc/zi2zi-JiT](https://github.com/kaonashi-tyc/zi2zi-JiT) | 267 | 25 | 书法字体生成 | zi2zi 作者 2026 年的新作：像素空间的扩散 Transformer |
| [DevinZ1993/Chinese-Poetry-Generation](https://github.com/DevinZ1993/Chinese-Poetry-Generation) | 256 | 105 | 诗词生成 | 机器学习写诗，2025 年迁到 PyTorch ○ |
| [ecnuycxie/DG-Font](https://github.com/ecnuycxie/DG-Font) | 253 | 51 | 书法字体生成 | 可变形生成网络做无监督字体生成 |
| [wangjiezju1988/aichpoem](https://github.com/wangjiezju1988/aichpoem) | 249 | 60 | 诗词生成 | 手把手搭建 AI 写诗平台的教程项目 |
| [EnVision-Research/UniCalli](https://github.com/EnVision-Research/UniCalli) | 232 | 22 | 书法字体生成 | 列级书法生成与识别的统一扩散框架 ✔ 主笔补入 |
| [guanhaisu/OBSD](https://github.com/guanhaisu/OBSD) | 232 | 13 | 书法字体生成（识别） | 用扩散模型释读甲骨文，ACL 2024 最佳论文。是识别不是创作 ✔ 主笔补入 |
| [EuphoriaYan/zi2zi-pytorch](https://github.com/EuphoriaYan/zi2zi-pytorch) | 218 | 46 | 书法字体生成 | zi2zi 的 PyTorch 实现，已归档 |
| [liuslnlp/CoupletAI](https://github.com/liuslnlp/CoupletAI) | 218 | 57 | 诗词生成 | CNN 加 Bi-LSTM 加注意力的对对联系统 |
| [youyuge34/Poems_generator_Keras](https://github.com/youyuge34/Poems_generator_Keras) | 210 | 66 | 诗词生成 | Keras 的 LSTM 写唐诗、藏头诗 |

再往下的论文代码和课程项目还有二十来个（清华九歌课题组的 StylisticPoetry 195 星、MixPoet 154 星，少样本字体生成的 LF-Font 191 星、MX-Font 188 星、VQ-Font 158 星、CF-Font 145 星，涂鸦转书法的 edges2calligraphy 132 星等），都不超过 200 星，不逐个列。

**不是 AI、但常被当成 AI 的**：[Gsllchb/Handright](https://github.com/Gsllchb/Handright)（2,239 星，已归档，BSD-3）用规则和随机扰动模拟手写，没有模型 ○；[hsfzxjy/handwriter.ttf](https://github.com/hsfzxjy/handwriter.ttf)（488 星）用 HarfBuzz 的 WASM 做手写合成；hanzi-writer 和 tegaki 见 §3。

**用 AI 做出来的字体成品**（属于 §3 和 §4，这里点一下）：朱雀仿宋的 README 称设计师直接用 AI 做设计；霞鹜臻楷后期由 AI 生成字形辅助补字；剔骨仿宋是骨架追踪加 pix2pix 生成的；汇文明朝体有人用扩散模型补了 1.6 万个缺字 ✔。

**数据集**：[wb14123/couplet-dataset](https://github.com/wb14123/couplet-dataset)（746 星，描述称 70 万条对联）、[THUNLP-AIPoet/Datasets](https://github.com/THUNLP-AIPoet/Datasets)（247 星）、[AI-FREE-Team/Traditional-Chinese-Handwriting-Dataset](https://github.com/AI-FREE-Team/Traditional-Chinese-Handwriting-Dataset)（235 星，繁体中文手写数据集）✔。

## 7. 三张榜放在一起看（判断）

这一节是主笔的判断，不是事实。要做"用 AI 写一首诗、再用古风字体呈现"的东西，三张榜各取一块就能拼起来：

1. **数据**用 chinese-poetry（§5 第 1 名），对联另加 couplet-dataset。
2. **生成**有两条路：要自己跑模型，用 GPT2-Chinese 的诗词权重或 seq2seq-couplet；嫌旧模型麻烦，就写提示词调通用大模型，再拿 §5 落榜表里的 cope 检查平仄格律。
3. **呈现**分两档：只要字体，取霞鹜文楷、马善政毛笔楷书或 §4 的小篆、云篆字体；要整页效果，看 ai-sfc 的春联排版、刘春霖小楷书房，或用 vRain 排成古籍刻本风格的直排电子书。
4. **再进一步**做视频，只有 hbg 一个现成的 Agent Skill 可参考。

## 8. 对子代理报告的更正

| 子代理的报告 | 复核结果 |
|---|---|
| 诗词榜第 9 名是 shici.puppylab.org（520 星），没有 PiPiName | **漏了 NanBox/PiPiName（724 星）**。它是从古诗文取名候选的工具，和已入榜的 gushi_namer 同类，主笔读 README 后排到第 9；shici.puppylab.org 降到第 10，weapp-poem 出榜 → §5 |
| 诗词落榜表没有 poems-db（450 星）等 | 主笔用"星数门槛"搜索补出 poems-db、hanzi-study、chinese-poetry-and-prose、poetry-source 四个，已补入落榜表 → §5 |
| "综合类只有 ai-sfc 一个像样项目" | **漏了 dvbs2000/liuchunlin-shufa（291 星）**，一个在线诗词书法生成系统。连同兼有毛笔字题写的 hbg，综合类是三个不是一个 → §1、§6 |
| AI 落榜表没有 SkyText（390 星）、UniCalli、OBSD 等 | 主笔补入四个；SkyText 星数只比第 10 名少 5 星 → §6 |
| 字体榜由子代理负责 | 子代理启动时被模型服务商的内容过滤拦截（报错码 1301，疑似误判），没有返回任何结果。主笔没有去绕这个过滤，改为自己做 → §3、§4 |

子代理报的 50 个仓库的星数、fork 数、推送日期、许可证，与主笔用 API 复核的结果一致（同日内星数相差 1 以内）。子代理引用的 README 内容，主笔抽了 16 个仓库亲自读过原文，全部对得上。

## 9. 汉字 × 3D 打印：GitHub 上现成的东西

这一节回答一个问题：想用不同的汉字做 3D 打印和图案编排，现在有多少现成的？答案是两头有、中间没有——字体、笔画数据、通用建模工具都在，"把汉字变成能打印的实体"这一步几乎没有现成项目。

| 项 | 说明 |
|---|---|
| 查什么 | 名字或描述里同时出现"汉字 / 中文 / 印章 / 活字 / 书法"和"3D / STL / 可打印"的仓库，再加上 §10.1 三条技术路线各自要用的原料和工具 |
| 不排 Top 10 | 够格的不到 10 个。分三组列：直接做汉字的、积木（原料与通用工具）、思路可借的相邻项目 |
| 不收录 | support-fins（1,186 星，给零件加打印支撑的通用工具，顺着它的中文版找到的）和 3d-printer-live（353 星，直播间观众触发打印机打头像，搜"3D打印"时出来的）。两个都和汉字无关 ✔ |
| 方法 | 主笔跑了 52 组搜索（关键词、`in:name,description` 限定词、单个 topic 和 topic 组合），复核 53 个仓库的 API 数据，读了 19 个仓库的 README。9 组搜索结果为空，包括"汉字 3D打印""活字 3D打印""印章 in:name"和英文的"hanzi 3d" ✔；命中最多的反而是 topic 组合，如 `3d-printing` 加 `font`、`writing`、`stencil`、`chinese`，以及 `lithophane`、`typography` 加 `stencil` |

### 9.1 直接做汉字的（按星数）

| 仓库 | Stars | forks | 建于 | 许可证 | 做什么 | 离 3D 打印还差什么 |
|---|---|---|---|---|---|---|
| [shanleiguang/vYinn](https://github.com/shanleiguang/vYinn) | 674 | 53 | 2025-06 | MIT | 中文古籍电子印章设计：阴文阳文、圆方椭圆印框，每个字可单独设字体大小、位置、变形比例、旋转，带做残和油墨效果。和 vRain（§3）是同一作者 ✔ | 出的是透明底 PNG，不出 3D 文件。要再走一步"位图 → 矢量 → 挤出" |
| [pengfexue2/pic2char](https://github.com/pengfexue2/pic2char) | 52 | 28 | 2019-01 | 无 | 用许多小图片拼成一个汉字，字形取自 HZK16 点阵字库 ✔ | 平面拼图，没有立体版 |
| [chentaoxing/chinaseal](https://github.com/chentaoxing/chinaseal) | 4 | 0 | 2026-08 | README 称 GPL-3.0-only | ChinaSeal，给刻石章用的印稿工具：1–9 字网格排版，三种读序（横排、传统竖读、回文环读），阳刻阴刻，水平镜像，毫米级矢量 PDF。内置霞鹜文楷、思源宋体、霞鹜小篆 ✔ | 输出 PDF 和 PNG，供打到纸上再上石。SVG 导出、最小线宽和间距的刻制安全检查，都列在待实现里 ✔ |
| [Schweik7/shadow-words](https://github.com/Schweik7/shadow-words) | 1 | 0 | 2026-09 | API 标 NOASSERTION | 影字：一个实体，两个方向的平行光各投出一组词。中文、英文、任意字体或 SVG 都行，导出 STL。默认字体是一款 OFL 的开源楷体（README 写作"霞鹭文楷 Mono"，当指霞鹜文楷）✔ | README 没写打印结果 |
| [sheilacraig/HanziSearcher](https://github.com/sheilacraig/HanziSearcher) | 1 | 0 | 2026-10 | 无 | 描述称：离线字库 103,047 字、部件检索、"汉字乐高拼字" ✔（仅读仓库描述，仓库没有 README） | 和 3D 的关系没写 |
| [xwnxzz/SilhouType-zh](https://github.com/xwnxzz/SilhouType-zh) | 0 | 0 | 2026-10 | MIT | 把文字沿着图片的轮廓排布，导出 SVG 或 1 mm 厚的 STL。内置 6 款中文字体，缺字会提示 ✔ | 上游 TechJeeper/SilhouType 也是 0 星，没有许可证 |
| [TANGXTONG1/text-bloom-model-editor](https://github.com/TANGXTONG1/text-bloom-model-editor) | 0 | 0 | 2026-07 | 代码 MIT，图案与示例模型 CC BY 4.0 | 字花：在浏览器里把中文、Logo、装饰图案做成彩色的、闭合的可打印 3MF，用于名牌、挂牌、钥匙牌 ✔ | README 没写默认用哪款中文字体 |
| [rayw-lab/handnote](https://github.com/rayw-lab/handnote) | 0 | 0 | 2026-11 | MIT | 不用字体，取每个字的笔画中线，逐笔加抖动写成手写 SVG，能导出"一笔一笔写出来"的动画；附带给 Agent 用的技能 ✔ | 只有 SVG 和动画，没有 3D |
| [fermionoid/hanzi-ambigrams](https://github.com/fermionoid/hanzi-ambigrams) | 0 | 0 | 2026-12 | MIT | 汉字双向字：一套笔画两个读法（水 / 火、悲 / 罪），可编辑，导出 SVG，附 750 对的基准测试 ✔ | 只有 SVG |

星数是 12-20 复核的。9 个里 7 个建于 2026 年下半年；星数最高的两个反而是旧的 ✔。

### 9.2 积木：原料与通用工具

**原料一：字体文件。** §3、§4 的字体，拿到 TTF 或 OTF 文件就能直接进建模软件。从古代来的那几款——齊伋體、九成宫欧楷、館閣楷、霞鹜篆书、云篆度人经——都是 OFL，拿去做实物的许可问题见 §13。多数仓库的文件格式主笔没有逐个核对（§14）。

**原料二：笔画数据。** hanzi-writer 和 makemeahanzi 在 §3 因为"不是字体"被另列；做 3D 打印时，它们按笔顺拆好的笔画正是要用的东西。

| 仓库 | Stars | forks | 建于 | 许可证 | 有什么 |
|---|---|---|---|---|---|
| [skishore/makemeahanzi](https://github.com/skishore/makemeahanzi) | 2,805 | 628 | 2015-10 | 字典是 LGPL-3.0，图形数据是文鼎公共许可证 | 9,000 多个常用简繁字。每个字有：按笔顺排列的笔画轮廓（SVG 路径，1024 × 1024 坐标）、笔画中线、IDS 拆字式、拼音、字源 ✔ |
| [KanjiVG/kanjivg](https://github.com/KanjiVG/kanjivg) | 1,438 | 242 | 2011-07 | API 标 NOASSERTION | 日文汉字的笔画矢量图 ✔（仅读仓库描述）。Zen Kaku Stencil 用它决定桥放在哪一笔 ✔ |
| [kfcd/chaizi](https://github.com/kfcd/chaizi) | 831 | 208 | 2015-09 | API 标 NOASSERTION | 漢語拆字字典 ✔（仅读仓库描述） |
| [chanind/hanzi-writer-data](https://github.com/chanind/hanzi-writer-data) | 788 | 281 | 2018-02 | 无许可证文件；README 称依文鼎公共许可证 | hanzi-writer（5,100 星）用的数据，出自 makemeahanzi，略有调整 ✔ |
| [parsimonhi/animCJK](https://github.com/parsimonhi/animCJK) | 488 | 94 | 2017-10 | 无 | 按笔顺画汉字、假名、谚文的 SVG 动画 ✔（仅读仓库描述） |
| [howl-anderson/hanzi_chaizi](https://github.com/howl-anderson/hanzi_chaizi) | 437 | 65 | 2018-11 | Apache-2.0 | 把汉字拆成偏旁部首的拆字库 ✔（仅读仓库描述） |

星数是 12-20 复核的；makemeahanzi 在 §3 另列表里是 12-18 的 2,802 星。

**通用工具。**

| 仓库 | Stars | forks | 建于 | 许可证 | 做什么 |
|---|---|---|---|---|---|
| [openscad/openscad](https://github.com/openscad/openscad) | 10,941 | 1,797 | 2010-11 | API 标 NOASSERTION | `text()` 把文字生成平面图形，`linear_extrude()` 拉高；`import()` 能读 SVG；`surface()` 把 PNG 的灰度转成高低 ✔（手册，原文见 §10.1） |
| [sameer/svg2gcode](https://github.com/sameer/svg2gcode) | 465 | 83 | 2019-04 | MIT | SVG 转笔式绘图机、激光的 G-code ✔（仅读仓库描述）。3D 打印机装上笔架也能当绘图机用（判断） |
| [btk/vectorizer](https://github.com/btk/vectorizer) | 429 | 53 | 2021-09 | MIT | 位图转 SVG ✔（仅读仓库描述）。碑帖、书法作业的照片可以走这条路 |
| [vycdev/Kromacut](https://github.com/vycdev/Kromacut) | 366 | 44 | 2025-09 | AGPL-3.0 | 把图片转成分层、换色的 3D 打印 ✔（仅读仓库描述） |
| [s1lentCommit/stl-ready-image](https://github.com/s1lentCommit/stl-ready-image) | 179 | 13 | 2023-01 | MIT | 把图片转成一面对光显像的 STL ✔（仅读仓库描述）。星 / fork 比 13.8 |
| [muldjord/lithomaker](https://github.com/muldjord/lithomaker) | 142 | 23 | 2021-11 | GPL-3.0 | 图片转透光浮雕，最后推送 2022-03 ✔（仅读仓库描述） |
| [rcalme/svg-to-stl](https://github.com/rcalme/svg-to-stl) | 114 | 26 | 2016-01 | MIT | SVG 路径转 STL ✔（仅读仓库描述） |

同类还有 lithofun（51 星）、colbrydi/Lithophane（43 星）、FreeCAD-Lithophane（37 星），最后推送都在四到七年前 ✔。OpenSCAD 在 19 文档里是 12-19 的 10,936 星。

### 9.3 思路可借的相邻项目（不是做汉字的）

| 仓库 | Stars | forks | 建于 | 许可证 | 做什么 | 借什么 |
|---|---|---|---|---|---|---|
| [cosmix/stencilizer](https://github.com/cosmix/stencilizer) | 7 | 1 | 2025-12 | MIT | 给任意 TTF / OTF 字体的封闭区域自动加桥，输出一个新的字体文件。README 没有提中文 ✔ | 孤岛问题的一种解法（§10.3） |
| [klxuyfk/zen-kaku-stencil](https://github.com/klxuyfk/zen-kaku-stencil) | 1 | 0 | 2026-11 | OFL-1.1 | 含 6,682 个汉字的日文镂空字体：桥放在笔画末端；在 SolidWorks 里按插入、分解、轮廓检查、挤出四步，验证了能输入的 7,734 字，全部通过 ✔ | 做好的带桥汉字字体；字高和线宽、桥宽的对照表（§10.3） |
| [Jinyu-Liu-Jinyu-Liu/Prompt2Print](https://github.com/Jinyu-Liu-Jinyu-Liu/Prompt2Print) | 1 | 0 | 2026-09 | API 标 NOASSERTION | AI 设计字形和底座，OpenSCAD 建 STL，16 道几何门槛加 PrusaSlicer 切片检查，不过就把结果当工单退给 AI 改。只接受 1–8 个 ASCII 字母 ✔ | "AI 提议，几何规则约束，人来选择"的流程（§11） |
| [alishadidw/emboss-stamp-maker](https://github.com/alishadidw/emboss-stamp-maker) | 0 | 0 | 2026-11 | MIT | 文字或 Logo 转成一体打印的压印印章，带一个 OpenSCAD 文件和滑杆。文字只支持拉丁和阿拉伯文 ✔ | 阴文、阳文、镜像的做法 |
| [18817384516/xiaoza](https://github.com/18817384516/xiaoza) | 0 | 0 | 2026-11 | MIT | 小造：中文界面的 AI + Blender 建模工作台，带打印网格检查，自述"早期版本" ✔ | 网格检查这一步 |
| [WhiskyBoss/movable-type-press](https://github.com/WhiskyBoss/movable-type-press) | 0 | 0 | 2026-12 | 无 | 活字印刷工坊：捡字排版、墨量与压力模型，体验活字压印 ✔（仅读仓库描述） | 活字排版的规则 |

**几点说明**

- **两头大、中间空。** 字体是万星级（霞鹜文楷 27,582），OpenSCAD 是万星级，位图转矢量是几百星；中间"把汉字变成可打印的实体"，导出 3D 文件的最高 1 星 ✔。
- **做汉字的都新、都小。** 9.1 的 9 个仓库里 7 个建于 2026 年下半年，6 个是 0–1 星。影字、SilhouType-zh、handnote、hanzi-ambigrams 的最后推送和建仓是同一天 ✔。
- **印稿这一步有人做完了，都停在平面。** ChinaSeal 做了读序、镜像、毫米级矢量 PDF，vYinn 做了阴文阳文、印框、逐字调整，出 PNG。差的只是"矢量 → 挤出"。
- **"AI 设计字形 + 程序校验"有人做了样板，但只做西文。** Prompt2Print 只接受 1–8 个 ASCII 字母 ✔。它的 16 道几何门槛具体查什么，主笔没有逐条读；从输入限制看，不会涉及汉字的孤岛（判断）。
- **搜索的教训。** 中文关键词不是空就是被堆砌关键词的大仓库淹没；把 `3d-printing` 和别的 topic 两两组合才找到大半。19 文档的结论"搜索会漏"在这里同样成立，而且更严重：这个方向上星数最高的相关仓库只有几百，`stars:>N` 门槛搜索帮不上忙。

## 10. 可能的结合方式（判断）

这一节是主笔的判断，不是事实。分三层：字怎么变成实体（三条技术路线，§10.1）、字和图案怎么编排（十种，§10.2）、绕不过去的两道结构问题（§10.3）。每一条都写明原料从哪来、有没有人做过类似的、卡在哪。所有做法主笔都没有打印验证过。

### 10.1 三条技术路线：字怎么变成实体

| 路线 | 怎么做 | 原料 | 现成的东西 | 最适合 | 卡在哪 |
|---|---|---|---|---|---|
| A 轮廓挤出 | 取字形的轮廓，垂直拉高几毫米 | §3、§4 的任何 TTF / OTF 字体；或者 SVG | OpenSCAD 几行代码（见下）；svg-to-stl；SilhouType-zh、Text Bloom、影字 | 名牌、印章、活字、诗牌 | 孤岛和细笔画（§10.3）；同一个字换一种字体，能不能打要重新看 |
| B 笔画扫掠 | 沿每一笔的中线"长出"一根有粗细的立体笔画，按笔顺编号 | makemeahanzi、hanzi-writer-data 的笔画轮廓和中线 | 平面有 handnote；3D 没有现成工具 | 笔画积木、按笔顺拼装、每种笔画一种颜色 | 楷体的提按只能近似；数据只出自文鼎的两款楷体；许可证是文鼎公共许可证（§13） |
| C 灰度浮雕 | 把一张字的图片按明暗转成凹凸：图上亮的地方做得薄，暗的地方做得厚；背光一照，薄处透光多就亮，显出原图 | §4 的碑帖字形、§6 AI 生成的书法、孩子自己写的字 | OpenSCAD 的 `surface()` 直接读 PNG；lithophane 类工具（37–366 星） | 透光灯牌、触觉字板 | 只留下明暗，笔锋受层高限制；出的是一张板，得不到可复用的字形 |

**OpenSCAD 手册原文**（主笔读了 Text 和 Importing Geometry 两页 ✔）：

- `text()`"creates text as a 2D geometric object, using fonts installed on the local system or provided as separate font file"。项目里的字体文件用 `use <路径>` 注册，"Supported font file formats are TrueType Fonts (*.ttf) and OpenType Fonts (*.otf)"。
- `direction` 可取 `"ttb"`（自上而下），就是竖排。"`text()` module doesn't support multi-line text"，多行要逐行调用。
- 自带的字体只有 Liberation Mono、Sans、Serif 三款西文字体，所以汉字一定要用系统字体或者注册字体文件（手册加判断）。
- "Text can be changed from a 2 dimensional object into a 3D object by using linear_extrude."
- `surface()`"reads Heightmap information from text or image files. It can read PNG files"，按亮度把灰度换成高度；`import()` 支持的平面格式里有 SVG。

路线 A 最短的样子是下面三行。**没有运行过**，语法照手册的示例写；字体文件名是霞鹜文楷 v1.530 发布包里的真实文件名 ✔，`font` 填的是字体名而不是文件名，以 OpenSCAD 字体列表里显示的为准：

```openscad
use <LXGWWenKai-Regular.ttf>                        // 注册字体：TTF 或 OTF
linear_extrude(3)                                   // 拉高 3 毫米
    text("永", size = 30, font = "LXGW WenKai");    // 字、字高、字体名
```

竖排只多一个参数：`text("床前明月光", direction = "ttb", size = 20, font = "LXGW WenKai")`。

路线 B 的数据也是现成的：makemeahanzi 的每笔轮廓是 SVG 路径数据，存成 SVG 文件就能 `import()` 后挤出成"每笔一片"；笔画中线是折线，要自己写成沿折线加粗的扫掠，这一步怎么做主笔没有验证。

### 10.2 十种编排：字和图案怎么排

1. **单字牌、书签、钥匙扣。** 一个字（自己的名字，或者"永"字）挤出两三毫米，底下带一块板，留一个挂孔。原料是 §3 的任何一款 OFL 字体，走路线 A。Text Bloom 做的就是这类（名牌、挂牌、钥匙牌）。这是最容易的起点，只会碰到细笔画问题。
2. **印章：阴文、阳文、镜像。** 笔画凸起的是阳文（朱文），只有笔画蘸到印泥，盖出来是红字；笔画凹下的是阴文（白文），盖出来是红底白字。印面必须左右镜像，盖出来才是正字。原料用霞鹜文楷、九成宫欧楷，或者霞鹜篆书、云篆度人经。ChinaSeal 把排印稿、读序、镜像做完了，vYinn 把阴文阳文和逐字调整做完了，都停在平面。卡在：小篆字体只有 200 余字（§4），选字受限；印面小，笔画要够粗。
3. **活字与捡字排版。** 每个字一块小方柱，顶面是反字凸起；做一套常用字，捡字、排版、刷印。要排的内容取自 chinese-poetry（§5），版式可以照 vRain 的木活字风格。活字的模型和印章是同一个，差别在数量。卡在：数量乘打印时间，06 文档 §8 说的"迭代感被拉断"在这里最重；3D 打印的活字能不能直接刷墨，没有核实。
4. **一个字的一排或一摞。** 同一个字做好几片，排成一条，或者叠成一摞。比的是时代：从甲骨文、小篆到繁体、简体，§4 的"一个字的一生"就是按这个顺序排的；字鉴的描述里还有金文、简帛、隶书。也可以比字体：齊伋體、朱雀仿宋、霞鹜文楷、九成宫欧楷各做一片，这几种都是字体仓库。卡在：甲骨文的资源主笔没看到字体文件，是图片就要先矢量化；各片字形的大小、重心不一，要逐片调位置。
5. **笔画积木和部件拼字。** 一个字的每一笔（或者每个偏旁）各打一块，按笔顺拼起来；也可以拿若干偏旁混搭，拼一个"新字"。原料是 makemeahanzi 按笔顺拆好的笔画和 IDS 拆字式，走路线 B。这是十种里学习内容最多的一种：笔顺、偏旁、左右上下包围的结构，拼错了字就站不住。卡在：3D 没有现成工具，要自己把笔画变成立体；许可证是文鼎公共许可证（§13）。
6. **诗词牌：竖排、环读、藏头。** 一首诗做成一块浮雕牌。OpenSCAD 的 `direction = "ttb"` 就是竖排；ChinaSeal 的"回文环读"可以排成环形；藏头诗把每行第一个字做高一级，或者换一种颜色。内容取自 chinese-poetry，格律拿 cope 检查（§7）。卡在：`text()` 不支持多行，要逐行写；一首七绝 28 个字，牌子不够大，每个字就只有一厘米上下。
7. **字拼图和字阵。** 四种排法。字沿轮廓排：一首诗沿着山或灯笼的轮廓绕一圈（SilhouType-zh）。图拼字：用许多小图片拼出一个大字（pic2char）。字拼字：大字由许多小字铺满，小字的高低跟着一张图渐变（路线 C）。字阵：同一个字重复排满一块板，当底纹。前两种有平面版，后两种没有找到现成工具。
8. **一字两读和影字。** 一套笔画两个读法：把"水"上下翻过来看是"火"，把"悲"倒过来看是"罪"（hanzi-ambigrams）。或者一个实体在两个方向的光下投出两组词：阴和阳、春夏和秋冬（影字，导出 STL）。卡在：两个读法共用笔画，字形会走样。hanzi-ambigrams 自己的基准里，750 对里两种识别器都认出来的只有 127 对 ✔。
9. **透光诗牌和多色分层。** 把碑帖、书法作业或者 AI 生成的字（§6）按灰度转成凹凸，打成薄板，背后一照就显出字；分层换色就是彩色牌子。原料是一张图，走路线 C。工具是现成的（lithophane 类、OpenSCAD 的 `surface()`、Text Bloom 的四个色区）。卡在：只留得下明暗；白料的透光效果没有核实。
10. **字配纹样。** 字做主体，底板镂空回纹、云纹，或者底板换一种颜色。纹样可以取 20 文档 §13 提到的素材：quietstudio-pro 的 104 个可平铺 SVG（CC-BY-4.0）。卡在：dososo 那套图录是 CC BY-NC 4.0，不能商用；纹样的线条细，镂空时打不出来。

### 10.3 两道绕不过去的坎：孤岛和细笔画

字能不能打出来，取决于字形结构，和字体好不好看无关。Zen Kaku Stencil 的 README 开头讲的就是这件事：从板上切出字来，口、日、田、B 这类封闭形状的内侧会失去支撑掉下来（主笔从日文意译）✔。

**第一道：孤岛和散件。** 汉字里有两种结构会出事（判断）：

- **孤岛**：一个部件被别的笔画整个围住，和外框不相连。"回""国""园""图"是全包围结构，里面那一块是孤岛。
- **散件**：整个字由互不相接的几块组成。"三""川""八"是几笔互不相连，"品""森"是几个部件互不相连。

同样是带孤岛、带散件的字，做法不同，结果不同：

| 做法 | 孤岛、散件会怎样 | 怎么办 |
|---|---|---|
| 阳文带底板（字凸起） | 都连在底板上，不会掉 | 最稳。印章、名牌、活字都这样做 |
| 阴文带底板（字凹下） | 不掉块 | 细笔画的凹槽要够宽，否则打不出来，字就缺笔 |
| 镂空板、不带底板的薄片 | 孤岛掉落，散件分开 | 加桥，或者避开全包围、多部件的字 |

加桥的做法有现成参考。stencilizer 能给任意字体自动加桥，对汉字的效果没有验证。Zen Kaku Stencil 是做好的带桥汉字字体：桥尽量放在笔画末端，"口"的右竖不到底就停，"日"的中间横碰不到右竖，读起来最不碍事（主笔从日文概括）✔。

**第二道：细笔画。** 常见喷嘴是 0.4 毫米，壁厚要够两根线宽才打得实——这是经验值，主笔没有实测 ?。字越小，同样的笔画越细。Zen Kaku Stencil 给了它自己那款黑体的实测对照 ✔：

| 字高 | 线宽 | 桥宽 | 笔画多的字的最小桥 |
|---|---|---|---|
| 10 mm | 1.0 mm | 0.9 mm | 约 0.4 mm |
| 20 mm | 1.9 mm | 1.7 mm | 约 0.9 mm |
| 50 mm | 4.8 mm | 4.3 mm | 约 2.1 mm |

这是一款黑体的数据。楷体、宋体的横更细，小篆接近线条，同样的字高要再放大才打得出来（判断）。所以要保留历史字体的笔画特征，字就只能做大：印章、名牌上的字要按厘米算，没法按毫米算（判断）。

## 11. 怎么落到动手学习上（判断）

这一节也是主笔的判断。它接的是 [06 号文档](./06-maker-3d-printing.md)的两条结论：打印一个现成模型学不到东西，关键在设计、试错、迭代、讲解；AI 最合适的位置是写参数化建模代码，让孩子读和改，而不是文生 3D。

### 11.1 汉字天然适合改参数

06 文档循环的第 ③ 步设想过"一段 OpenSCAD，只有 5–8 个参数有注释"，汉字正好给得出：一段十几行的 OpenSCAD，参数就是下面这张表。

| 参数 | 改它的时候会碰到什么 | 顺带学到的 |
|---|---|---|
| 字 | 这个字在字体里有没有？是全包围还是多部件？ | 收字量；字形结构 |
| 字体 | 同一个字，楷、宋、篆差在哪？哪一款最细？ | 字体史（§3、§4） |
| 阴文、阳文 | 哪一种盖出来是红字？ | 朱文、白文 |
| 镜像 | 不镜像盖出来是什么样？ | 印章和活字为什么要刻反字 |
| 字高 | 缩到多小笔画会断？ | 比例；最小可打印尺寸 |
| 厚度、底板 | 多薄立不住、会翘？ | 强度；打印时间 |
| 横排、竖排、环读 | 古书为什么从上往下、从右往左？ | 版式（vRain） |
| 桥宽 | "回"字中间那块怎么连住？缺口留在哪最不碍事？ | stencil 的原理 |

06 文档强调"每一步都有可以交给代码或实物来判定对错的地方"。汉字 × 3D 打印的校验点很直接：印章盖出来是正字还是反字，一盖就知道；活字够不够用，捡一遍就知道；"回"字中间那块掉不掉，打出来就知道。

### 11.2 AI 在每一环的位置

| 环节 | AI 做什么 | 现成的参考 | 注意 |
|---|---|---|---|
| 出内容 | 选诗、写诗、检查格律 | §5、§7；cope | 数据出处的风险见 §13 |
| 出字形 | 生成风格的字形或书法，再矢量化 | §6 的 zi2zi、FontDiffuser、UniCalli | 它们的输出格式主笔没有核对；是图片就要走路线 C 或者先矢量化 |
| 写模板 | 写一段带参数的 OpenSCAD | 19 文档 §4 的 text-to-cad，§5 的 Kiln、print3d；Prompt2Print | 这几个里没有一个懂汉字的结构问题，门槛要自己写 |
| 筛掉打不出来的 | 检查孤岛、最小笔画、镜像、收字量 | Prompt2Print 的几何门槛：不过就把结果当工单退回 AI 改 | 它只做西文，汉字的门槛得另写 |
| 打印、监控 | 只读监控、失败检测 | 19 文档 §5 的 Obico、PrintGuard | 06 文档 §6：控制权留给人 |
| 讲解 | 当"装傻的 AI 同学"，听孩子讲这个字的演变 | — | 06 文档 §6 循环的第 ⑦ 步 |

### 11.3 先做哪三个

按"现成程度 × 学习内容"排，主笔的建议是：

1. **印章。** 路线 A，编排 2。一段模板、一块板，盖一下就知道对错。阴文阳文、镜像、读序三件事都在里面。
2. **一个字的一排。** 编排 4。直接用上 §3、§4 的历史字体，这是别的 3D 打印课没有的东西。先用都有字体文件的几款比字体，再比时代。
3. **笔画积木。** 路线 B，编排 5。数据是现成的，3D 这一步是空白，要自己写。学习内容最多，也最值得做成一个开源小工具。

不建议先做的两个：活字套装（打印量大，会撞上 06 文档 §8 的时间落差）；字配纹样（细线打不出来，素材的许可要逐个看）。

07 文档的 49 个分龄项目里没有一个是做汉字的（按"文字、中文、刻、印章、活字、字帖、书法"七个词查，没有命中）✔；06 文档 §7 的跨学科项目表里，"艺术"一行写的是"本轮未专项检索" ✔。§10.2 的十种编排可以补这两个空。安全沿用 06 文档 §4：用 PLA，机器放通风处，小学生在成人看管下使用。

## 12. 难点与现实差异

1. **星数和历史价值不相关。** 霞鹜文楷 2.7 万星是现代设计；真正从明代刻本来的齐伋体 1,707 星；据欧阳询宋拓本做的九成宫欧楷只有 14 星，刚建一天 ✔。
2. **字体仓库的星 / fork 比普遍偏高。** 霞鹜系列在 30–130 之间，朱雀仿宋 60，铁蒺藜体 106。这和 13、14 号文档里识别出的刷星仓库形态一样，但更像另一个原因：用字体的人去发布页下载文件，不会 fork 代码。主笔没有据此移除任何仓库，只如实标注。判断依据：同一作者的全部字体都在 30 以上，是这类仓库的整体特征，不是某一个仓库的孤立异常 ✔。
3. **GitHub 的中文关键词搜索被"关键词堆砌"污染。** 搜"中文字体"或"书法字体"，排第一的是一个 NLP 词库和一个书单仓库，描述里塞了几百个词。改用"只匹配仓库名和描述"的限定词、topic 搜索和"星数门槛"搜索之后才找到真正的候选 ✔。
4. **古文字项目都新、都小。** 馆阁楷、云篆、九成宫欧楷、一个字的一生都是 2026 年下半年建的；霞鹜篆书自己公告"完成后不再维护" ✔。
5. **AI 诗词项目多停在旧技术栈。** 2017–2019 年的仓库依赖 TensorFlow 1.x 和 Python 3.6 ✔。2026 年的新东西换成了另一种形态：Agent Skill 编排（hbg）和网页版书法生成（刘春霖小楷书房）。
6. **"AI 创作"的边界要先说清。** 按"有没有模型"划，Handright 出局；按"是否专门为诗词做的"划，GPT2-Chinese、transformer-xl-chinese、SkyChat 三个通用模型都该出局。本篇取前一种划法，并在表里逐行标注 ✔。
7. **没有找到"诗词转音乐"的开源仓库。** 子代理 46 组搜索和主笔的补搜都没有 ✔。
8. **汉字 × 3D 打印的开源工具两头大、中间空。** 字体是万星级，OpenSCAD 是万星级，位图转矢量 429 星；中间"把汉字变成可打印的实体"，导出 3D 文件的最高 1 星 ✔（§9）。
9. **字能不能打出来，取决于字形结构。** 全包围的字有孤岛，多部件的字是散件；阳文带底板几乎都能打，镂空和不带底板要加桥或者换字。细笔画在小字上先断，带桥字体自己给的对照表里，字高 10 毫米时笔画多的字最小桥只有约 0.4 毫米 ✔（§10.3；哪一种做法稳是判断）。
10. **现成的带桥汉字字体只找到一款，是日文的。** Zen Kaku Stencil 收 6,682 个汉字；它对中国大陆简化字的覆盖情况没有核 ?；它是黑体，不是 §3、§4 的历史字体 ✔。
11. **古文字里做成字体文件的只有小篆和云篆。** 甲骨文、金文在 §4 里只有对照表和检索应用，没有字体 ✔（按 §4 所读的描述）。想做"甲骨文到楷书"的演变条，最老的那一环反而最难做（判断）。

## 13. 中国特殊情况

- **有的字体项目往国内平台迁。** 文津宋体的 README 写明 v2.000 版之后改在 Gitee 仓库继续更新；朱雀仿宋提供了 AtomGit 镜像 ✔。只看 GitHub 星数会低估它们的实际使用量（判断）。
- **繁简字形标准是选字体的第一道筛子。** 芫荽是台湾繁体，文津宋体按中国大陆标准，一點明體用"传承字形"，飞花宋体把花园明朝改成大陆规范字形 ✔。
- **授权要看清。** 多数字体是 OFL；wordshub/free-font 合集本身没有许可证文件，里面各字体授权不同；飞花宋体、玄冬楷书、甲骨文对照表仓库没有许可证文件；刘春霖小楷书房声明个人免费、商用收费 ✔。霞鹜篆书公告保留字体名称权 ✔。
- **起名类工具带着命理成分。** PiPiName 按三才五格筛笔画，gushi_namer 只按诗文出处；前者自己在 README 里声明不承诺命理正确性 ✔。
- **爬来的数据有出处风险。** poems-db 的 README 说数据来自古诗文网，chinese-poetry 说"数据来源于互联网" ✔。商用前要自己判断（判断）。
- **OFL 字体拿去做实物，许可证官方明文允许。** OFL FAQ 把"3D-printed/laser-cut shapes, sculptures, rubber stamps, cookie cutters and lead type"列为不需要额外许可的用途，并写明成品仍是制作者自己的作品 ✔。§3、§4 的霞鹜文楷、齊伋體、九成宫欧楷、館閣楷、霞鹜篆书、云篆度人经，以及 §9.3 的 Zen Kaku Stencil，都是 OFL ✔。FAQ 还有一条：AI 工具拿 OFL 字体做设计，只要产物不是字体，就算正常使用 ✔。
- **改了字体再发出去是另一回事。** 用 stencilizer 给字体加桥，得到的是修改版：要继续用 OFL，并且不能沿用保留字体名。霞鹜文楷的 OFL.txt 第一行保留了"霞鹜""霞鶩""落霞孤鹜""落霞孤鶩""LXGW"五个名字；附加许可只放行两种情况：没改源码只是重新编译的，和只为网页字体做的子集化与格式转换 ✔。加桥不在其中，不能叫"霞鹜文楷"（判断）。
- **笔画数据不是 OFL。** makemeahanzi 的图形数据来自文鼎 1999 年以 Arphic Public License 发布的两款楷体 ✔。这份许可证允许原样分发；改了再分发，要写明改了什么，并以同一许可证开放 ✔。主笔没有在原文里找到像 OFL 那样、写明用字体做出来的东西不受本许可证约束的条款。拿它做要商用的模型文件，先要自己判断（判断）。
- **商业字库不要碰。** ChinaSeal 默认隐藏"可能有商用风险的系统字体"，点名方正、汉仪、华文、华康、文鼎、蒙纳 ✔；§3 另列的 wordshub/free-font 合集里就收着方正楷体、方正仿宋 ✔。
- **国内平台。** ChinaSeal 的发布包提供 AtomGit 镜像，字体下载在 GitHub 和 AtomGit 之间自动切换 ✔。SilhouType-zh 的字体取自 fontsource 的 CDN，是子集化的网页字体，只覆盖汉字区的 27%–35% ✔。

## 14. 未能核实的部分

1. 各仓库是否真能跑起来、依赖是否还能装上：全部没有运行验证。2017–2019 年的 TF 1.x 项目尤其存疑。
2. GPT2-Chinese、transformer-xl-chinese、tensorflow_poems、Chinese_poem_generator 是否提供预训练权重：GPT2-Chinese 的 README 明确有诗词和对联两个模型 ✔；其余是子代理的说法（○）。
3. 字体的收字量和文件格式：只有 README 里写了的才照抄（剔骨仿宋约 13,000 字形、馆阁楷 20,992 字、九成宫欧楷 12,222 字形、云篆 4,616 个字形），其余未核。
4. 清华"九歌"系统本体未开源、华为"乐府"没有开源仓库：子代理的结论（○）。
5. 思源宋体、LxgwNeoZhiSong、开元小篆的许可证：API 只返回 NOASSERTION，主笔没有打开许可证文件。
6. 是否还有漏网的仓库：GitHub 搜索按词匹配，换一个叫法就可能漏；主笔补了 80 多组搜索，Poetry 一类描述里不带"诗词"字样的仓库只能靠 topic 和星数门槛兜底。
7. §9 列的工具都没有安装、没有运行；§10.1 的三行代码没有跑过（本机只有切片软件，没有 OpenSCAD）。
8. stencilizer 对汉字的效果；各透光浮雕工具的成品质量；影字、Text Bloom 打出来是什么样。
9. Zen Kaku Stencil 对中国大陆简化字的覆盖率：README 没有提。
10. 文鼎公共许可证怎么看待"用笔画数据生成的 3D 模型文件"；§4 各字形资源能不能导出矢量或字体。
11. 约 0.4 毫米的桥在常见的 0.4 毫米喷嘴机器上能不能稳定打出；"壁厚要够两根线宽"是经验值。
12. 3D 打印的活字能不能直接刷墨印在纸上。
13. 没有检索 Gitee 和模型库网站（MakerWorld、Printables、Thingiverse）；"汉字 + 3D 打印"的学校课程和课堂案例也没有查（当天网页搜索到了使用上限）。"没查"不等于"没有"。
