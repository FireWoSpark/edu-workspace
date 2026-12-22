# 27 · 视频制作：通用工具、AI 技能、AI 工作室三张 Top 10，以及怎么选

> 调研日：2026-12-21。回答三个问题：做视频的通用工具有哪些 Top 10 仓库；给 AI 用的视频制作技能 Top 10；按现在 AI 的水平，能做视频的开源 Studio Top 10。最后把三张榜放在一起比较，给出推荐。
> 方法：主笔直接完成。73 组 GitHub 检索（63 组仓库搜索、10 组代码搜索）得到 1,001 个候选仓库，挑 106 个入围，逐个用仓库接口复核星数、fork、最后推送、建仓日期、许可证；其中 40 个读了 README 开头，31 个数了 SKILL.md，17 个技能读了 SKILL.md 的 description 原文。没有安装、没有运行任何工具；README 里的样片和"最低配置"都是作者的自述，没有验证。
> 证据标注：`✔` 主笔直接读到原文；`○` 只看了摘要或检索结果；`?` 未核实。标"判断"的是主笔的意见。原始数据在 [data/video-making/](./data/video-making/README.md)，脚本在 [playbook/](./playbook/README.md)。
> 增补（2026-12-22）：本篇的三张榜漏了 OpenCut-app/OpenCut（自称"开源剪映"；2026-12-22 复核是 100,832 星、MIT，主仓库在从头重写，README 让今天去用已经归档的旧版 `opencut-classic`）。按星数它会排在本篇通用工具榜的最前面；这里不改原榜，只作说明。演唱会现场视频这类特殊素材怎么剪、怎么并进 `oil-oil/video-editor` 技能，以及来文点名的几个开源剪辑器（OpenCut、OpenCut-AI、Concat、WeftCut、ReelTerminal、OpenCreator）的逐个核对，见 [33 文档](./33-live-concert-video-editing-plan-video-editor-and-top-10.md)。

## 1. 结论先行

1. **做视频现在分两条技术路线，三张榜也分成两半。** 一条是"用代码画"：Remotion、HyperFrames、Manim、Motion Canvas 把代码渲染成 MP4，画面确定、能逐帧改、几乎不花钱；另一条是"用模型生成"：ComfyUI、InvokeAI、WanGP 在本地跑开源视频模型，或者由工作室带着你自己的 API key 去调 Seedance、Kling、Veo 这类接口。两条线各有明显的短板：代码画不出实拍感的画面，模型生成慢、贵、镜头之间难保持一致 ✔（后一句是判断，依据见 §6.2）。
2. **2026 年的新变化是"技能"成了主要的交付形态。** 主笔读过的 README 里，2026 年新建的入围仓库多数写着给编码 agent 用，或者直接带 SKILL.md：Remotion 自己的 README 把"让 agent 把你的想法做成视频"列在第一种用法，HyperFrames 自称"给人和 agent 的视频编辑器"，Hypit、video-use、brag 这些仓库的主体就是一个 SKILL.md ✔。
3. **通用工具榜**（不靠 AI 也能做）：3b1b/manim（97,978 星）、Remotion（80,620）、FFmpeg（70,028）、LosslessCut（47,368）、Manim 社区版（44,605）、Recordly（38,659）、Concat（28,805）、ScreenToGif（28,101）、Cap（26,905）、Motion Canvas（21,447）。专业的非线剪辑器在 GitHub 上星数反而不高：FilmCraft 20,169 排第 11，Shotcut 16,008，Kdenlive 6,359 ✔。
4. **AI 工作室榜**：ComfyUI（152,255）、MoneyPrinterTurbo（150,057）、HyperFrames（111,209）、OpenMontage（90,080）、Open-Generative-AI（39,619）、MoneyPrinterV2（32,751）、Pixelle-Video（31,022）、InvokeAI（29,403）、Toonflow（24,934）、OpenMotion（20,497）。第 5 名开源的只是界面，模型走一家商业接口；第 7 名已经半年没有推送 ✔。
5. **AI 技能榜**（按技能所在仓库的星数）：hyperframes（111,209）、hypit（33,272）、video-use（32,598）、lemo-opuscar（31,441）、video-shotcraft（28,147）、brag（24,612）、rea-video（20,729）、ffmpeg-skill（18,209）、directing-stickman-videos（12,914）、Remotion 官方技能集（9,893）✔。
6. **"开源"的成色差别很大，选之前先看许可证。** Remotion 是"源码可见"：个人和小公司免费，大公司要买公司许可 ✔；Hypit 的许可不许做多租户服务，也不许商业再分发 ✔；Palmier Pro 从 0.7.6 之后的版本改成了专有软件 ✔；HyperFrames 是 Apache-2.0，README 里特意写明"没有按次渲染费，也没有商用门槛" ✔。
7. **推荐（判断）。** 一个已经在用编码 agent 的团队，首选 HyperFrames（应用加技能）当主力，Remotion 官方技能当备选底座，ffmpeg-skill 处理已有素材；需要写实画面的镜头时，在上面接 OpenMontage（自带 key，不给 key 也能出片）或者 ComfyUI 加开源模型。理由和别的场景见 §7。
8. **星数只能当热度看。** 这一批仓库大多建号不到一年，HyperFrames 9 个月 11 万星。加星时间的接口取不到（404），只能看星和 fork 的比例；比例异常的两个（FilmCraft 2.5、fframes 25.9）都单独查过，见 §8。

## 2. 口径

| 项 | 说明 |
|---|---|
| 通用工具 | 不靠生成式 AI 也能走完主流程、主业是做出一条视频的软件或库：剪辑、录屏、裁剪、用代码画动画 |
| AI 工作室 | 以 AI 为核心、从想法或素材到成片的完整应用，能自己部署或在自己机器上运行。只发模型权重的仓库不算，另列为背景 |
| 技能 | 仓库的主要交付物是给编码 agent 用的 SKILL.md（一个或一组）。应用自带的内置技能不进技能榜，只在应用那一行注明 |
| 排序 | 组内按 GitHub 星数从高到低。星数、fork、最后推送、建仓日期都是 2026-12-21 用仓库接口取的 ✔ |
| 一个仓库出现在两张榜 | 按它真实的形态归类。两头都占的（HyperFrames）两张榜都列，并注明 |
| 不进榜 | 主业不是做视频的（画架构图、配音、下载、字幕翻译、长视频切片）列在"落榜与周边"。半年以上没有推送、没有许可证文件的，注明，但不因此挪出名次 |
| 没做的 | 没有安装、没有运行。没有读各仓库 SKILL.md 的正文流程，只读了开头的 description |

## 3. 第一张榜：制作视频的通用工具 Top 10

