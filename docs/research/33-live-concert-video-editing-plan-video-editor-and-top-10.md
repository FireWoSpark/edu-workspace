# 33 · 现场演出视频怎么剪：整体规划、并进 video-editor 的方案，和处理特殊场景问题的开源仓库 Top 10

> 调研日：2026-12-22。三件事：把来文（另一个 AI 关于"开源剪映"和 Bruce Springsteen 现场视频剪法的三段回答）逐条核对；给"演唱会现场视频、以情感连接为主"这种素材做一次整体规划，并说明怎么并进 oil-oil 的 `video-editor` 技能；调研处理这类特殊场景问题的开源仓库 Top 10。主笔读了来文点名的 7 个仓库的 README，读了 `oil-oil/video-editor` 的 SKILL.md、README 和 7 个脚本，两轮 78 组 GitHub 搜索得到 1,240 个候选，入围 116 个逐个用仓库接口复核（正文提到的 4 个池外仓库另核），116 份 README 读了开头和关键行。没有安装、没有运行任何工具，也没有改动 `video-editor` 的任何文件（它不在本机，§9 是设计，不是已经做好的功能）。
> 证据标注：`✔` 主笔亲自读到；`○` 只见仓库描述、搜索摘要或转述；`?` 未核实或没找到。标"判断"的是主笔的意见。
> 相关：[27 文档](./27-video-making-tools-ai-skills-studios-top-10.md)（视频制作三张榜；剪辑器的完整排位在那里）、[用例 01](../../use-cases/01-x-account-videos.md)（下载 X 上的视频）、[调研脚本](./playbook/README.md)、[原始数据](./data/live-concert-video-editing/README.md)

## 1. 结论先行

1. **来文点名的项目都在，但有几处说法和仓库对不上。** OpenCut 现在是 100,832 星（来文说 8.5 万多），主仓库在从头重写，README 自己说"今天要用的是旧版"，而旧版 `opencut-classic` 已经归档 ✔。OpenCut-AI 只有 286 星，README 里没有"背景人声分离"，也没有"搜'拥抱'就能找到画面"的搜索框 ✔。WeftCut 做的是"让 Agent 驾驭整个编辑器"，README 里没有来文说的分镜、歌词字幕、情绪曲线转场三项 ✔。OpenCreator 的前身确实是 KrillinAI，但它的主业是翻译和配音 ✔。Concat 的说法基本属实：内置 MCP 服务，四个平台，本地离线 ✔。
2. **演唱会现场这种素材，GitHub 上没有专门的高星仓库。** 两轮搜索里，"演唱会"搜出来的前 20 个有 6 个是抢票软件，其余不相干；"concert video"里对题的只有一个 2013 年的项目 VideoSync（195 星，把观众各自拍的现场视频按音频对齐，2020 年后没有推送）和一个 2026-11 才出现的去频闪小仓库 no-strobe（8 星）。能用的办法是把通用工具拼成一条流水线。本篇按"这张场景的十个问题，每个问题取星数最高的开源仓库"排出 Top 10（§7）：Whisper、Ultralytics、Real-ESRGAN、UVR、AutoClip、DeepFace、pyVideoTrans、Gyroflow、RIFE、SentrySearch。
3. **整体规划（§6）：八步、三条原则。** 整理素材 → 拆声音 → 取证 → Agent 出叙事计划 → 只在选中的段落上修画面 → 精剪 → 字幕 → 导出和审计。原则是：AI 找候选，人定情绪；先选段，后修画面（省算力）；少切多留。
4. **并进 video-editor（§9）：加一个 `live` 子命令，骨架不动。** `video-editor` 现在只适合口播，作者在介绍文章里自己写了：没有人说话的空镜会被当成空白切掉 ✔。它的骨架（程序取证、Agent 判断、程序校验、不覆盖源片、出审计报告）可以原样保留，要换的是三样：证据从"静音和转录"扩成"音轨、节拍、镜头、画面检索、表情"；计划从"只删"扩成"留、删、变速、压伴奏、重构图、字幕"；渲染从单源拼接扩成多音轨。分三步做，前面另有一步不用改代码的试跑。
5. **来文的工作法里有四条可以直接用**（分轨后在笑声处压伴奏、多切反应镜头、轻微慢动作、长镜头留白），**有一条要小心**："垫入官方录音室原声"。观众拍的现场涉及表演者权和歌曲版权（《著作权法》第三十九条 ✔），自己留着看和发到平台上是两回事（§13）。

## 2. 口径