| 名次 | 仓库 | 星 | fork | 最后推送 | 建仓 | 许可 | 做什么 |
|---|---|---|---|---|---|---|---|
| 1 | [3b1b/manim](https://github.com/3b1b/manim) | 97,978 | 8,051 | 2026-09-09 | 2015-03 | MIT | 3Blue1Brown 的作者写的数学讲解动画引擎，用 Python。这个版本的包名是 `manimgl` |
| 2 | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 80,620 | 7,108 | 2026-12-20 | 2020-06 | Remotion License | 用 React 做视频。README 列了三种用法：让 agent 做、像剪辑器一样交互地做、写代码做 |
| 3 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | 70,028 | 15,069 | 2026-12-21 | 2011-04 | LGPL-2.1+，部分可选组件 GPL-2.0+ | 官方代码仓库的镜像。榜上几乎每个工具的底座 |
| 4 | [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | 47,368 | 2,457 | 2026-12-16 | 2016-10 | GPL-2.0 | 无损裁剪和切割的 FFmpeg 图形界面，适合先粗剪相机、无人机拍的大文件 |
| 5 | [ManimCommunity/manim](https://github.com/ManimCommunity/manim) | 44,605 | 3,689 | 2026-12-21 | 2020-05 | MIT | 社区维护的 Manim，包名 `manim`，从 3b1b/manim 分出来 |
| 6 | [webadderallorg/Recordly](https://github.com/webadderallorg/Recordly) | 38,659 | 3,224 | 2026-12-20 | 2026-03 | AGPL-3.0 | 录屏做演示视频，录完自动加效果。字幕模型下载后在本机运行 |
| 7 | [jub0t/Concat](https://github.com/jub0t/Concat) | 28,805 | 3,519 | 2026-12-20 | 2026-08 | AGPL-3.0 | 自称开源版 CapCut。自动字幕、人声分离、文字转语音、抠像、关键帧；模型下载一次后离线用 |
| 8 | [NickeManarin/ScreenToGif](https://github.com/NickeManarin/ScreenToGif) | 28,101 | 2,398 | 2026-12-19 | 2016-08 | MS-PL | 录屏存成 GIF 或视频。需要 .NET 桌面运行时，也就是 Windows 软件（判断） |
| 9 | [CapSoftware/Cap](https://github.com/CapSoftware/Cap) | 26,905 | 2,688 | 2026-12-20 | 2023-11 | AGPL-3.0，采集模块 MIT | 自称开源版 Loom。录屏、本地剪辑、分享链接、字幕、评论 |
| 10 | [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 21,447 | 1,091 | 2026-07-02 | 2022-08 | MIT | TypeScript 库加编辑器，做矢量讲解动画，并和旁白对齐 |

每一行的"做什么"都来自 README 开头 ✔。几处要留意的：

- **两个 Manim 是同源的。** 原作者的 3b1b/manim 从 2026-09 之后没有推送，社区版每天都在更新 ✔。新项目用社区版更稳妥（判断）。
- **Remotion 已经不是"只写代码"的工具。** README 的三种用法里，第一种是"用你的 agent 把想法做成视频"，第二种是"像普通视频编辑器一样编辑和做动画" ✔。它另有一个官方技能仓库，排在技能榜第 10。
- **Remotion 的许可不是标准开源许可。** LICENSE.md 写着：个人和小公司可以免费用，包括商用；大一些的公司要买公司许可。同一份文件还说 5.0 版的许可会"略微调整" ✔。小公司的门槛是几人，主笔只读到这一段，没有读细则 ?。
- **录屏类的三家**（Recordly、ScreenToGif、Cap）走的是"录下来直接能发"的路线。Recordly 的"自动找出画面里的邮箱、电话、人脸并打码"功能，要桌面版许可或云订阅才能审核和加遮罩 ✔。
- **FFmpeg 的星数是镜像仓库的。** 代码在 git.ffmpeg.org，GitHub 上这份只是同步，星数说明的是人气，不是协作 ✔（描述里写着 Mirror）。

### 3.1 落榜与周边

| 仓库 | 星 | 最后推送 | 为什么不在前十 |
|---|---|---|---|
| [chidiwilliams/buzz](https://github.com/chidiwilliams/buzz) | 23,573 | 2026-12-21 | 转录和翻译音视频，不产视频。按星数它本来排第 9 |
| [storytold/filmcraft](https://github.com/storytold/filmcraft) | 20,169 | 2026-12-20 | 专业非线剪辑器，macOS、Windows、Linux 都有原生版。按星数排第 11；fork 有 7,934 个，比例异常，见 §8 |
| [wulkano/Kap](https://github.com/wulkano/Kap) | 19,455 | 2024-11-12 | 录屏；两年没有推送 |
| [alyssaxuu/screenity](https://github.com/alyssaxuu/screenity) | 19,112 | 2026-11-25 | 浏览器里的录屏插件 |
| [WEIFENG2333/VideoCaptioner](https://github.com/WEIFENG2333/VideoCaptioner) | 16,834 | 2026-09-12 | 字幕工具（卡卡字幕助手），带命令行、桌面版和 Claude Code 技能 |
| [mltframework/shotcut](https://github.com/mltframework/shotcut)、[KDE/kdenlive](https://github.com/KDE/kdenlive)、[OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt)、[olive-editor/olive](https://github.com/olive-editor/olive) | 16,008、6,359、6,962、9,174 | 都在更新，Olive 停在 2024-12 | 四个传统的非线剪辑器，都是 GPL |
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit)、[modelscope/FunClip](https://github.com/modelscope/FunClip) | 15,404、6,720 | 都在更新 | 字幕。FunClip 是 ModelScope 官方的：用 FunASR 转录、生成字幕，再让大模型帮着裁剪 |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | 15,371 | 2026-08-26 | 用 Python 剪视频的库 |
| [palmier-io/palmier-pro](https://github.com/palmier-io/palmier-pro) | 14,874 | 2026-12-17 | 自称"为 AI 而做的" macOS 编辑器，支持 MCP。README 写明：0.7.6 之后的二进制是专有软件，旧源码留在 `last-gpl-source` 分支 |
| [getopenscreen/openscreen](https://github.com/getopenscreen/openscreen) | 9,777 | 2026-12-20 | 录屏，Screen Studio 那一类。README 说个人和商用都免费，没有付费墙；带一个做演示视频的技能 |
| [mli/autocut](https://github.com/mli/autocut) | 7,887 | 2026-12-21 | 按字幕文本剪视频 |
| [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes) | 7,389 | 2026-12-19 | 代码渲染视频的框架，README 让人"从一个技能开始，让你的 AI agent 做点东西"。星和 fork 的比例异常，见 §8 |
| [Augani/openreel-video](https://github.com/Augani/openreel-video)、[WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)、[GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft)、[nexu-io/html-video](https://github.com/nexu-io/html-video) | 6,841、6,533、5,330、5,039 | 都在更新 | 浏览器剪辑、自动剪掉静音、生成剪映草稿、给编码 agent 的 HTML 视频模板 |
| [mifi/editly](https://github.com/mifi/editly) | 5,685 | 2025-05-12 | 命令行做视频，一年半没有推送 |
| juliangarnier/anime | 76,230 ○ | — | 检索带进来的网页动画库，不输出视频文件（只看了描述，没有单独复核） |

## 4. 第二张榜：AI 视频工作室 Top 10（开源）

| 名次 | 仓库 | 星 | fork | 最后推送 | 建仓 | 许可 | 做什么 |
|---|---|---|---|---|---|---|---|
| 1 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | 152,255 | 18,364 | 2026-12-21 | 2023-01 | GPL-3.0 | 节点式的 AI 生成引擎，在自己机器上跑开源的图像、视频模型。有 Windows、Linux、macOS 桌面版 |
| 2 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 150,057 | 24,261 | 2026-12-21 | 2024-03 | MIT | 给一个主题，自动写脚本、配素材、生成字幕和背景音乐，合成短视频。中文项目 |
| 3 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 111,209 | 10,404 | 2026-12-21 | 2026-03 | Apache-2.0 | HeyGen 的"给人和 agent 的视频编辑器"。底层是把 HTML、CSS、JavaScript 渲染成 MP4 的框架。也进技能榜第 1 |
| 4 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 90,080 | 12,338 | 2026-12-18 | 2026-03 | AGPL-3.0 | 把 AI 编程助手变成"完整的视频制作工作室"：agent 负责调研、写脚本、生成素材、剪辑、合成。仓库里有 141 个 SKILL.md |
| 5 | [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) | 39,619 | 7,630 | 2026-12-20 | 2023-05 | MIT | 自称"不设内容过滤"的 AI 视频平台的开源替代，600 多个模型、14 个 studio。README 写着 Powered by MuAPI：开源的是界面，模型走这家商业接口 |
| 6 | [FujiwaraChoki/MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) | 32,751 | 3,490 | 2026-09-15 | 2024-02 | AGPL-3.0 | MoneyPrinter 的重写版，要 Python 3.12。功能表里还有 Twitter 机器人、YouTube Shorts 自动发布 |
| 7 | [ATH-MaaS/Pixelle-Video](https://github.com/ATH-MaaS/Pixelle-Video) | 31,022 | 4,473 | 2026-06-14 | 2025-11 | Apache-2.0 | 中文项目"AI 全自动短视频引擎"：主题变成文案、配图或视频、配音、背景音乐，再合成。半年没有推送 |
| 8 | [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | 29,403 | 3,182 | 2026-12-21 | 2022-08 | Apache-2.0 | 在自己硬件上跑的"创作引擎"：生成图像和视频、分层画布、节点工作流。支持 NVIDIA、AMD、Intel Arc、Apple Silicon |
| 9 | [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) | 24,934 | 4,564 | 2026-12-19 | 2026-01 | MIT | 免费开源的 AI 短剧、漫剧工具：无限画布上写剧本分镜，3D 白模预演搭景排机位，按镜头生成视频，可本地部署 |
| 10 | [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 20,497 | 2,058 | 2026-12-21 | 2026-05 | Apache-2.0 | 自称"Claude Motion 和 CapCut 的开源替代"：上传参考视频或贴链接，用你的品牌套件重做一遍；用 HTML 写视频。仓库里有 432 个 SKILL.md |

每一行的"做什么"都来自 README 开头 ✔。几处要留意的：

- **ComfyUI 自称再大的开源模型也能在"4 GB 显存加 8 GB 内存"的机器上跑** ✔。这是作者的说法，主笔没有验证。它另有一类"合作方节点"接 Seedance 这样的闭源模型，那是付费接口，不是开源模型 ✔。
- **HyperFrames 有四种用法** ✔：浏览器里的 Studio（要登录 HeyGen 账号，有免费计划）、桌面应用（打字或指着改，可以用它自带的 agent，也可以接自己的 Claude Code 或 Codex）、自己的编码 agent 或命令行、在 ChatGPT 或 Grok 里聊天做（测试版）。仓库本身是 Apache-2.0；浏览器版和桌面版的 Studio 是不是都在这个仓库里，没有核实 ?。
- **OpenMontage 不给 API key 也能出片。** README 有一节就叫"不给任何 API key 你能得到什么"：内置 60 多个提供方，有云端接口、本地模型、素材库、公开档案；本地能跑 Wan 2.1 和 2.2。它支持 Claude Code、Cursor、Copilot、Windsurf、Codex；本地大语言模型（Ollama、LM Studio）写着"即将支持" ✔。模型这一层，它的配置里有 Kling 的官方接口、火山引擎方舟直连 Seedance 2.0、Runway，素材有 Pexels、Pixabay 和 Archive.org、NASA、Wikimedia 的公开影像 ✔。另有一个桌面应用 OpenMontage Studio ✔。
- **OpenMotion 的思路是"自带 agent、自带 key"。** README 点名的模型有 GPT Image 2.6、Seedance 2.5、Suno、Eleven v4 ✔。它提出了一种叫 Motion.md 的格式，用 Markdown 记录镜头顺序、时长和转场 ✔。
- **第 5 名要看清楚再用。** Open-Generative-AI 的 README 一开头就是 MuAPI 的白标转售广告，全文提到 MuAPI 的有 21 行，"不设内容过滤"是它的主要卖点 ✔。能不能接本地模型，主笔没有读到 ?。

### 4.1 落榜与周边

| 类别 | 仓库 | 星 | 说明 |
|---|---|---|---|
| 归到别的榜 | Recordly | 38,659 | 本质是录屏器，见工具榜第 6 |
| | hypit、video-use、lemo-opuscar、video-shotcraft、brag、rea-video | 33,272、32,598、31,441、28,147、24,612、20,729 | 主体是技能，见 §5 |
| 更新很勤的新项目 | [openfilm/openfilm](https://github.com/openfilm/openfilm) | 11,013 | 把任何编码 agent 变成视频 agent，人和 agent 在同一部片子上实时改，2026-10 建仓 |
| | [HKUDS/ViMax](https://github.com/HKUDS/ViMax) | 13,524 | HKUDS 出的 agentic 视频：想法、剧本或小说变成多镜头视频，跨镜头带着角色参考和关键帧。有网页界面，2026-12 加了"代码转视频" |
| 预览版或没更新 | [waooAI/waoowaoo](https://github.com/waooAI/waoowaoo) | 15,120 | 自述"首家工业级全流程 AI 影视生产平台"，README 标着预览版，2026-09 之后没有推送 |
| | [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT)、[ddean2009/MoneyPrinterPlus](https://github.com/ddean2009/MoneyPrinterPlus) | 8,276、7,466 | 分别停在 2025-02、2025-03 |
| 本地跑模型 | [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP) | 13,410 | 自称给"显卡穷人"的本地生成器，视频模型支持 Wan 2.1 和 2.2、MiniMax H3、LTX-2 系列、Hunyuan Video 1 和 1.5。接口没有识别出许可证 |
| | [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored) | 10,015 | 本地 AI studio，名字就说明了定位 |
| | [wide-trace/open-higgsfield](https://github.com/wide-trace/open-higgsfield) | 11,812 | 图像和视频生成的 studio，仓库里没有许可证文件，2026-09 之后没有推送 |
| 长视频切片 | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)、[mutonby/openshorts](https://github.com/mutonby/openshorts) | 24,721、10,728 | 都自称 OpusClip 的开源替代。AutoClip 可以自带 key，也可以用 Ollama 加 Whisper 完全离线 |
| 翻译、配音、字幕 | [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans)、[Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo)、[krillinai/OpenCreator](https://github.com/krillinai/OpenCreator) | 20,156、19,732、15,149 | 不产新片，改已有的片 |
| 影视解说 | [linyqh/NarratoAI](https://github.com/linyqh/NarratoAI) | 12,171 | 大模型写解说文案，自动剪辑、配音、加字幕 |
| 数字人 | [duixcom/Duix-Avatar](https://github.com/duixcom/Duix-Avatar) | 16,866 | 2026-04 之后没有推送 |
| 短剧工作台 | [Forget-C/Jellyfish](https://github.com/Forget-C/Jellyfish)、[ArcReel/ArcReel](https://github.com/ArcReel/ArcReel) | 7,736、7,719 | 剧本拆解、分镜、角色一致性管理；把小说和剧本转成角色、场景、道具 |
| 不是视频 | [basketikun/infinite-canvas](https://github.com/basketikun/infinite-canvas) | 11,352 | 图片创作工作台，也带视频生成 |

### 4.2 底座模型（背景）

工作室里"本地跑模型"的那一类，跑的就是这些仓库发布的权重。这里只列仓库数字，没有读论文，也没有跑 ✔。

| 仓库 | 星 | 最后推送 | 许可 |
|---|---|---|---|
| [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) | 30,004 | 2026-04-09 | Apache-2.0 |
| [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | 20,422 | 2026-09-21 | Apache-2.0 |
| [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | 17,766 | 2026-03-05 | Apache-2.0 |
| [zai-org/CogVideo](https://github.com/zai-org/CogVideo) | 13,413 | 2025-11-04 | Apache-2.0 |
| [Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) | 12,951 | 2026-10-08 | 接口没有识别出许可证 |
| [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) | 11,782 | 2026-11-02 | Apache-2.0 |
| [Tencent-Hunyuan/HunyuanVideo-1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | 4,639 | 2026-04-10 | 接口没有识别出许可证 |

显存需求只有网页搜索的摘要，没有找到能逐条核对的来源 ○：Wan 2.2 在 720p 下要 65 到 80 GB 显存，量化后 14 到 24 GB；HunyuanVideo 1.5 约 14 GB；LTX-2.3 和 2.5 面向 24 GB 的消费级显卡。

## 5. 第三张榜：视频制作 AI 技能 Top 10

按技能所在仓库的星数排。"技能名"和"做什么"是 SKILL.md 开头的 description 的原文或直译 ✔。"个数"是用目录树数出的这个仓库里 SKILL.md 的总数 ✔，其中多数是子技能或辅助技能。

| 名次 | 技能名（仓库） | 星 | 个数 | 最后推送 | 许可 | 做什么 |
|---|---|---|---|---|---|---|
| 1 | hyperframes（[heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)） | 111,209 | 30 | 2026-12-21 | Apache-2.0 | "做、改、加动画、渲染任何视频之前先读这个"：发布片、讲解片、MV、图表、地图、竖屏短片、字幕和叠加层。同仓库还有 reverse-any-video、slideshow、style-sampling、remotion-to-hyperframes 等 |
| 2 | hypit（[hypit-ai/hypit](https://github.com/hypit-ai/hypit)） | 33,272 | 1 | 2026-12-20 | 修改版 Apache-2.0 | 用 Hypit 导演和制作视频：以生成的媒体和手写的组件为主。贴一条参考视频，agent 照着克隆出完整的工作流，也可以从模板或一句话开始 |
| 3 | video-use（[browser-use/video-use](https://github.com/browser-use/video-use)） | 32,598 | 2 | 2026-10-08 | MIT | 对话着剪任何视频：转写、剪切、调色、生成叠加动画、压字幕，适合口播、混剪、教程、访谈 |
| 4 | lemo-opuscar（[lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)） | 31,441 | 2 | 2026-11-26 | 混合许可 | 用代码做一部短片，风格从它的库里挑：油画厚涂、水彩笔刷、浮世绘、卫星简报、产品拆解等 99 种 |
| 5 | video-shotcraft（[Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)） | 28,147 | 1 | 2026-12-21 | Apache-2.0 | 给网页或前端项目做有电影感的产品视频：截真实页面、挑镜头、用 Remotion 做动画、卡节拍、配音效 |
| 6 | brag（[latent-spaces/brag](https://github.com/latent-spaces/brag)） | 24,612 | 2 | 2026-12-16 | MIT | 把当前项目的网站做成一条短的发布视频，配乐和分享文案都有。直接读项目代码，不用网址和截图 |
| 7 | rea-video（[JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)） | 20,729 | 1 | 2026-12-19 | Apache-2.0 | 逆向拆解一条视频是怎么做出来的：逐镜头判断是实拍、AI 生成、3D 渲染还是代码模板，标出字幕、花字、贴纸等后期层，给出复刻方案。结果是中文写的 |
| 8 | ffmpeg-skill（[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)） | 18,209 | 19 | 2026-12-19 | MIT | 用本地 FFmpeg 剪视频和音频：剪切、拼接、改画幅、变速、字幕、叠加、去静音、响度、平台导出格式和检查 |
| 9 | directing-stickman-videos（[doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director)） | 12,914 | 1 | 2026-12-20 | MIT | 把主题、笔记、文章或剧本做成火柴人和白板动画 MP4，20 种风格，带配音、字幕和音效 |
| 10 | Remotion 官方技能集（[remotion-dev/skills](https://github.com/remotion-dev/skills)） | 9,893 | 14 | 2026-12-14 | 没有许可证文件 | 新建视频、渲染、字幕、多媒体、交互、最佳实践、升级等 14 个技能。在 Remotion 项目里运行 `npx remotion skills add` 安装 |

几处要留意的：

- **技能和应用是同一批人在做。** 第 1 名就是工作室榜的第 3 名。video-use 的叠加动画是用 HyperFrames、Remotion、Manim 或 PIL 生成的 ✔；brag 底下是 HyperFrames ✔；video-shotcraft 和 anything2explainer 底下是 Remotion ✔。
- **只有 ffmpeg-skill 明写"不联网、不要 API key"** ✔：只用 Python 标准库，给 Claude Code、Cursor、Codex 或任何 MCP 客户端用，41 个工具带着一份机器可读的约定，剪完自己检查输出。别的技能要么依赖一个渲染框架，要么要调模型。
- **hypit 不是一个文件就完事。** 技能装上以后，agent 第一次用时会检查有没有 Hypit 的可执行程序，没有就帮着准备。生成模型可以用它家托管的 HypiHub，也可以用自己的接口或本地模型 ✔。它的许可是"修改版 Apache-2.0"：自己组织内部用可以，做多租户服务、商业再分发要先拿到书面授权，不许去掉名字和版权信息 ✔。
- **lemo-opuscar 的许可是一份"哪部分适用哪个许可"的说明**：文档是 CC BY-NC 4.0，完整条款在 LICENSES 目录里 ✔。它 README 写着"为 Claude 而做"，建议把 effort 调到 high，别的模型可能复现不好 ✔。
- **有的技能明确写了支持哪些 agent。** Remotion 官方技能列了 Claude Code、Codex、Grok Build、Kimi Code、OpenCode ✔；hypit 写的是 Claude Code、Codex 等 ✔。其余的多数在描述里写了 Claude Code 或 Codex，没有逐个核对 ?。

### 5.1 换一个排法：按 skills.sh 上的安装量

skills.sh 是 Vercel 做的技能目录，页面按安装量排。2026-12-20 看的"video"搜索结果 ○（页面是前端渲染的，主笔在浏览器里看的，原始页面没有存下来）：

| 技能 | 所在仓库 | 安装量 |
|---|---|---|
| ai-video-generation | @101-skills/superpowers、@magentosh/superpowers、@qu-skills、@skills-shell、@beltsh 等 | 120 万到 93.9 万 |
| video-edit、ai-video-generation、image-to-video | @gencraft-labs/skills | 91.6 万、91.5 万、91.4 万 |
| general-video | @heygen-com/hyperframes | 66.3 万 |
| remotion-render | @remotion-dev/skills | 63.3 万 |
| product-launch-video、pr-to-video | @heygen-com 名下（具体是哪个仓库，当时没有记下） | 54.0 万、45.0 万 |
| higgsfield-video-explainer | @higgsfield-ai/skills | 20.8 万 |

两点要注意（判断）：一是同名技能被很多镜像仓库转发，安装量是分散在各镜像上的，原始仓库 @inference-sh/skills 自己只有 848 星；二是安装量是 skills.sh 自己统计的，主笔没有核对口径。

### 5.2 落榜与周边

| 仓库 | 星 | SKILL.md | 说明 |
|---|---|---|---|
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 112,811 | 6 | 按星数它该排第 1，但主业是把代码库变成架构图，"导出成视频"只是附带功能 |
| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6,060 | 13 | AI 短剧和漫剧的全流程技能包，12 个技能覆盖原著分析、剧本、视觉设定、提示词、分镜、剪辑、审查。作者说来自自己漫剧工作室的产线 |
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | 5,325 | 207 | 图像、视频、音频的通用技能集 |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | 4,599 | 1 | 用 Three.js、WebGL、Canvas 的 132 个模板，复刻 100 多个 YouTube 讲解频道的风格（Vox、Kurzgesagt、3Blue1Brown 等），自述"AI 视频成本为零"。出 1080p，16:9 或 9:16 |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | 4,201 | 1 | 给一个主题，产出黑底 MG 风格的科普讲解视频，中文或英文，常用 3 到 5 分钟。底座是 Remotion；README 里有中文样片，配音用火山引擎 TTS 2.0 |
| [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 4,089 | 0 | 清单，不是技能 |
| [lixiaoxiao9888-create/manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill) | 4,021 | 11 | 漫剧老李的 AIGC 短剧全流程技能，1 个总控加 10 个子技能，产出可直接投喂 Seedance 2.5 和 2.0 的提示词 |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion)、[Alisa0808/vox-director](https://github.com/Alisa0808/vox-director) | 3,886、3,694 | 各 1 | 浏览器里的动态图形；Vox 风格的纸片拼贴讲解片 |
| [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) | 3,701 | 30 | 剪视频的技能包 |
| [inference-sh/skills](https://github.com/inference-sh/skills) | 848 | 98 | 视频相关的约 20 个，在 `tools/video/` 和 `guides/video/` 下：google-veo、kling、runway、seedance、heygen、pixverse、image-to-video、ai-avatar-video、remotion-render 等。靠 inference.sh 的命令行调 40 多个模型。没有许可证文件 |
| [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills)、[heygen-com/skills](https://github.com/heygen-com/skills) | 2,235、613 | 9、4 | 模型厂商自己出的技能：无人出镜的讲解片、数字人等 |
| [UnderleveledBuilder/awesome-short-drama-skills](https://github.com/UnderleveledBuilder/awesome-short-drama-skills)、[LearnPrompt/awesome-seedance](https://github.com/LearnPrompt/awesome-seedance) | 3,622、2,887 | 各 1 | 清单 |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills)、[liangdabiao/Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator)、[songguoxs/seedance-prompt-skill](https://github.com/songguoxs/seedance-prompt-skill)、[Vincentwei1021/video-talkcraft](https://github.com/Vincentwei1021/video-talkcraft) | 3,456、3,106、3,092、2,921 | 10、各 1 | 动态图形技能集（自称 56 个技能，目录树里数出 10 个 SKILL.md）、Seedance 的分镜和提示词技能、口播驱动的讲解片技能（Remotion 渲染） |

## 6. 比较分析

### 6.1 三张榜放在一起看

| 维度 | 通用工具 | AI 技能 | AI 工作室 |
|---|---|---|---|
| 谁来操作 | 人，用界面 | 编码 agent | 人用界面，或者 agent 驱动 |
| 要不要 AI | 不要。少数带本地模型做字幕、抠像 | 要。agent 本身就是 AI；多数技能不再调生成模型 | 多数要。要么本地跑模型，要么自带 key 调接口 |
| 钱花在哪 | 免费 | agent 的订阅费或按量费 | 显卡，或者按次付费的模型接口 |
| 画面从哪来 | 你拍的、你录的、你写的代码 | 多数是代码渲染加你的素材；hypit 这类调生成模型 | 生成模型、素材库，或者代码 |
| 出来的片子能不能改 | 能，有工程文件 | 能，多数是代码工程 | 代码类能逐帧改；模型生成的镜头只能重抽 |
| 许可 | MIT、GPL、AGPL、LGPL 都有 | MIT、Apache-2.0 多；hypit、lemo-opuscar 有附加条款；Remotion 官方技能没有许可证文件 | Apache-2.0、MIT、AGPL-3.0、GPL-3.0 |
| 共同的趋势 | 录屏类在往"录完自动出片"走 | 一句命令安装，按 SKILL.md 里的流程走 | 从"一个应用"变成"agent、技能、编辑器三件套" |

最后一行是判断，依据是读过的 README：Recordly 录完自动加效果，hypit 一句 `npx skills add` 安装，HyperFrames 和 OpenMontage 都是"应用加技能" ✔。

### 6.2 两条技术路线

| | 用代码画 | 用模型生成 |
|---|---|---|
| 代表 | Remotion、HyperFrames、Manim、Motion Canvas；技能里的 video-shotcraft、brag、lemo-opuscar、explainer-video | ComfyUI、InvokeAI、WanGP（本地）；OpenMontage、OpenMotion（自带 key 调接口） |
| 画得出什么 | 动态图形、文字动画、图表、界面演示、矢量讲解 | 写实的人物、风景、实物 |
| 改起来 | 改代码或参数，重渲染就行，结果每次一样 | 同一句提示词每次结果不同，改一个细节常常整镜头重来 |
| 花费 | 渲染用 CPU，几乎不花钱；花钱的是写代码的 agent | 显卡时间，或者按秒计费的接口 |
| 一致性 | 完全可控 | 镜头之间保持同一个人物、同一套服装是难点；ViMax 的 README 把"跨镜头带着角色参考"当卖点 ✔ |
| 适合 | 讲解、课件、产品演示、数据动画、宣传片 | 剧情短片、广告里的实拍感镜头、漫剧 |

除了带 ✔ 的那一处，这张表是主笔的判断，没有实测。"结果每次一样"的依据是 HyperFrames 的 README 里写的"确定性渲染" ✔。

### 6.3 HyperFrames 和 Remotion 怎么比

两个都是"用代码画"的底座，技能榜上的多数技能建在其中一个之上。

| | HyperFrames | Remotion |
|---|---|---|
| 写什么代码 | HTML、CSS、JavaScript | React |
| 建仓 | 2026-03 | 2020-06 |
| 星、fork | 111,209、10,404 | 80,620、7,108 |
| 许可 | Apache-2.0 | Remotion License，个人和小公司免费，大公司要公司许可 |
| 给人用的界面 | Studio：浏览器版要 HeyGen 账号；桌面应用可接自己的 agent | README 说可以像视频编辑器一样交互地编辑 |
| 官方技能 | 30 个 SKILL.md | 14 个 |
| 建在它上面的技能（榜内） | brag；video-use 用它做叠加动画 | video-shotcraft、anything2explainer |
| 项目能不能转过来 | 有 remotion-to-hyperframes 技能：把 Remotion 的代码挪进 HyperFrames，也接 Motion Canvas、Lottie、Three.js，以及 Manim、After Effects、Blender 的成片，逐帧和原片比对 ✔ | 没有看到反方向的官方技能 |
| 短板 | 很年轻；背后是 HeyGen，浏览器版和聊天版绑着账号 | 不是标准开源许可，公司规模大了要付费；建仓 6 年，要学的东西比新的多（判断） |

"短板"一行和"项目能不能转过来"一行的右格是判断，其余各行 ✔。HyperFrames 的 README 里有一张和 Remotion 的对比表，把自己的许可写成"Apache 2.0，没有按次渲染费，也没有商用门槛"，把对方写成"源码可见的 Remotion License" ✔。这是它自己的说法，但两边的许可原文主笔都读了，和这张表一致。

### 6.4 三种"工作室"其实是三种做法

| 做法 | 代表 | 输入 | 适合 |
|---|---|---|---|
| 主题成片 | MoneyPrinterTurbo、Pixelle-Video、MoneyPrinterV2 | 一个主题或关键词 | 批量做营销短视频。画面来自素材库和配音，快，但看着都差不多（判断） |
| agent 全流程 | OpenMontage、OpenMotion、ViMax、openfilm | 一句话，或一条参考视频 | 想要一条完整片子、又有人盯着改的 |
| 本地跑模型 | ComfyUI、InvokeAI、WanGP | 提示词、图片 | 有显卡、想要写实画面、数据不想出门的 |

### 6.5 技能和技能怎么比

| 你要做的事 | 技能 | 底座 | 要不要调模型 |
|---|---|---|---|
| 剪已有的素材 | video-use、ffmpeg-skill | FFmpeg 等 | 不要 |
| 从零做讲解片 | explainer-video、anything2explainer、directing-stickman-videos、lemo-opuscar | Three.js 或 Canvas、Remotion | 多数只要配音；explainer-video 自述生成成本为零 |
| 产品演示、发布片 | brag、video-shotcraft、Remotion 官方技能 | HyperFrames、Remotion | 不要 |
| 拆解一条参考视频 | rea-video、hypit、hyperframes 仓库里的 reverse-any-video | 各自的 | hypit 要 |
| 调模型生成镜头 | inference-sh/skills 里的 seedance、google-veo、kling 等 | inference.sh 命令行 | 要，按次付费 |

"要不要调模型"一列来自各技能的 description 和 README ✔，没有逐个读正文核实。brag 的配乐来自技能自带的曲目，可以用 `--no-music` 关掉 ✔。拆解类技能的输入是参考视频，取参考视频的办法见 [用例 01](../../use-cases/01-x-account-videos.md)（下载 X 上的视频）和 [13 文档](./13-problem-first-usecases.md)的万能下载榜。

## 7. 推荐（判断）

都没有运行过，下面是按读到的资料做的推断。

### 7.1 按场景选

| 你要做的 | 首选 | 备选 | 理由 |
|---|---|---|---|
| 讲解、科普视频（课件、知识类短视频） | anything2explainer 或 explainer-video | HyperFrames 的 hyperframes 技能 | 用代码画，改一个字重渲染就行，不花生成的钱。前者有中文 README 和中文样片；后者有 132 个模板 |
| 产品演示、发布视频 | brag | video-shotcraft；要录真实画面用 Recordly 或 OpenScreen | brag 直接读代码出片，最省事；shotcraft 的镜头更有电影感，但要提供网页 |
| 剪已有的素材（口播、访谈、课程录像） | video-use 加 ffmpeg-skill | Concat（图形界面）、LosslessCut（无损粗剪） | 对话着剪，不要云服务；要精细手工调时用图形界面 |
| 要写实的、拍不到的画面 | OpenMontage | ComfyUI 加 Wan、LTX 或 Hunyuan（要显卡）；InvokeAI 或 WanGP（显卡弱一些） | 前者不给 key 也能出片，给了 key 能接 Seedance、Kling；后者数据不出本机 |
| 批量做营销短视频 | MoneyPrinterTurbo | Pixelle-Video | 中文、MIT、天天在更新；Pixelle 半年没更新 |
| 短剧、漫剧 | Toonflow 加 drama-skills | 漫剧老李、ArcReel、Jellyfish | 一个有画布和 3D 预演的界面，一套写剧本到出提示词的技能 |
| 不写代码的同事自己做 | HyperFrames 的桌面应用；本地模型用 InvokeAI | ComfyUI | 前者打字或用鼠标指着改；ComfyUI 是节点，上手最陡（判断） |

### 7.2 如果只选一个

**选 HyperFrames。** 理由有四条：

1. 人和 agent 都能用。写代码的同事装技能，不写的用桌面应用；桌面应用里也能接自己的 Claude Code 或 Codex ✔。
2. 许可干净。Apache-2.0，没有商用门槛；同类的 Remotion 要看公司规模 ✔。
3. 还在天天更新。最后推送是 2026-12-21 ✔。
4. 周边已经在长出来。brag 建在它上面，video-use 用它做叠加动画，它自己有 30 个技能，还有一个社区技能仓库 ✔。

它的风险也要说清楚：建仓才 9 个月，背后是 HeyGen 这家商业公司，浏览器版要账号。哪天它转向了，代码是 Apache-2.0 的，可以继续用，但云端的那部分会受影响（判断）。

**三种情况不该选它：**

- 公司不想碰"背后是商业公司、要注册账号"的工具。那用 Remotion 加官方技能：建仓 6 年，生态最大；但要先读它的公司许可条款，看自己的规模要不要付费。再不然用 fframes，它是 MIT。
- 片子的主体是写实画面。那主力得是工作室：有显卡就 ComfyUI，没有就 OpenMontage 加自己的 key。
- 团队里没人用编码 agent。那技能榜整张都用不上，回到图形界面：剪片子用 Concat，录屏用 Recordly，本地模型用 InvokeAI。

**给做教育内容的团队的一套组合**（判断）：课件和知识类短视频用 anything2explainer；产品演示和发布片用 brag；口播课修剪用 video-use；要一个讲历史的写实镜头时，用 OpenMontage 接 Seedance 单独生成那一个镜头，再剪回代码渲染的片子里。

## 8. 难点与现实差异

1. **三张榜的边界互相穿透。** 应用自带技能：OpenMontage 有 141 个 SKILL.md，OpenMotion 有 432 个 ✔。技能又带着应用：Hypit 要装一个可执行程序，video-use 带一套工具 ✔。HyperFrames 两头都占。所以"技能榜"只能按"仓库的主要交付物"来划，划完还有争议。
2. **星数涨得快，真假查不了。** 加星时间的接口返回 404，和 12-18 那次的记录一样 ✔。只能看星和 fork 的比例。FilmCraft 是 2.5（fork 异常多）：仓库 2026-09-30 才建，已有 8,271 次提交、100 位以上贡献者、2,773 个未关闭的 issue，最新的 fork 就是查询当天 ✔，看着是真实活跃的项目。fframes 是 25.9（fork 异常少）：2021 年的老项目，README 让人用 npm 装上、让 agent 去迭代，用不着 fork ✔（后半句是判断）。
3. **"开源"三个字底下有四种情况。** 标准开源许可的（MIT、Apache-2.0、AGPL、GPL）；源码可见但有附加条款的（Remotion、Hypit、lemo-opuscar）；开源到一半改专有的（Palmier Pro）；界面开源、模型在商业接口上的（Open-Generative-AI）✔。
4. **README 里的说法都没有验证。** "4 GB 显存跑最大的模型""AI 视频成本为零""150 个镜头"都是作者自己写的。主笔没有安装，一个样片也没有渲染过。
5. **停更的项目还在榜上。** Pixelle-Video 停在 2026-06，MoneyPrinterV2 停在 2026-09，video-use 停在 2026-10，Motion Canvas 停在 2026-07 ✔。按星数它们还在前十，用之前要看最后推送。
6. **技能榜按仓库星数排，对小仓库里的好技能不利。** inference-sh/skills 只有 848 星，但按 skills.sh 的安装量，它的 ai-video-generation 是视频类里装得最多的 ○。应用内置的几百个技能（OpenMotion 432 个）没法单列。
7. **检索只看到了冰山一角。** 代码搜索 `filename:SKILL.md video` 命中 435,200 个文件，接口每组只给前 50 个 ✔。高星的无关仓库混进来不少：配音的 VoiceStudio 有 13 万星，设计工作台 open-design 有 11 万星 ✔。中文词"剪辑"搜仓库名是 0 个结果，换成"视频剪辑"有 82 个 ✔。

## 9. 中国特殊情况

1. **国内团队的开源模型是本地路线的主力。** Wan（通义万相）2.2 有 20,422 星，Apache-2.0；HunyuanVideo（腾讯）12,951 星；MiniMax H3 被 WanGP 列为支持 ✔。这些仓库的星数是仓库接口取的，模型好不好用没有验证。
2. **国内的付费接口已经在海外工具的"自带 key"名单里。** OpenMotion 点名 Seedance 2.5（字节），OpenMontage 的配置里有火山引擎方舟直连 Seedance 2.0 和 Kling 的官方接口，inference-sh 的技能里有 seedance，漫剧老李的技能直接产出投喂 Seedance 的提示词 ✔。国内团队用自己的账号就能接上，不用海外支付方式。Veo、Runway、ElevenLabs、Suno 这些要另想办法。
3. **显卡和网络是两道门槛。** 本地跑视频模型要 NVIDIA 显卡，显存 14 到 80 GB ○。InvokeAI 写明支持 Apple Silicon ✔，但 Mac 上能跑多快没有数据 ?。装依赖、下模型权重常要从 Hugging Face 拉，这台机器直连它失败、要走代理（[23 文档](./23-edu-topic-feeds-plan-projects-and-sources.md)实测）；ModelScope 是替代渠道，榜上的 FunClip 就是 ModelScope 官方的 ✔。
4. **许可证和合规。** 拿 AGPL-3.0 的项目（ComfyUI、OpenMontage、MoneyPrinterV2、Recordly、Concat）做在线服务，要履行 AGPL 的开源义务（这是对 AGPL 的通行理解，不是法律意见）；Hypit 不许多租户；Remotion 看公司规模。Open-Generative-AI、locally-uncensored 这类"不设过滤"的，不能用在面向国内用户的产品里。AI 生成的视频在国内要加标识，《人工智能生成合成内容标识办法》2025-09-01 起施行，见 [09 文档](./09-policy-latest-analysis.md)；做面向未成年人的教育内容还有额外要求，见 [08 文档](./08-china-context.md)。
5. **短剧、漫剧是国内特有的品类，工具也最全。** Toonflow（24,934 星）、waoowaoo、Jellyfish、ArcReel 是应用，drama-skills、漫剧老李是技能，awesome-short-drama-skills 是清单 ✔。国内常见的一条路是 AI 出分镜和素材，最后进剪映精修（判断）；pyJianYingDraft（5,330 星）就是给这条路上用的库，它生成剪映草稿 ✔。
6. **中文的配音和字体。** anything2explainer 的中文样片用的是火山引擎的 TTS ✔，drama-skills 写着"直接用当前 agent 的模型写作"，五份 Markdown 都是中文的 ✔。代码渲染的工具画中文要自带中文字体，各工具的处理没有逐个核实 ?；各家 TTS 的中文效果也没有测。

## 10. 未能核实的部分

1. **没有安装、没有运行任何工具。** 成品质量、渲染速度、实际花费，一个都没有实测。
2. **skills.sh 的安装量只看了页面** ○，原始页面没有存下来，统计口径没有核对。
3. **模型的显存需求和画质**只有网页搜索的摘要 ○，没有找到能逐条核对的来源。
4. **加星时间取不到**（接口 404），星数有没有人为成分没有核实。
5. **只读了 README 开头和 SKILL.md 的 description**，没有读正文里的流程和脚本。各技能实际支持哪些 agent，没有逐个核对。
6. **四处没有读到的细节：** Remotion 公司许可的"小公司"门槛是几人；Open-Generative-AI 能不能接本地模型；HyperFrames 的浏览器版和桌面版 Studio 是否都在开源仓库里；Palmier Pro 专有化的具体范围。
7. **没有做安全审查。** 按 playbook 的原则不 clone、不运行，仓库里有没有恶意代码没有看。
8. **"停更"只看了最后一次推送的日期。** 有的项目可能只是做完了、不用再更新。
9. **FFmpeg 是镜像仓库**，星数和 fork 是 GitHub 这一份的。

## 11. 附：用过的搜索词、命令与数据

### 11.1 搜索词（73 组，括号里是接口给的命中总数）

通用工具（21 组，都加了 `archived:false`）：

```text
video editor in:name,description stars:>800 (48)      video editing in:name,description stars:>800 (70)
video generation in:name,description stars:>800 (106)  programmatic video in:name,description stars:>100 (14)
"create video" in:name,description stars:>500 (12)    "video creator" in:name,description stars:>500 (2)
"video maker" in:name,description stars:>500 (4)      video composition in:name,description stars:>100 (20)
"video rendering" in:name,description stars:>200 (2)  animation engine in:name,description stars:>1000 (20)
manim in:name stars:>200 (23)                         topic:video-editor stars:>300 (70)
topic:video-editing stars:>300 (179)                  topic:video-generation stars:>100 (590)
"screen recorder" in:name,description stars:>1000 (8) "video cutter" in:name,description stars:>300 (2)
"ffmpeg gui" in:name,description stars:>200 (6)       "subtitle editor" in:name,description stars:>300 (4)
视频剪辑 in:name,description stars:>100 (82)          剪辑 in:name stars:>100 (0)
slideshow video in:name,description stars:>300 (7)
```

AI 工作室（29 组）：

```text
AI video generation in:name,description stars:>500 (43)   "text to video" in:name,description stars:>300 (30)
"text-to-video" in:name,description stars:>300 (30)      "video generation" in:name,description stars:>500 (111)
"video generator" in:name,description stars:>300 (31)    "short video" in:name,description stars:>200 (42)
shorts generator in:name,description stars:>200 (8)      MoneyPrinter in:name (589)
NarratoAI in:name (24)                                   VideoLingo in:name (66)
文生视频 in:name,description stars:>100 (91)             视频生成 in:name,description stars:>200 (143)
短视频 in:name,description stars:>200 (119)              AI视频 in:name,description stars:>100 (308)
topic:ai-video-generation stars:>100 (34)                topic:text-to-video stars:>100 (221)
topic:ai-video stars:>200 (158)                          "video studio" in:name,description stars:>200 (8)
"video agent" in:name,description stars:>200 (14)        storyboard in:name,description video stars:>200 (25)
wan video in:name,description stars:>500 (6)             ComfyUI in:name stars:>2000 (35)
video dubbing in:name,description stars:>1000 (13)       "video translation" in:name,description stars:>500 (8)
"video summar" in:name,description stars:>1000 (0)       faceless video in:name,description (980)
"youtube shorts" generator in:name,description stars:>200 (6)
HunyuanVideo in:name stars:>300 (6)                     "LTX-Video" in:name stars:>300 (3)
```

技能（23 组，前 13 组搜仓库，后 10 组搜代码）：

```text
"video skill" in:name,description (2,096)              "video skills" in:name,description (966)
"remotion skill" in:name,description (177)            "ffmpeg skill" in:name,description (74)
"video production" skill in:name,description (618)    claude skill video in:name,description (6,433)
agent skill video in:name,description (4,903)          "video editing" skill in:name,description (1,232)
短视频 skill in:name,description (558)                 视频 skill in:name,description (4,126)
视频制作 skill in:name,description (218)              topic:agent-skills video in:name,description (2,971)
topic:claude-skills video in:name,description (1,417)
filename:SKILL.md video (435,200)   filename:SKILL.md ffmpeg (81,792)
filename:SKILL.md remotion (31,680) filename:SKILL.md "video editing" (8,544)
filename:SKILL.md 短视频 (10,704)   filename:SKILL.md 视频制作 (3,316)
filename:SKILL.md subtitles (36,032) filename:SKILL.md manim (6,288)
filename:SKILL.md "text-to-video" (8,640)  filename:SKILL.md storyboard (36,992)
```

### 11.2 命令

发现、合成、复核、读 README 的完整做法见 [playbook](./playbook/README.md) 的"上手"一节。这一轮新加的是按查询清单批量检索的 [12 号脚本](./playbook/12_repo_queries.sh)：

```bash
cd docs/research/playbook
./12_repo_queries.sh ../data/video-making/01_queries_input.tsv /tmp/vm-data   # 73 条查询，原始 JSON 存进 /tmp/vm-data
python3 -I helpers/agg_queries.py /tmp/vm-data /tmp/vm-pool.tsv 45            # 合成候选池，按组打印前 45 个
./02_verify_repos.sh -f ../data/video-making/04_shortlist.tsv > /tmp/vm-verified.txt
python3 -I helpers/show_verified.py /tmp/vm-verified.txt ../data/video-making/04_shortlist.tsv
./07_list_skills.sh heygen-com/hyperframes OpenMontageInc/OpenMontage nexu-io/openmotion   # 数 SKILL.md
./03_read_readme.sh head hypit-ai/hypit 18
./04_star_ratio.sh ratio storytold/filmcraft dmtrKovalenko/fframes
```

读 SKILL.md 开头的 description：

```bash
gh api -H "Accept: application/vnd.github.raw" repos/hypit-ai/hypit/contents/skills/hypit/SKILL.md | head -5
```

读许可证原文（接口识别不出标准许可时）：

```bash
gh api -H "Accept: application/vnd.github.raw" repos/remotion-dev/remotion/license | head -12
```