| 项 | 说明 |
|---|---|
| 特殊场景 | 用手机在演唱会现场拍的视频：多段、暗、抖、吵、长；成片以"人和人之间的连接"为主线，不以卡点炫技为主 |
| video-editor | [oil-oil/video-editor](https://github.com/oil-oil/video-editor)，一个给 AI 助手用的开源技能：粗剪口播视频、压缩停顿、识别口误重讲。本机没有安装，主笔通过仓库接口读了它的 SKILL.md、README 和 `scripts/` 下的 7 个脚本 |
| 来文 | 用户贴来的三段回答，出自另一个 AI |
| Top 10 的排法 | 先把场景拆成十个问题；每个问题下挑"README 写明能处理视频或音频文件、拿来能处理一条素材"的开源仓库；每个位置取其中星数最高的那个；十个位置再按星数从高到低排。只提供模型和训练代码、要自己写很多代码才能用上的研究仓库，当作底座另列 |
| 剪辑器 | 来文点名的五个，加上能让 Agent 直接操作时间轴的几个，单独列在 §8，不占 Top 10 的位置；完整排位见 27 文档 |
| 半年以上没推送的 | 注明，但不因此挪出名次（和 27 文档一致） |
| 没做的 | 没有安装、没有运行；每个工具"效果如何"都是 README 的说法或主笔的推断，没有拿真实演唱会素材试过 |
| 方法 | GitHub 搜索两轮共 78 组（第一轮 70 组：剪辑器 15、音频 6、听写与字幕 9、找画面 9、画面 12、节拍与同步 6、中文与场景 4、只搜 README 6、代码 3；第二轮补查 8 组），候选池去重后 1,240 加 132 个仓库 → 入围 116 个（其中 29 个不在候选池里：来文点名的、video-editor 同作者的，和 24 个业内熟知的仓库，是按记忆或按来文补进清单的；Top 10 的第 2、3 名就是这样补的）→ 仓库接口全部复核（正文提到的 4 个池外仓库另核）→ README 出摘要、摘关键行。查询原文和原始结果在 [data/live-concert-video-editing](./data/live-concert-video-editing/README.md) |

## 3. video-editor 现在是什么

**基本事实** ✔：54 星、10 个 fork，MIT，2026-09 建仓，最后一次推送 2026-11-25。仓库里是 SKILL.md、README、一份密钥配置说明、7 个 Python 脚本和 `run.sh`、`run.ps1` 两个启动脚本，另有 4 个测试文件和一个填密钥用的小网页。

| 项 | 现状（SKILL.md 与脚本） |
|---|---|
| 三个命令 | `cut`：分析并出上下文，Agent 写好计划后再跑一次导出；`review`：离线读已有计划；`render`：按计划重新导出 |
| 流程 | 提取 16kHz 音频、算底噪 → ASR 字级转写 → Silero VAD 找停顿 → 按子句切成原子片段，写 `semantic_context.json` → Agent 读上下文写 `semantic_plan.json` → 程序校验 → 切点吸附到波形极小值 → FFmpeg 导出（每段首尾 15 毫秒淡化）→ Markdown 审计报告 |
| 谁来判断 | 语义判断"由当前调用 Skill 的 Agent 完成"，程序只校验编号、原话覆盖、替代冲突和时长上限 |
| 只会做的一种操作 | 删。删的类别有六种：abandoned_take、explicit_restart、duplicate_take、self_correction、delivery_cleanup、recording_meta |
| 硬规则 | 连续无声超过 300 毫秒才剪，保留约 180 毫秒气口；局部口误超过 2.5 秒默认拒绝；低置信度的候选拒绝；"宁可漏删，不要误删" |
| 云端 | 只有 ASR 走阿里云百炼；视频画面不上云，转录文本也不发给外部模型 |
| 作者评测 | 5 个口播工程、合计 53 分 21 秒，切除区间的重合精确率 91.16%；README 注明当前仓库没有对应的标注和评测脚本，"不能作为当前版本的准确率保证" |

**它自己划的边界** ✔：SKILL.md 第一段就写"适合以人声讲解为主的视频；会议、音乐和依赖长停顿的演示需要逐段复核"。作者在[介绍文章](https://www.oiloil.org/articles/open-source-video-editor-skill)里（工作区 `outputs/oiloil-clone` 里存有一份）写得更直白：画面节奏复杂、有一大段没人说话的空镜时，"直接套用这套以语音为主线的策略就会把有效画面当成空白切掉"，"还需要结合画面信息对规则做进一步扩展"。

**所以它现在不能直接拿来剪现场视频，原因有五条**（前三条 ✔，后两条是判断）：

1. 它把"安静"当废话。歌曲间隙、一段吉他前奏、两人对视不出声，都是这张场景里最要留的东西。
2. 转写走百炼的语音识别，入口是 16kHz 的混音。现场人声被伴奏和欢呼盖着，唱歌又不像说话，识别出来的字不可靠。
3. 计划里只有"删"。慢动作、压伴奏、竖屏重构图、字幕，一样都没有；渲染也只是把一个源片的若干区间拼起来。
4. 它不知道画面里发生了什么：谁上了台、谁在笑、两个人有没有同框。
5. 只有一个源片。多段素材、多机位、拆出来的音轨都放不进去。

## 4. 来文说法逐条核对

| 来文的说法 | 核对结果 |
|---|---|
| OpenCut "GitHub 8.5 万+ Star" | 2026-12-22 是 100,832 星、10,139 个 fork，MIT，2025-06 建仓 ✔。数字偏旧 |
| "正处于用 Rust 核心从头重写的阶段，新版在 new.opencut.app，规划了 MCP Server 和插件系统" | 属实。README 的 Status 一段：从头重写，会有 Editor API、插件优先的架构、Rust 核心、给 AI agent 的 MCP server、无人值守模式、编辑器里的脚本标签页；重写版在 new.opencut.app ✔。README 另写着"架构设计期间暂不接受外部贡献"，主仓库 2026-09-24 之后没有推送 ✔ |
| "主仓库的基础剪辑功能偏早期" | 属实，而且比来文说的更明确：README 写"今天要用的是旧版"，旧版在 opencut-app/opencut-classic；那个仓库已归档（"archived and no longer maintained"），310 星 ✔ |
| "隐私本地化、零付费墙、浏览器和桌面端多轨编辑" | 旧版 README 的三条理由里有"视频留在你的设备上"和"基本功能免费" ✔；多轨编辑来文没有给依据，旧版 README 里主笔没有读到 ? |
| "Ekaanth/OpenCut-AI，基于 OpenCut 魔改的全栈本地 AI 分支，推荐关注" | 286 星、71 个 fork，MIT，2026-03 建仓，2026-09-23 之后没有推送 ✔。功能确实多：Whisper 转录、按文字剪、去口癖、本地配音（NLLB-200 加 XTTS v2）、抠像、CLIP 自动配 B-roll、本地 LLM 的"Co-Pilot"、多机位同步、速度曲线、人脸跟踪转竖屏 ✔。但这些都是口播和短视频的路数（封面生成、"病毒度评分"、A/B 开头测试）✔ |
| OpenCut-AI "把本地 Whisper、CLIP 视觉语义搜索、背景人声分离、多机位同步塞进了浏览器界面" | Whisper ✔，多机位同步（音频互相关）✔。另外两项对不上：CLIP 是用来"把转录片段和你自己的素材按视觉相似度匹配、自动叠成 B-roll"的，README 里没有给用户用的搜索框；"人声分离"没有找到，README 里是"视频背景抠除" ✔ |
| "用它自带的 CLIP 语义检索直接搜'拥抱'或'上台共舞'" | README 不支持这个说法 ✔。它有"自然语言命令"，但例子是"删掉开头""中间加速"这类剪辑指令，不是搜画面 ✔ |
| "jub0t/Concat，原生集成 MCP，Windows、macOS、Linux 甚至 Android" | 属实。29,018 星、3,535 个 fork，AGPL-3.0，2026-08 建仓，2026-12-21 有推送 ✔。README：内置 MCP server（`concat --mcp`）和给脚本用的 JSON-RPC API；自动字幕、人声隔离、文字转语音和声音克隆、抠除背景、色键、关键帧、多轨多时间线、4K 导出；模型下载一次后离线用 ✔ |
| "Agent 会直接在时间轴上帮你生成关键帧和轨道" | README 说 agent 可以用它剪，没有给"在对视大笑处加 75% 慢动作"这种例子；能不能一次做对没有实测 ? |
| "WeftCut / ReelTerminal：把分镜拆解、动态歌词字幕、情绪曲线转场封装成了 Agent 可调用的技能" | WeftCut/WeftCut 818 星、MIT、2026-05 建仓 ✔。README：agent 通过本地 MCP server 调用全部剪辑工具，"不捆绑任何 AI 模型"；有镜头切换检测和片段的白话描述；有代码写的动态图形（Motif）✔。来文说的三项没有找到 ✔。ReelTerminal 是另一个仓库（yuchen-ya/reelterminal，33 星），"面向 AI 视频生产的人机协同剪辑器"，助手通过它的 CLI 协作，安装包以 Windows 为主 ✔，同样没有那三项。来文的来源是一条 B 站视频，主笔没有看 ○ |
| "krillinai/OpenCreator，前身是 KrillinAI，进化成支持 Agent Skills 的开源剪辑与本地化工作台；听写和语境翻译准确率是开源界顶尖的" | 15,161 星、1,740 个 fork，Apache-2.0 ✔；"OpenCreator was formerly known as KrillinAI" ✔；以 Codex CLI 为执行引擎；视频翻译支持 123 种源语言，转写可用云端或本地 Whisper，有字幕编辑、双语字幕和配音 ✔。"剪辑"只出现在它列的一串能力里，不是主线；"准确率顶尖"没有给比较，主笔也没有找到评测 ? |
| "UVR5 免费开源" | 属实，见 §7 第 4 名 ✔ |
| 达芬奇 Magic Mask、TwelveLabs、剪映语义检索、Premiere 自动重构图、Topaz Video AI、OpusClip、Wisecut、Lalal.ai、Adobe Remix | 都是闭源产品，本篇不核对。它们各自对应的开源件列在 §5 和 §7 |

## 5. 特殊场景难在哪：十个问题

来文的三段回答里提到的痛点，加上主笔读工具时补上的，归成十个问题。

| # | 问题 | 现场素材上的具体表现 | 来文提到的闭源工具 | 开源有没有对应 |
|---|---|---|---|---|
| 1 | 听清台上说了什么 | 唱歌夹着喊话、报歌迷的名字，人声被伴奏盖着 | 剪映 AI 识别、Whisper（开源） | 有，但要先分轨再转写（§6） |
| 2 | 跟住人、竖屏重构图 | 横屏宽景里人很小，要裁成竖屏还得让两个人都在框里 | Premiere Auto Reframe、剪映跟踪 | 有半成品：检测和跟踪的底座很成熟，"把两个人的框合成一个裁切框"要自己接 |
| 3 | 画面变清楚 | 暗光噪点、手机拍糊 | Topaz Video AI | 有，但多数模型是为动画和清晰画面练的；暗光视频增强只有小仓库 |
| 4 | 人声、伴奏、欢呼拆开 | 一条音轨里三样混在一起，要分别调音量 | Lalal.ai、UVR5（开源） | 有，成熟 |
| 5 | 长素材里找到那个瞬间 | 几十分钟素材里找"拉人上台"的两分钟 | OpusClip、Wisecut、剪映语义检索 | 切片工具多，但都是按"说话"找高光；按文字搜画面有小的 |
| 6 | 情绪线索 | 谁在笑、谁在哭、观众什么时候喊起来 | 达芬奇的人脸识别分类（来文用它找反应镜头） | 表情识别有，声音里的情绪有一个；暗光远距离靠不住（判断） |
| 7 | 字幕对上、翻成中文 | 现场即兴的话要听写、断句、翻译 | 剪映、Whisper | 有，成熟 |
| 8 | 手抖 | 举着手机拍一小时 | Topaz 防抖 | 有。带陀螺仪数据的素材用 Gyroflow 效果最好，其余用 FFmpeg 的 vid.stab |
| 9 | 慢动作不卡顿 | 手机 30 或 60 帧，放慢就拖影 | Topaz 补帧 | 有，成熟 |
| 10 | 按文字找画面 | "搜'拥抱'""搜'共舞'" | TwelveLabs、剪映语义检索 | 有小的，4,619 星的 SentrySearch 和 2,011 星的 MaterialSearch |

来文还提了三件事，本篇放在"另列"（§7.3）：卡拍子（这种片子以情感为主，来文自己也说不要机械卡点）、多机位对齐、抠像；以及 Adobe Remix 对应的"音频延展"。

## 6. 整体规划：一条流水线

### 6.1 三条原则（判断）

1. **AI 找候选，人定情绪。** 转写、分轨、检索、表情分数都只能给出"这里可能有事"的候选；哪一段是"连接"，由人（或人在回路里确认过的 Agent）来定。
2. **先选段，后修画面。** 防抖、超分、补帧都慢，整场素材跑一遍不现实。先用便宜的音频和缩略图证据定下要留的几分钟，只处理这几分钟。
3. **少切多留。** 来文的这条判断主笔同意：以连接为主的片子，互动的长镜头不要切碎；AI 用在"找、稳、洗、听清"，不用在"替你决定在哪切"。

### 6.2 八步流水线

| 步 | 做什么 | 用什么（开源，星数见 §7） | 谁来判断 | 产出 |
|---|---|---|---|---|
| 1 整理 | 原片不动，登记每段素材的时长、帧率、有没有陀螺仪数据；多机位先用音频互相关对齐 | OpenCut-AI 的多机位同步是这种做法（286 星，不单独推荐，做法可以照抄）；`codonaft/sync-audio-tracks`（80 星） | 程序 | 素材清单，每段一个同步偏移量 |
| 2 拆声音 | 每段分成人声、伴奏两轨；必要时再出"其他"轨（欢呼多数落在这一轨，判断） | UVR（28,222 星，有命令行）或 Demucs（3,737 星） | 程序 | 每段两到三个音轨文件 |
| 3 听清 | 只拿人声轨去转写；唱歌的段落标成"唱歌"，不要当台词；词级时间戳 | Whisper（115,298 星）；机器吃力就用 faster-whisper（27,688 星）；要说话人区分用 WhisperX（27,035 星） | 程序 | 带时间的文字，和每个词的置信度 |
| 4 找画面 | 缩略图加文字检索、镜头切换检测、响度和欢呼峰值、表情分数 | SentrySearch（4,619 星）或 MaterialSearch（2,011 星）；FFmpeg 的镜头检测；DeepFace（23,820 星） | 程序 | 候选片段清单，每条带分数和出处 |
| 5 出叙事计划 | Agent 读完第 3、4 步的证据，按"钩子、互动、反应、收尾"排出选段、变速点、压伴奏点、字幕 | 就是 video-editor 现在的做法：Agent 写 JSON，程序校验 | 人确认 | `live_plan.json`（§9.4） |
| 6 修画面 | 只处理选中的段：防抖、提亮或超分、补帧 | Gyroflow（9,879 星）或 vid.stab（1,002 星）；Real-ESRGAN（38,319 星）或 Video2X（23,205 星）；RIFE（5,805 星） | 程序 | 修好的段落文件，登记回素材清单 |
| 7 精剪 | 按计划拼接、变速、压伴奏、重构图、加字幕 | FFmpeg；要让 Agent 动手就用 ffmpeg-skill（18,431 星）、Concat（29,018 星）或 WeftCut（818 星）的 MCP | 人终审 | 成片 |
| 8 导出和审计 | 导出；每个切点写明前后文和理由，附前后帧缩略图 | video-editor 的报告格式 | 程序 | 成片加 Markdown 报告 |

### 6.3 这种片子的剪法

来文给的几条，主笔判断可以用，补上"怎么落到开源工具"：

- **开头 5 秒的钩子**：用互动本身（伸手、捂嘴、大笑）做第一帧，不用 logo、不用空镜。从第 4 步的候选里挑分数最高的一帧。
- **长镜头留白**：互动段落整段保留，不切。来文说的"5 到 10 秒以上"可作为一个默认值，写进校验规则（§9.4）。
- **反应镜头**：台上 3 秒、台下 2 秒。这需要现场拍到了观众；只有一段素材时做不到，不要用网上的别人的画面（§13）。
- **轻微慢动作**：来文建议 70% 到 80%，把 2 秒拉成 3 秒。做法是先补帧（RIFE）再放慢，否则拖影。
- **声音的留白**：来文建议在笑声处把伴奏"轻轻压低 30%"，同时把欢呼声和笑声推高。压到 30% 的音量大约是 −3 dB，属于轻微；分轨后只压伴奏轨，人声轨不动。欢呼不会单独成轨（§7 第 4 名），"推高欢呼"在分轨后做不到，只能靠不动人声轨来保住。
- **不要做的**：机械卡点；把互动切成 1 秒一个的碎片；用生成模型"补"出现场没有的画面。

### 6.4 拿《Dancing in the Dark》的共舞互动走一遍（判断，没有实测）

假设手里是一段 12 分钟的手机横屏素材：歌中段 Springsteen 把一位观众请上台，两个人笨拙地跳了一段，最后拥抱。

1. **整理**：一段素材，没有陀螺仪数据（多数手机视频 Gyroflow 读不到 ?）。
2. **拆声音**：UVR 命令行跑一遍，得到人声轨和伴奏轨。
3. **听清**：faster-whisper 转写人声轨。预期能认出"What's your name"这类喊话，唱歌部分置信度低，全部标成"唱歌"。
4. **找画面**：SentrySearch 搜"hugging""dancing together""laughing"，FFmpeg 找镜头切换（手机大幅转动时会误报），响度曲线找欢呼峰值；DeepFace 给人脸的笑脸分数（远处、暗处的脸多半检测不到）。
5. **出计划**：Agent 把候选排成：钩子（拥抱前一秒）→ 回到伸手邀请（长镜头，整段留）→ 共舞（留，中间一处 0.75 倍速的 2 秒）→ 台下（如果拍到）→ 拥抱（留 6 秒）→ 收尾。人看过缩略图后确认。
6. **修画面**：只对这 3 分钟跑 vid.stab 和 RIFE；暗光先不超分，看效果再说。
7. **精剪**：FFmpeg 拼接；共舞那段的伴奏轨压 3 dB、人声轨不动；裁成竖屏时框住两个人（自己用 Ultralytics 的检测框取并集）。
8. **导出**：报告里写清每个切点的前后帧和理由。

这一遍里最不确定的是第 4 步：按文字搜画面在暗光演唱会素材上准不准，没有见过任何评测；表情识别在远距离小脸上的可靠性同样未知。

## 7. Top 10：处理这些问题的开源仓库

### 7.1 榜单

| # | 问题 | 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 它怎么做 | 要注意 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 听清台上说了什么 | [openai/whisper](https://github.com/openai/whisper) | 115,298 | 13,990 | 2026-08-31 | 2022-09 | MIT | 命令行一条 `whisper 音频 --model …`，多语言的语音识别和翻译 ✔ | 原版慢、吃显存；现场素材要先分轨。唱歌的识别没有保证 ? |
| 2 | 跟住人、竖屏重构图 | [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 64,446 | 12,135 | 2026-12-22 | 2022-09 | AGPL-3.0 | YOLO 的检测、分割、姿态模型；README 的例子是 COCO 上的检测和姿态估计 ✔；多目标跟踪在它的文档里（这次没有读）? | AGPL-3.0，商用要买企业许可，README 写明了 ✔。它是底座：从"框"到"裁切框"要自己写十几行 |
| 3 | 画面变清楚 | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | 38,319 | 4,644 | 2024-08-06 | 2021-07 | BSD-3-Clause | 图像和视频的复原；有 Intel、AMD、Nvidia 显卡的可执行文件 ✔ | 2024-08 之后没有推送；专门给视频的小模型是动漫用的，真人素材用通用模型逐帧处理，会闪（判断）? |
| 4 | 人声、伴奏、欢呼拆开 | [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui) | 28,222 | 2,181 | 2026-12-18 | 2020-07 | NOASSERTION（正文是 MIT，前面加了一段说明） | UVR6：界面加命令行 `UVR_CLI`，不联网也能跑 ✔ | 欢呼不会单独成轨，多半落在伴奏或"其他"轨里（判断）；要显存；许可只覆盖 UVR 自己的代码，模型各有各的许可，在下载中心逐个标出 ✔ |
| 5 | 长素材找高光 | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 24,801 | 3,053 | 2026-12-22 | 2025-07 | MIT | 贴一个链接或本地视频，自动找片段、跟拍说话的人、压字幕、出封面，内置给 agent 的 MCP ✔ | 它是为播客、访谈、游戏直播做的 ✔；拿它找演唱会的高光没有依据 ? |
| 6 | 情绪线索 | [serengil/deepface](https://github.com/serengil/deepface) | 23,820 | 3,239 | 2026-12-20 | 2020-02 | MIT | 人脸识别和属性分析（年龄、性别、情绪等）；有一个对摄像头实时画面逐帧分析的函数 ✔ | 七种基本表情；远处、暗处的小脸不可靠（判断） |
| 7 | 字幕对齐和翻译 | [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) | 20,174 | 2,546 | 2026-12-21 | 2023-10 | GPL-3.0 | 识别可用本地 faster-whisper 等多种渠道；翻译可以用大模型（含本地 Ollama），也可以用 Google、微软这类传统机器翻译；多角色配音，每一步可以停下来人工校对 ✔ | 渠道多，要自己挑；翻译质量取决于所选渠道（判断） |
| 8 | 手抖 | [gyroflow/gyroflow](https://github.com/gyroflow/gyroflow) | 9,879 | 563 | 2026-12-14 | 2021-11 | GPL-3.0 | 用相机录下的陀螺仪数据稳定画面，校正果冻效应；内置 GoPro、Sony、DJI、Insta360 等的镜头 profile ✔ | 要素材里有陀螺仪数据；没有的机器可以另用一台手机录陀螺仪再对齐 ✔ |
| 9 | 慢动作补帧 | [hzwer/ECCV2022-RIFE](https://github.com/hzwer/ECCV2022-RIFE) | 5,805 | 592 | 2025-09-10 | 2020-11 | MIT | 实时的中间帧估计；README 列了现成的图形界面（SVFI、RIFE-App、FlowFrames）和 ncnn 版本 ✔ | 论文仓库，不是直接给用户的软件；现成界面是第三方做的 |
| 10 | 按文字找画面 | [ssrajadh/sentrysearch](https://github.com/ssrajadh/sentrysearch) | 4,619 | 444 | 2026-11-22 | 2026-03 | Apache-2.0 | "输入要找的画面，返回剪好的片段"；把视频切块后直接对画面做嵌入，默认走 Google 的 Gemini Embedding 2，也可以走阿里的 DashScope 或本地的 Qwen3-VL；Apple 芯片有 MLX 加速 ✔ | Gemini 和 DashScope 两条路要把画面传到云端（判断）；本地那条路要跑一个视觉模型 |

### 7.2 逐个问题的备选

同一问题下值得知道的入围仓库，没有全列（116 个的完整名单在数据目录的 `04_shortlist.tsv`）。星数、fork、日期都是 2026-12-22 复核的 ✔。

| 问题 | 备选 | Stars | forks | 最后推送 | 建仓 | 许可证 | 一句话 |
|---|---|---|---|---|---|---|---|
| 听清 | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | 56,336 | 6,437 | 2026-12-11 | 2022-09 | MIT | Whisper 的 C++ 移植，CPU 和 Apple 芯片上跑得动 ✔ |
| 听清 | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 27,688 | 2,436 | 2026-12-21 | 2023-02 | MIT | 自述比原版快 4 倍、省内存 ✔ |
| 听清 | [m-bain/whisperX](https://github.com/m-bain/whisperX) | 27,035 | 2,809 | 2026-11-21 | 2022-12 | BSD-2-Clause | 词级时间戳加说话人区分 ✔ |
| 听清 | [chidiwilliams/buzz](https://github.com/chidiwilliams/buzz) | 23,583 | 1,770 | 2026-12-21 | 2022-09 | MIT | 桌面界面，离线转写和翻译 ✔ |
| 听清、情绪 | [QwenAudio/SenseVoice](https://github.com/QwenAudio/SenseVoice) | 9,975 | 868 | 2026-12-21 | 2024-07 | MIT | 中、粤、英、日、韩语识别，带情绪标签和音频事件标签，一条命令出字幕 ✔ |
| 找高光 | [mli/autocut](https://github.com/mli/autocut) | 7,888 | 837 | 2026-12-21 | 2022-10 | Apache-2.0 | 中文项目：自动生成字幕，选句子，按句子裁视频；2026 年加了 Apple 芯片的 MLX 转写后端 ✔ |
| 找高光 | [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | 6,856 | 1,278 | 2026-12-18 | 2024-06 | MIT | 自称 Opus Clip 等切片工具的开源替代，把长视频变成 9:16 的竖屏短片 ✔ |
| 找高光 | [modelscope/FunClip](https://github.com/modelscope/FunClip) | 6,726 | 810 | 2026-12-21 | 2023-05 | MIT | ModelScope 出的按台词剪视频的工具，另有按大模型剪的路数 ✔ |
| 找高光 | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6,545 | 853 | 2026-12-19 | 2020-04 | Unlicense | 命令行：按响度等信号自动剪掉没人说话的空档 ✔ |
| 找画面 | [chn-lee-yumi/MaterialSearch](https://github.com/chn-lee-yumi/MaterialSearch) | 2,011 | 219 | 2026-09-21 | 2023-03 | GPL-3.0 | 本地素材的语义搜索：按文字或按截图找视频片段，模型是中文 CLIP，可全本地 ✔ |
| 找画面 | [IliasHad/orcah-studio](https://github.com/IliasHad/orcah-studio) | 1,889 | 125 | 2026-11-18 | 2025-10 | AGPL-3.0 | 自托管的视频知识库：转写、帧分析、多模型嵌入，按自然语言搜视频或单个场景；README 自己说还在开发中 ✔ |
| 字幕 | [Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo) | 19,756 | 2,190 | 2026-12-17 | 2024-08 | Apache-2.0 | Streamlit 界面一键：Qwen3-ASR 识别加强制对齐、字幕断句、翻译、配音 ✔ |
| 字幕 | [krillinai/OpenCreator](https://github.com/krillinai/OpenCreator) | 15,161 | 1,740 | 2026-12-22 | 2024-12 | Apache-2.0 | 见 §4；123 种源语言的视频翻译 ✔ |
| 字幕 | [smacke/ffsubsync](https://github.com/smacke/ffsubsync) | 8,002 | 330 | 2026-07-24 | 2019-02 | MIT | 把现成的字幕对到视频上，不限语言 ✔ |
| 拆音轨、人声增强 | [modelscope/ClearerVoice-Studio](https://github.com/modelscope/ClearerVoice-Studio) | 4,735 | 396 | 2025-08-14 | 2024-11 | Apache-2.0 | 阿里的语音处理工具箱：增强、分离、超分辨率、目标说话人提取 ✔ |
| 拆音轨 | [adefossez/demucs](https://github.com/adefossez/demucs) | 3,737 | 349 | 2026-10-26 | 2023-11 | MIT | `demucs 音频` 一条命令出鼓、贝斯、人声、其他四轨 ✔ |
| 画面 | [k4yt3x/video2x](https://github.com/k4yt3x/video2x) | 23,205 | 2,037 | 2026-03-07 | 2018-02 | AGPL-3.0 | 一个壳子装了 Real-ESRGAN、Real-CUGAN、RIFE，超分和补帧两种模式，Windows 和 Linux ✔ |
| 画面 | [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) | 8,438 | 1,411 | 2024-07-21 | 2018-04 | Apache-2.0 | 图像和视频复原的工具箱（超分、去噪、去模糊）；Real-ESRGAN 是同一组的项目，README 里列着 ✔ |
| 画面、暗光 | [zkawfanx/StableLLVE](https://github.com/zkawfanx/StableLLVE) | 165 | 24 | 2022-09-02 | 2021-03 | MIT | CVPR 2021 暗光视频增强的论文代码 ✔；这个方向只有这种小仓库 |
| 防抖 | [georgmartius/vid.stab](https://github.com/georgmartius/vid.stab) | 1,002 | 127 | 2026-08-14 | 2011-11 | NOASSERTION（LGPL-2.1） | FFmpeg 用的防抖库，什么素材都能用 ✔ |
| 跟住人 | [facebookresearch/sam2](https://github.com/facebookresearch/sam2) | 20,401 | 2,633 | 2026-05-30 | 2024-07 | Apache-2.0 | 图像和视频的通用分割与跟踪（Segment Anything 的视频版）；底座 ✔ |
| 跟住人 | [gaomingqi/Track-Anything](https://github.com/gaomingqi/Track-Anything) | 7,009 | 509 | 2025-12-13 | 2023-04 | MIT | 点几下就能跟踪和分割视频里的对象，镜头切换也能续上 ✔ |
| 补帧 | [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | 1,083 | 142 | 2026-08-27 | 2021-06 | MIT | 在 RIFE 和 SAFA 上做的实用版 ✔，2026-08 还在更新 |
| 补帧 | [google-research/frame-interpolation](https://github.com/google-research/frame-interpolation) | 3,156 | 333 | 2024-08-10 | 2022-01 | Apache-2.0 | 谷歌的 FILM，TensorFlow 2 的官方实现 ✔；已归档 |

### 7.3 另列的几类

| 类别 | 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | 说明 |
|---|---|---|---|---|---|---|---|
| 卡拍子 | [librosa/librosa](https://github.com/librosa/librosa) | 10,328 | 1,340 | 2026-12-22 | 2012-10 | ISC | Python 的音频分析库；节拍、速度、起点检测是它的常用功能 ○；要写代码 |
| 卡拍子 | [CPJKU/beat_this](https://github.com/CPJKU/beat_this) | 536 | 88 | 2026-05-28 | 2024-04 | MIT | ISMIR 2024 的节拍跟踪器，有命令行 ✔ |
| 卡拍子 | [mjhydri/BeatNet](https://github.com/mjhydri/BeatNet) | 546 | 83 | 2026-04-13 | 2021-05 | CC-BY-4.0 | 实时和离线的节拍、小节、速度、拍号跟踪 ✔ |
| 按音乐剪长片 | [GVCLab/CutClaw](https://github.com/GVCLab/CutClaw) | 1,033 | 116 | 2026-04-17 | 2026-03 | 无 | 论文代码："靠音乐同步、agent 剪几小时的素材"，先出字幕，再多代理排镜头、选时间点、验收 ✔ |
| 多机位 | [Ekaanth/OpenCut-AI](https://github.com/Ekaanth/OpenCut-AI) | 286 | 71 | 2026-09-23 | 2026-03 | MIT | 音频互相关对齐多机位，见 §4 |
| 多机位 | [codonaft/sync-audio-tracks](https://github.com/codonaft/sync-audio-tracks) | 80 | 11 | 2026-02-12 | 2018-07 | Apache-2.0 | 算两条音轨相差多少、输出一条平移过的音轨（互相关）✔ |
| 多机位（演唱会专用） | [allisonnicoledeal/VideoSync](https://github.com/allisonnicoledeal/VideoSync) | 195 | 34 | 2020-03-26 | 2013-07 | 无 | 把观众各自拍的同一场演出的视频按音频对齐、多角度一起看的网页应用；2020 年后没有推送，没有许可证文件 ✔ |
| 拍摄端 | [redoskance/no-strobe](https://github.com/redoskance/no-strobe) | 8 | 1 | 2026-11-07 | 2026-11 | WTFPL | 手机相机应用，拍演唱会时避开 LED 灯造成的频闪和条纹；安卓上实时可用，README 说 iOS 还不行；另有电脑端的后期处理 ✔ |
| 抠像 | [PeterL1n/RobustVideoMatting](https://github.com/PeterL1n/RobustVideoMatting) | 9,735 | 1,210 | 2024-04-02 | 2021-08 | GPL-3.0 | 专为抠人像做的视频抠像，字节跳动的项目 ✔ |
| 抠像 | [nadermx/backgroundremover](https://github.com/nadermx/backgroundremover) | 8,233 | 666 | 2026-07-10 | 2021-05 | MIT | 命令行，用 AI 去掉图片和视频的背景 ✔ |
| 音频延展 | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 24,077 | 2,740 | 2026-03-03 | 2023-06 | MIT | Meta 的音频生成（AudioGen、MusicGen，文字生成音频和音乐）✔；能不能做出 Adobe Remix 那种"把 40 秒的曲子拉成 25 秒"的结果，没有核实 ? |
| 修脸 | [sczhou/CodeFormer](https://github.com/sczhou/CodeFormer) | 18,297 | 3,733 | 2025-11-18 | 2022-06 | NOASSERTION（S-Lab 1.0，限非商业） | 人脸复原；许可不允许商用 ✔ |
| 通用底座 | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | 70,095 | 15,101 | 2026-12-22 | 2011-04 | NOASSERTION（多数文件是 LGPL-2.1） | 拼接、变速、调音量、压字幕、防抖（vid.stab）都靠它 |
| 通用底座 | [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | 47,400 | 2,462 | 2026-12-16 | 2016-10 | GPL-2.0 | 无损粗剪，27 文档通用榜第 4 |

## 8. 剪辑器对照：来文点名的五个，和能让 Agent 开的几个

| 仓库 | Stars | forks | 最后推送 | 建仓 | 许可证 | Agent 怎么操作它 | 对这种素材有什么用 | 现状 |
|---|---|---|---|---|---|---|---|---|
| [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | 100,832 | 10,139 | 2026-09-24 | 2025-06 | MIT | 规划里的 MCP server，还没有 | 今天没有：主仓库是重写版 | README 自己让今天去用旧版；旧版 `opencut-classic`（310 星）已归档 ✔ |
| [jub0t/Concat](https://github.com/jub0t/Concat) | 29,018 | 3,535 | 2026-12-21 | 2026-08 | AGPL-3.0 | 内置 MCP server 和 JSON-RPC，"一行配置" ✔ | 自动字幕、人声隔离、抠像、关键帧、多轨，都能用上；本地离线 | 来文推荐里最站得住的一个；AGPL |
| [krillinai/OpenCreator](https://github.com/krillinai/OpenCreator) | 15,161 | 1,740 | 2026-12-22 | 2024-12 | Apache-2.0 | 本身就是 Codex CLI 驱动的工作台，带技能和 MCP ✔ | 翻译、双语字幕、配音；不是剪辑器 | 翻译这一环可以用 |
| [WeftCut/WeftCut](https://github.com/WeftCut/WeftCut) | 818 | 108 | 2026-12-21 | 2026-05 | MIT | 本地 MCP server 暴露全部剪辑工具，每次改动可撤销、可对比 ✔ | 镜头切换检测和片段的白话描述，正对"先看懂素材"这一步 | 很新；不捆绑模型，理解画面要自己接 |
| [Ekaanth/OpenCut-AI](https://github.com/Ekaanth/OpenCut-AI) | 286 | 71 | 2026-09-23 | 2026-03 | MIT | 自然语言命令和"Co-Pilot"计划，走本地 LLM ✔ | 多机位同步、CLIP 配 B-roll、人脸跟踪转竖屏、速度曲线 | 三个月没推送；口播短视频的路数 |
| [yuchen-ya/reelterminal](https://github.com/yuchen-ya/reelterminal) | 33 | 3 | 2026-11-17 | 2026-08 | MIT | 给外部助手的 CLI ✔ | 时间线和版本对比；字幕用本地的 Qwen 或 SenseVoice，能做响度、静音、节拍分析 ✔ | 安装包以 Windows 为主 ✔ |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 111,649 | 10,481 | 2026-12-22 | 2026-03 | Apache-2.0 | 给 agent 写 HTML 渲染成片；也能"带自己的素材来"得到逐帧可改的工程 ✔ | 叠字、动态图形 | 27 文档 AI 工作室榜第 3 |
| [browser-use/video-use](https://github.com/browser-use/video-use) | 32,634 | 3,745 | 2026-10-08 | 2026-04 | MIT | 把素材丢进文件夹，和 Claude Code 对话出 `final.mp4` ✔ | 剪掉口癖和空档、叠动画 ✔ | 也是口播的路数；27 文档技能榜第 3 |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 18,431 | 1,387 | 2026-12-22 | 2026-09 | MIT | 41 个 FFmpeg 工具带一份 agent 能读的契约，加 MCP server；流程是探测、剪、检查、验收 ✔ | README 的例子里有"清洗手机素材""双机位的讲话""调色、慢动作和重构图""校平地平线" ✔ | 最接近 §9 渲染层的现成品；27 文档技能榜第 8 |
| [storytold/filmcraft](https://github.com/storytold/filmcraft) | 20,201 | 7,938 | 2026-12-22 | 2026-09 | Apache-2.0 | 每个菜单项和拖拽都是带编号的命令；650 多个引擎命令有命令行，也能按 MCP 工具调用 ✔ | 专业非线剪辑，剪辑、调色、声音 | 27 文档通用榜第 11；人和 Agent 都能动手 |
| [openfilm/openfilm](https://github.com/openfilm/openfilm) | 11,056 | 1,145 | 2026-12-21 | 2026-10 | MIT | 把任何编码 agent 变成视频 agent，带能改任何东西的编辑器 ✔ | 会自己找素材，也能用自己的素材库 ✔ | 27 文档归在"agent 全流程"一类 |
| [Augani/openreel-video](https://github.com/Augani/openreel-video) | 6,842 | 1,054 | 2026-12-21 | 2026-01 | MIT | README 里有给 agent 的接入指南和 MCP 的链接（这次只读了 README）；可选的 AI 对话会把预览帧发到你选的服务端 ✔ | 浏览器里的剪辑器，自称开源版 CapCut ✔ | 27 文档另列过 |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | 16,019 | 1,634 | 2026-12-22 | 2012-04 | GPL-3.0 | README 里没有 agent 接口 ✔ | 传统剪辑器 | 27 文档另列 |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | 6,369 | 627 | 2026-12-22 | 2015-09 | GPL-3.0 | README 里没有 agent 接口 ✔ | 传统剪辑器 | 27 文档另列 |
| [GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft) | 5,340 | 767 | 2026-10-14 | 2024-07 | Apache-2.0 | 用代码生成剪映草稿，再进剪映精修 ✔ | 国内常见的最后一站 | 27 文档提过 |

## 9. 怎么并进 video-editor（设计，判断）

### 9.1 保留什么，换什么

| 保留 | 换 |
|---|---|
| 程序只取证和校验，Agent 负责判断 | 证据：从"静音和转录"扩成"音轨、节拍、镜头、画面检索、表情" |
| 计划是 JSON，可以离线复核，改了重渲染 | 计划：从"只删"扩成"留、删、变速、压伴奏、重构图、字幕" |
| 不覆盖源片；失败不替换已有成片 | 渲染：从单源拼接扩成多音轨，重活只做选中的段 |
| 每一步出 Markdown 审计报告 | 云端：原来只有 ASR 上云；分轨、节拍、表情都本地，文字搜画面让用户选本地或云 |
| `cut`、`review`、`render` 三个命令的形状 | 新增 `live` 子命令，和原来的口播流程并存，不改动 `cut` 的行为 |

### 9.2 新的流程

```bash
# 第一步：取证。给一个目录或一个视频，按开关决定收集哪些证据
bash scripts/run.sh live /path/to/footage --stems --transcribe --beats --shots --visual-index --faces
#   产出 .<name>_work/live_context.json；Agent 读完写同目录的 live_plan.json

# 第二步：按计划导出
bash scripts/run.sh live /path/to/footage --live-plan .<name>_work/live_plan.json -o /path/to/out.mp4

# 复核和重渲染，和原来一样
bash scripts/run.sh live-review /path/to/footage
bash scripts/run.sh live-render /path/to/footage -o /path/to/out.mp4
```

### 9.3 `live_context.json` 里有什么

| 字段 | 内容 | 从哪来 |
|---|---|---|
| `clips` | 每段素材的路径、时长、帧率、有没有陀螺仪数据、多机位的同步偏移 | ffprobe；音频互相关 |
| `stems` | 每段的人声轨、伴奏轨、"其他"轨的文件路径；每秒的响度 | UVR 或 Demucs 的命令行 |
| `speech` | 人声轨上的转写，词级时间和置信度；唱歌的段落单独标 `singing` | faster-whisper 或 whisper.cpp，本地 |
| `beats` | 拍点、速度、小节线 | beat_this 的命令行，或写几行 librosa |
| `loudness` | 每秒的响度，欢呼峰值的前若干个时间点 | 复用现在的 `audio_extractor.py` |
| `shots` | 镜头切换的时间点 | FFmpeg 的 `select='gt(scene,…)'` |
| `visual_hits` | 每条文字查询命中的片段和分数 | SentrySearch 或 MaterialSearch |
| `faces` | 按秒的人脸框、笑脸和情绪分数 | DeepFace |
| `enhanced` | 第 6 步修好的段落文件，登记回这里 | Gyroflow、vid.stab、Real-ESRGAN、RIFE 的命令行 |

和现在一样，这个文件只给 Agent 读。`speech` 里的字可能错，`visual_hits` 的分数只是排序线索，这两点要写在文件开头。

### 9.4 `live_plan.json` 能写哪些操作

| 操作 | 字段 | 程序怎么校验 |
|---|---|---|
| `keep` | 哪段素材、起止时间、`why` | 起止在素材范围内；`why` 必须引用 `live_context.json` 里的条目 |
| `drop` | 同上 | 同上 |
| `ramp` | 起止时间、速度曲线、要不要补帧、`why` | 低于 0.5 倍一律拒绝；不补帧时最低 0.75 倍；补帧时对应的 `enhanced` 文件必须已存在 |
| `duck` | 起止时间、压哪一轨、降多少分贝、`why` | 只能压伴奏轨和"其他"轨；人声轨最多降 3 分贝；伴奏最多降 12 分贝 |
| `reframe` | 起止时间、跟哪几个人、画幅、最大放大倍数 | 只对有 `faces` 的段落开放；最大 1.6 倍（判断） |
| `caption` | 起止时间、文字、语言、`source` | `source` 只能是 `speech`（原话）、`translation`（译文）或 `annotation`（说明），每种在字幕样式上区分 |
| `crossfade` | 两个保留段之间、时长 | 不超过 500 毫秒 |

另外三条全局规则，沿用现在的"宁可漏删，不要误删"：

1. **长镜头保护**：`speech` 或 `visual_hits` 标为互动的段落，`keep` 不得短于 5 秒，除非计划里写了理由。
2. **切点落点**：两个保留段相接的地方，默认要求落在拍点或乐句边界的正负 120 毫秒内；可以关。
3. **默认关的三样**：慢动作、重构图、换音源。计划里要用，必须逐条打开并写理由。

### 9.5 渲染层怎么接

- **一个源片**：新写 `live_assembler.py`，把计划翻成一条 FFmpeg 的 `filter_complex`：`amix` 混三轨、`volume` 包络压伴奏、`setpts` 变速、`crop` 跟着人脸框走、`subtitles` 压字幕。编码和淡化的处理照搬现在的 `video_assembler.py`。
- **多个源片或多机位**：先导出 OTIO 或 FCPXML，交给剪辑器终审；或者直接通过 MCP 交给 Concat、WeftCut 去摆时间轴。
- **不想自己写这一层**：ffmpeg-skill 的 41 个工具已经覆盖剪、裁、变速、响度、字幕、去噪、校平地平线，而且带 MCP；`live` 的第二步可以直接调它，再把它的验收结果写进审计报告。

### 9.6 分三步做，前面加一步试跑

| 步 | 做什么 | 改哪里 | 做完能用它做什么 |
|---|---|---|---|
| 0 | 不改代码，手工把 §6.2 走一遍 | 无 | 验证这条流水线在真实素材上哪一步最不准，再决定先做哪一块 |
| 1 | 证据层 | 新增 `scripts/live_context.py`；`video_editor.py` 加 `live` 子命令；`audio_extractor.py` 扩成多轨 | 一条命令出 `live_context.json` 和一份"候选片段"报告 |
| 2 | 计划层和单源渲染 | 新增 `scripts/live_plan.py`（校验）和 `scripts/live_assembler.py`；SKILL.md 加一节写 Agent 怎么判断 | Agent 写计划、程序导出、报告可审 |
| 3 | 多机位和交接剪辑器 | `live_context.py` 加同步；渲染层加 OTIO 或 MCP | 多段素材一起剪，终审在剪辑器里 |

### 9.7 红线

- 不自动替换成录音室原声，不做"音频延展"后冒充现场；这两件事只留给人在剪辑器里决定（§13）。
- 情绪判断必须有人确认过才导出。
- 不自动发布。
- 上传素材到云（Gemini 的嵌入接口之类）必须由用户在开关里明确打开。

## 10. 怎么选（判断）

| 你的情况 | 建议 | 理由 |
|---|---|---|
| 只想快点剪出一条，不想装模型 | Concat（界面）加 pyVideoTrans（字幕） | 两个都是装好就用；Concat 的人声隔离、自动字幕、关键帧都在一个应用里。AGPL 对个人使用没有影响 |
| 想照来文的"极简闭环"走（UVR5 分轨，再进剪映专业版） | 分轨这一步成立；剪映不是开源的，本篇不评 | 开源的对应做法是 §6.2 的第 2 步加第 7 步；剪映的自动识别、卡点、补帧在演唱会素材上准不准，没有依据 |
| 用 Claude Code 这类助手，想对话着剪 | ffmpeg-skill；要时间轴就用 Concat 或 WeftCut 的 MCP | ffmpeg-skill 的例子里就有清洗手机素材、慢动作和重构图、双机位 |
| 想把这套流程做成自己的技能 | 按 §9 扩 video-editor；证据层用 UVR、faster-whisper、MaterialSearch、DeepFace 的命令行 | video-editor 的骨架最适合这种"证据多、要判断、要审计"的场景 |
| 素材多、要找画面 | SentrySearch（准一些，要跑模型）或 MaterialSearch（全本地、中文） | 两个都小，没有在演唱会素材上的评测 |
| 机器没有显卡 | whisper.cpp、beat_this 的 CPU 路线、vid.stab、FFmpeg | 分轨和超分在没有显卡的机器上不现实 |
| 要商用（替演出方、MCN 做这条线） | 避开 Ultralytics、Video2X、Concat（AGPL）、CodeFormer（限非商业）；用 UVR 要逐个看模型的许可；表演者和歌曲的授权另算 | 许可和版权是两件事，见 §13 |

## 11. 落选与撞名

**落选的几类**：

- **27 文档已经排过的**：HyperFrames、Remotion、video-use、ffmpeg-skill、OpenMontage、Concat 的名次以 27 文档为准，这里只说它们和现场素材的关系。
- **做视频生成和代码渲染的**：OpenMontage（90,272 星）、OpenMotion（20,583 星）、Remotion（80,798 星）。它们不做"修已有素材"这件事。
- **做片子的技能包**：搜"剪辑 skill"出来的前几名多数是"AI 做短剧、宣传片"的技能包，主业是生成素材，不是处理已有素材 ○（只看了仓库描述）。真做剪辑的几个是让剪映或 Codex 插件去执行的：jianying-editor-skill（715 星）、chengfeng-videocut-skills（3,341 星）✔。
- **抢票软件**：搜"演唱会"出来的前 20 个里 6 个是这类，其余和视频无关 ○。
- **会议、听写类**：meetily、OpenWhispr、voicebox 这类听写、会议记录、配音应用，主业不是处理视频 ○（只看了仓库描述）。
- **停更或归档的**：GFPGAN（37,734 星，2024-07 之后没推送）、FILM（已归档）、DAIN（8,305 星，2023-02 之后没推送）、ClearerVoice（2025-08 之后没推送）、StableLLVE（2022 年停）。

**撞名**：

- "OpenCut"有三个仓库：重写中的主仓库、已归档的 `opencut-classic`、别人的分支 OpenCut-AI。来文说的"OpenCut 生态"是这三件。
- "Concat"：`jub0t/Concat` 是剪辑器；FFmpeg 里也有一个叫 concat 的滤镜，搜的时候会混。
- "KrillinAI"：仓名已经改成 OpenCreator，但旧链接 `krillinai/KrillinAI` 不会跳到新仓库：接口把它解析到了另一个 2026-12-17 才建的 2 星仓库（创始人的个人主页仓库）。要找它，用 `krillinai/OpenCreator` ✔。
- "RIFE"：论文仓库是 `hzwer/ECCV2022-RIFE`，实用版是 `hzwer/Practical-RIFE`，还有一堆第三方的界面；来文说"补帧"时没有区分。
- "Qwen2.5-VL"和"Qwen3-VL"：接口把两个名字解析到了同一个仓库。
- "video-editor"：`oil-oil/video-editor` 只有 54 星；候选池里仓名带 video-edit 的仓库有 41 个，多数和它无关。

## 12. 难点与现实差异

1. **来文把几件事说早了。** OpenCut 的 MCP 还在规划里；OpenCut-AI 的人声分离和搜画面在 README 里找不到；WeftCut 的三项技能不存在。真正今天就能"让 Agent 操作时间轴"的是 Concat、WeftCut、ffmpeg-skill、FilmCraft 这几个 ✔（OpenReel 的 README 也给了接入文档，这次没有细读）。
2. **这类素材没有专门的工具，拼出来的流水线每一环都有损耗。** 分轨后的人声轨仍然带着混响和合唱；转写在唱歌段不可靠；按文字搜画面在暗光素材上准不准没有人测过。
3. **开源的画质增强是为动画和清晰画面练的。** Real-ESRGAN 专门给视频的小模型是动漫模型；暗光视频增强只有 165 星的论文代码。
4. **"情绪"这一环最弱。** DeepFace 给的是七种基本表情，SenseVoice 给的是声音里的情绪标签；"两个人之间的连接"这种判断，现在的开源工具给不出，只能由人来做。
5. **显卡是硬门槛。** 分轨、转写、补帧、超分、语义检索，没有一样在不带显卡的机器上舒服。
6. **许可要逐个看。** AGPL 的有 Ultralytics、Video2X、Concat、orcah-studio，还有 2026-11 才建仓的 neonclipping（3,728 星，README 写着许可自 2026-11-24 起是 AGPL-3.0）；限非商业的有 CodeFormer、ProPainter、Waifu2x 的那个界面；UVR 的许可接口识别不出来，文件正文其实是 MIT，但只覆盖它自己的代码，模型各有各的许可。§7 的表里逐个写了。
7. **数字会变。** Concat 27 文档记的是 28,805 星，今天 29,018；§8 的剪辑器多数建仓不到两年；§7 的 Top 10 里只有两个（AutoClip、SentrySearch）。
8. **按问题搜工具，搜索结果不是全集。** 两轮 78 组查询里，Ultralytics、Real-ESRGAN、Demucs、librosa、FFmpeg 这些默认选项一个都没出现，是主笔按记忆补查的（§2）。候选池只能说明"这些查询搜到了什么"，别的问题下可能还有同样漏掉的。
9. **本篇没有实测。** §6.4 那一遍是推演，不是跑出来的结果。

## 13. 中国特殊情况

1. **版权是第一道坎。** 《著作权法》第三十九条：表演者有权"许可他人从现场直播和公开传送其现场表演""许可他人录音录像""许可他人通过信息网络向公众传播其表演"；第五十二条列明"未经表演者许可……录制其表演的"属于侵权行为 ✔（中国政府网上的法律全文，节选在数据目录的 `09_legal/`）。第三十九条末款还写着，被许可人按这几项方式使用作品，"还应当取得著作权人许可，并支付报酬" ✔。观众拍的视频自己留着看是一回事；剪好了发到平台上，就是"通过信息网络向公众传播"。歌曲本身的词曲版权另算，来文建议的"垫入官方录音室原声"等于再叠一层录音制品的版权。多数演唱会也明文禁止拍摄（判断，没有逐场核对 ?）。
2. **工具在国内拿得到，模型不一定。** UVR、Whisper、RIFE 的模型多放在 Hugging Face 上，本机直连不稳定（[playbook](./playbook/README.md) 里记过 Hugging Face 连不上时改查 ModelScope 的接口）。pyVideoTrans、FunClip、ClearerVoice、pyJianYingDraft 出自国内团队，对中文素材更上心（判断）。
3. **最后一站多半是剪映。** pyJianYingDraft 能用代码生成剪映草稿（5,340 星）✔；27 文档讲国内短剧工具时也记过"最后进剪映精修"这条路。
4. **video-editor 的 ASR 走的是阿里云百炼**，国内不用代理就能用；换成 Whisper 一类本地模型，反而不需要网络（判断）。
5. **商用要绕开 AGPL 和非商业许可**（§10 最后一行）。

## 14. 未能核实

- 所有工具在真实演唱会素材上的效果：没有安装、没有运行。§6.4 是推演。
- Ultralytics 的多目标跟踪在文档里的具体用法，这次没有读。
- 手机自带的视频里有没有 Gyroflow 能读的陀螺仪数据（和机型有关）。
- AutoClip、SentrySearch、MaterialSearch 在音乐和暗光素材上的表现。
- WeftCut、ReelTerminal 的介绍视频（B 站）里演示的功能，主笔没有看。
- OpenCut 旧版的多轨编辑、OpenCreator"翻译准确率顶尖"的说法。
- 各地演唱会场馆对拍摄的规定。
- audiocraft 能不能做到 Adobe Remix 那种"按节拍无缝改长度"。

## 15. 搜索词

GitHub 搜索两轮共 78 组，原文在 `data/live-concert-video-editing/01_queries_input.tsv` 和 `01b_queries_round2.tsv`。

| 组 | 查询 |
|---|---|
| 剪辑器（15 组） | capcut alternative；video editor mcp；capcut mcp；剪映 mcp；premiere mcp；davinci resolve mcp；video editing agent；video editing skill；剪辑 skill；AI video editor；open source video editor；text-based video editing；video editor rust；nonlinear video editor；timeline mcp |
| 音频（6 组） | vocal remover；music source separation；stem separation；speech enhancement；audio denoising；人声分离 |
| 听写与字幕（9 组） | whisper；whisperx；faster-whisper；whisper subtitles；lyrics transcription；forced alignment；video translation dubbing；subtitle generator；字幕 生成 |
| 找画面（9 组） | video semantic search；CLIP video search；video search engine；highlight detection video；auto clip；video highlight detection；video moment retrieval；emotion recognition；video captioning |
| 画面（12 组） | video stabilization；gyroflow；video super resolution；video frame interpolation；slow motion video；low light enhancement；video denoising；auto reframe；video object tracking；face restoration；补帧；视频 超分 |
| 节拍与同步（6 组） | beat detection；beat tracking；audio sync video；multicam sync；music video editor；卡点 |
| 中文与场景（4 组） | 自动剪辑；智能剪辑；剪辑 agent；concert video |
| 只搜 README（6 组） | `"concert" in:readme "setlist"`；`"multi-cam" in:readme sync audio`；`"MCP" in:readme "video editor" timeline`；`"演唱会" in:readme 剪辑`；`"slow motion" in:readme "frame interpolation"`；`"beat" in:readme "auto edit"` |
| 代码（3 组） | `filename:SKILL.md` 加 剪辑、video editing、ffmpeg edit 各一组 |
| 第二轮补查（8 组） | sync videos audio cross-correlation；multi camera synchronization audio；beat sync video editor；music video automatic editing beat；live concert；演唱会；low-light video enhancement；singing voice separation |

另外读了：`oil-oil/video-editor` 的 SKILL.md、README 和 `scripts/` 下 7 个脚本；来文点名的 7 个仓库的 README、两个演唱会专用小仓库的 README；9 个许可证接口没有识别出来的仓库的许可原文开头；中国政府网上《著作权法》的全文。网页搜索 1 次（著作权法里表演者权的条文），顺着它给出的条文号去中国政府网核了原文。
