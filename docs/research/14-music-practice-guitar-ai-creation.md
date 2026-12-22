# 14 · 音乐：练习、吉他弹唱与 AI 音乐创作

> 调研日：2026-12-18。星数、fork 数、归档状态由主笔用 GitHub 仓库 API 逐一复核；网站的标题与描述由主笔本机抓取确认；仓库功能细节、部分页面内容由 3 个子代理读取后报告。
> 证据标注：`✔` 主笔亲自读到（GitHub API、README、页面标题与描述）；`○` 子代理读原文后转述，或仅见检索摘要，主笔未复核；`?` 未核实或没找到。
> 相关：[按问题看：算命、万能下载、热门领域与技能市场](./13-problem-first-usecases.md)（本篇的口径与做法相同）· [GitHub 榜单](./01-github-top-repos.md) · [中国特殊情况](./08-china-context.md)

## 1. 结论先行

1. **三个问题的开源热度差一个量级。** 练琴与吉他弹唱工具最高 3,210 星；AI 辅助练习（分轨等）最高 28,576 星；AI 音乐创作最高 39,682 星 ✔。想用 AI 的人多，专门做"练琴"的开源项目小。
2. **AI 音乐创作榜由三类主导**：AI 翻唱与变声（RVC 39,682 星、so-vits-svc 27,996 星）、歌曲生成基础模型（ACE-Step 1.5、YuE、MusicGen）、本地"类 Suno"界面（ace-step-ui）✔。
3. **练琴场景里最热的 AI 能力是分轨**：Spleeter 28,576 星、Ultimate Vocal Remover 28,086 星、Demucs 10,454 星——把一首歌拆成人声和伴奏，用来跟练或做伴奏 ✔。
4. **练琴与弹唱的日常使用被商业产品接住了**：曲谱看 Ultimate Guitar（"1M+ songs catalog"）、六线谱播放用 Songsterr、分轨跟练用 Moises；开源多在底层引擎（alphaTab、OpenSheetMusicDisplay）✔。
5. **AI 音乐创作国内可直连的不少**：海绵音乐（抖音旗下，页面标免费）、Mureka、网易天音、Flow Music（riffusion.com 现在落到这里）本机都能打开 ✔；Suno 本机超时。
6. **这个方向迭代快、归档多**：AI 音乐榜 Top 10 里 2 个已归档（so-vits-svc、jukebox），AI 辅助练习榜的 Demucs 也已归档 ✔。
7. **星数异常又发现一例，和 13 文档是同一个账号**：NaSuno-SongHumanizer 5,926 星对 8 个 fork，比例约 740；算命榜里被移出的 SoulMatrix 也来自这个账号 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 练习音乐 / 吉他弹唱 | 仓库的主要用途是帮一个人练琴、学乐理、练耳、视奏、调音、打拍子，以及吉他专用工具（六线谱、和弦谱、效果器与音箱建模）。制谱软件、面向开发者的渲染库、资料合集另列 |
| AI 辅助练习 | 分轨、和弦识别、音高跟踪、音频转 MIDI、节拍跟踪这类仓库，按星数单列一张子榜 |
| AI 音乐创作 | 歌曲 / 音乐生成、歌声合成与 AI 翻唱、普通人能用的创作界面、歌词与伴奏。只做语音朗读的 TTS 不入，除非明确支持唱歌或生成音乐 |
| 网站 | 一个细分类目最多 1 个，全球和中国都要有。没有流量数据，排序是判断 |
| 怎么排 | 仓库按 GitHub 星数；同时列 fork 数，用来识别星数异常 |
| 方法 | 3 个子代理分头检索（GitHub 搜索合计 50 组以上）；主笔复核约 60 个仓库的 API 数据、24 个网站的可达性 |

## 3. "练习音乐 / 吉他弹唱"开源仓库 Top 10

| # | 仓库 | Stars | forks | 最后推送 | 子领域 | 用 AI | 许可证 | 一句话功能 |
|---|---|---|---|---|---|---|---|---|
| 1 | [sdatkinson/neural-amp-modeler](https://github.com/sdatkinson/neural-amp-modeler) | 3,210 | 311 | 2026-12-18 | 吉他音箱建模 | 是 | MIT | 用神经网络模拟吉他音箱 ✔；配套插件 NeuralAmpModelerPlugin 3,127 星 ✔ |
| 2 | [GuitarML/SmartGuitarAmp](https://github.com/GuitarML/SmartGuitarAmp) | 1,342 | 61 | 2023-04-11 | 吉他音箱建模 | 是 | Apache-2.0 | 用神经网络模拟电子管音箱的吉他插件 ✔ |
| 3 | [GuitarML/NeuralPi](https://github.com/GuitarML/NeuralPi) | 1,235 | 60 | 2024-01-18 | 吉他效果器 | 是 | GPL-3.0 | 树莓派吉他效果器，用神经网络模拟真实音箱与效果 ✔ |
| 4 | [Lucas0623z/NoteLite](https://github.com/Lucas0623z/NoteLite) | 1,090 | 170 | 2026-12-09 | 识谱陪练 | 是 | AGPL-3.0 | 开源光学识谱与引导式练琴：把纸质谱的 PDF / 图片转成 MusicXML / MIDI ✔ |
| 5 | [kmille/freetar](https://github.com/kmille/freetar) | 800 | 60 | 2026-12-14 | 和弦谱浏览 | 否 | GPL-3.0 | ultimate-guitar.com 的替代前端 ✔ |
| 6 | [brummer10/guitarix](https://github.com/brummer10/guitarix) | 692 | 81 | 2026-12-04 | 吉他放大器与效果器 | 否 | 无 | Jack / Linux 下的虚拟吉他放大器 ✔ |
| 7 | [youngdro/guitarChord](https://github.com/youngdro/guitarChord) | 572 | 54 | 2018-07-07 | 吉他和弦推导 | 否 | 无 | 吉他和弦推导算法 ✔ |
| 8 | [ChordPro/chordpro](https://github.com/ChordPro/chordpro) | 556 | 83 | 2026-12-16 | 和弦谱排版 | 否 | 未声明标准许可证 | ChordPro 标准的参考实现，用于歌词加和弦的歌谱 ✔ |
| 9 | [leafo/sightreading.training](https://github.com/leafo/sightreading.training) | 546 | 104 | 2026-07-25 | 视奏训练 | 否 | 无 | 浏览器视奏训练工具 ✔ |
| 10 | [orhun/tuitar](https://github.com/orhun/tuitar) | 540 | 20 | 2026-12-05 | 吉他训练硬件 | 否 | Apache-2.0 | 便携吉他训练工具与 DIY 套件 ✔ |

**AI 辅助练习 Top 8**

| # | 仓库 | Stars | forks | 最后推送 | 帮练琴的人做什么 |
|---|---|---|---|---|---|
| 1 | [deezer/spleeter](https://github.com/deezer/spleeter) | 28,576 | 3,045 | 2026-10-28 | Deezer 的音源分离库，把歌拆成人声、伴奏、鼓、贝斯 ✔ |
| 2 | [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui) | 28,086 | 2,169 | 2026-12-16 | 本地运行的人声分离图形界面 ✔ |
| 3 | [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | 10,454 | 1,720 | 2024-04-24 | Meta 的音源分离代码；**已归档** ✔ |
| 4 | [spotify/basic-pitch](https://github.com/spotify/basic-pitch) | 6,250 | 591 | 2025-11-13 | Spotify 的轻量音频转 MIDI 工具 ✔ |
| 5 | [DamRsn/NeuralNote](https://github.com/DamRsn/NeuralNote) | 3,727 | 276 | 2026-11-29 | 音频转 MIDI 的音频插件 ✔ |
| 6 | [tsurumeso/vocal-remover](https://github.com/tsurumeso/vocal-remover) | 1,762 | 256 | 2026-09-10 | 用深度神经网络去除人声 ✔ |
| 7 | [ZFTurbo/Music-Source-Separation-Training](https://github.com/ZFTurbo/Music-Source-Separation-Training) | 1,698 | 241 | 2026-12-15 | 音源分离模型的训练代码 ✔ |
| 8 | [mir-aidj/all-in-one](https://github.com/mir-aidj/all-in-one) | 903 | 142 | 2024-05-09 | 音乐结构分析工具 ✔ |

**落榜但值得知道 / 另列**

| 仓库 | Stars | 另列原因 |
|---|---|---|
| [musescore/MuseScore](https://github.com/musescore/MuseScore) | 15,618 | 免费开源制谱软件 ✔；服务"写谱"，不是跟练 |
| [helge17/tuxguitar](https://github.com/helge17/tuxguitar) | 1,696 | 开源六线谱编辑器 ✔；按口径属编辑器 |
| [vpavlenko/study-music](https://github.com/vpavlenko/study-music) | 2,383 | 乐理书籍、资源、课程的资料合集，不是软件 ✔ |
| [opensheetmusicdisplay/opensheetmusicdisplay](https://github.com/opensheetmusicdisplay/opensheetmusicdisplay) | 2,054 | 浏览器里渲染五线谱的开发者库 ✔ |
| [CoderLine/alphaTab](https://github.com/CoderLine/alphaTab) | 1,987 | 渲染乐谱与吉他六线谱的开发者库 ✔ |
| [patzly/tack-android](https://github.com/patzly/tack-android) | 508 | Android 节拍器；补入 NeuralPi、guitarix 后顺延出榜 ✔ |
| [mikehadlow/gtr-cof](https://github.com/mikehadlow/gtr-cof) | 392 | 给吉他手的交互式乐理仪表盘 ✔ |
| [CPJKU/beat_this](https://github.com/CPJKU/beat_this) | 527 | 节拍跟踪器；差一位没进子榜 ✔ |
| [ptnghia-j/ChordMiniApp](https://github.com/ptnghia-j/ChordMiniApp) | 453 | 和弦识别、节拍跟踪、吉他指法图、歌词同步；子榜第 9，最贴近弹唱跟练 ✔ |

观察：
- 主榜前 6 名里 4 个是吉他音色工具（音箱建模、效果器），真正"陪你练"的只有 NoteLite（识谱陪练）和 sightreading.training（视奏）。
- 吉他弹唱最核心的两件事——找谱、跟练——开源侧只有 freetar（800 星）和 ChordPro（556 星），热度远不如分轨工具。

## 4. "用 AI 创作音乐"开源仓库 Top 10

| # | 仓库 | Stars | forks | 最后推送 | 类别 | 许可证 | 一句话功能 |
|---|---|---|---|---|---|---|---|
| 1 | [RVC-Project/Retrieval-based-Voice-Conversion-WebUI](https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI) | 39,682 | 5,403 | 2026-08-04 | 翻唱 / 变声工具 | MIT | "10 分钟以内的语音数据就能训练出一个好的变声模型" ✔ |
| 2 | [suno-ai/bark](https://github.com/suno-ai/bark) | 39,412 | 4,657 | 2024-08-19 | 文本转音频模型 | MIT | Suno 开源的文本转语音+模型，README 写明能生成音乐；只能生成短片段，不是歌曲生成器，2024-08 后未更新 ✔ |
| 3 | [svc-develop-team/so-vits-svc](https://github.com/svc-develop-team/so-vits-svc) | 27,996 | 4,980 | 2023-11-11 | 歌声转换模型 | AGPL-3.0 | SoftVC VITS 歌声转换；**已归档** ✔ |
| 4 | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | 24,047 | 2,735 | 2026-03-03 | 音乐生成模型与库 | MIT | Meta 的音频生成库，含 MusicGen ✔ |
| 5 | [ACE-Music/ACE-Step-1.5](https://github.com/ACE-Music/ACE-Step-1.5) | 16,206 | 2,165 | 2026-12-14 | 歌曲生成模型 | MIT | 本地音乐生成模型；仓库自述"超过几乎所有商业替代品" ✔（仓库自述，未见独立评测） |
| 6 | [multimodal-art-projection/YuE](https://github.com/multimodal-art-projection/YuE) | 14,070 | 1,638 | 2026-11-01 | 歌曲生成模型 | Apache-2.0 | YuE2：带符号规划的音乐生成、零样本翻唱、agent 式音乐编辑 ✔ |
| 7 | [open-mmlab/Amphion](https://github.com/open-mmlab/Amphion) | 10,365 | 858 | 2026-03-25 | 生成工具箱 | MIT | 音频、音乐、语音生成工具箱 ✔ |
| 8 | [openai/jukebox](https://github.com/openai/jukebox) | 8,023 | 1,438 | 2024-06-19 | 音乐生成模型 | 自定义 | 论文 "Jukebox: A Generative Model for Music" 的代码；**已归档** ✔ |
| 9 | [fspecii/ace-step-ui](https://github.com/fspecii/ace-step-ui) | 5,359 | 825 | 2026-06-27 | 本地创作界面 | 无 LICENSE 文件 | 自称"开源 Suno 替代"的 ACE-Step 1.5 专业界面 ✔ |
| 10 | [ACE-Music/ACE-Step](https://github.com/ACE-Music/ACE-Step) | 5,251 | 691 | 2026-12-14 | 歌曲生成模型 | Apache-2.0 | "A Step Towards Music Generation Foundation Model"，上一行的 v1 仓库 ✔ |

**落榜但值得知道 / 另列**

| 仓库 | Stars | 另列原因 |
|---|---|---|
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | 46,343 | 通用文本转语音工具包 ✔；未核实歌唱能力，按口径不入 |
| [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | 34,216 | 开源 TTS ✔；同上 |
| [QwenAudio/CosyVoice](https://github.com/QwenAudio/CosyVoice) | 24,787 | 多语言语音生成模型 ✔；同上 |
| [magenta/magenta](https://github.com/magenta/magenta) | 19,773 | Google 的音乐与艺术生成研究库；**已归档** ✔ |
| [MoonInTheRiver/DiffSinger](https://github.com/MoonInTheRiver/DiffSinger) | 4,929 | 歌声合成研究代码（AAAI 2022）✔；补入 Bark 后顺延出榜 |
| [microsoft/muzic](https://github.com/microsoft/muzic) | 4,964 | 音乐理解与生成的论文合集；**已归档** ✔ |
| [openutau/OpenUtau](https://github.com/openutau/OpenUtau) | 4,760 | 开源歌声合成编辑器 ✔；靠声库驱动，不是生成式 AI |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 4,449 | 同家族的本地整曲生成模型 ✔ |
| [IAHispano/Applio](https://github.com/IAHispano/Applio) | 4,191 | 基于 RVC 的变声工具 ✔ |
| [Stability-AI/stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | 3,937 | 条件音频生成模型 ✔ |
| [riffusion/riffusion-hobby](https://github.com/riffusion/riffusion-hobby) | 3,909 | 用扩散模型实时生成音乐 ✔ |
| [gcui-art/suno-api](https://github.com/gcui-art/suno-api) | 3,334 | 非官方 Suno API，生成在云端，属封装 ✔ |
| [AhmadHassan-BTed/NaSuno-SongHumanizer](https://github.com/AhmadHassan-BTed/NaSuno-SongHumanizer) | 5,926 | 去除 AI 音频水印的工具，不是创作 ✔；5,926 星对 8 个 fork，比例约 740 ✔ |

观察：
- Top 10 的星 / fork 比都在 5–12 之间，没有比例异常 ✔。
- 歌词、伴奏、beat 这一类没有仓库进前十；子代理报告最高约 2,000 星 ○。
- 人声分离工具 Ultimate Vocal Remover（28,086 星）属于"辅助"而不是"创作"，列在 §3 的子榜。

## 5. 网站 Top 10

| # | 网站 | 类别 | 做什么 | 国内可达性 | 标注 |
|---|---|---|---|---|---|
| 1 | [Ultimate Guitar](https://www.ultimate-guitar.com/) | 吉他弹唱 | "1M+ songs catalog"：和弦谱、吉他谱、贝斯谱、尤克里里谱、Guitar Pro 谱；曲谱免费，另有 Pro 入口 ○ | 可达 ✔ | ✔ 标题与描述 |
| 2 | [Songsterr](https://www.songsterr.com/) | 吉他弹唱 | "Guitar Tabs with Rhythm"，带节奏的六线谱在线播放 | 子代理可达 ○；主笔请求被拦截（429）✔ | ○ 子代理读到标题 |
| 3 | [JustinGuitar](https://www.justinguitar.com/) | 吉他弹唱 | "Learn how to play guitar"，吉他教学 | 主笔请求被拦截（403）✔ | ○ 仅标题 |
| 4 | [Moises](https://moises.ai/) | 吉他弹唱 / 练习 | "最好的音乐练习应用。利用人工智能，去除人声、分离乐器、打磨您自己的音轨以及重新混音。" ✔ | 可达 ✔ | ✔ 标题与描述；免费额度与订阅 ○ |
| 5 | [Suno](https://suno.com/) | AI 音乐创作 | 文本提示生成含人声的完整歌曲 ○ | 本机超时 ✔ | ○ 仅检索摘要 |
| 6 | [海绵音乐](https://www.haimian.com/) | AI 音乐创作 | "抖音旗下的免费 AI 写歌平台"：对话写歌、AI 翻唱、歌曲改编、换音色、音色克隆 ✔ | 可达 ✔ | ✔ 标题与描述 |
| 7 | [Mureka](https://www.mureka.ai/) | AI 音乐创作 | "使用文本提示词在 Mureka 创作完整歌曲、人声、歌词和器乐作品" ✔ | 可达（本机自动转向国内域名）✔ | ✔ 标题与描述 |
| 8 | [musictheory.net](https://www.musictheory.net/) | 练习音乐 | "Introductory and intermediate music theory lessons, exercises, ear trainers, and calculators." ✔ | 可达 ✔ | ✔ 标题与描述 |
| 9 | [ToneGym](https://tonegym.co/) | 练习音乐 | "Train your ears with 400,000+ musicians. Daily ear training games, weekly contests…" ✔ | 可达 ✔ | ✔ 标题与描述 |
| 10 | [弹琴吧](https://www.tan8.com/) | 练习音乐 / 曲谱 | "钢琴谱大全，吉他谱大全，学钢琴，学吉他"；在线音乐兴趣教育社区 ✔ | 可达 ✔ | ✔ 标题与描述 |

**落榜但值得知道**

| 网站 | 类别 | 做什么 | 标注 |
|---|---|---|---|
| [网易天音](https://tianyin.163.com/) | AI 音乐创作 | "网易天音AI创作平台，词曲编唱样样精通，海量风格全部免费使用" | ✔ 可达，页面描述 |
| [Udio](https://www.udio.com/) | AI 音乐创作 | "Udio：AI Music Generator" | ✔ 可达，仅标题与描述 |
| [Google Flow Music](https://www.flowmusic.app/)（[riffusion.com](https://riffusion.com/) 落到这里） | AI 音乐创作 | "Create and edit full AI songs by chatting with a built-in producer"；每日免费额度 | ✔ 两个域名标题相同 |
| [AIVA](https://www.aiva.ai/) | AI 音乐创作 | "the AI Music Generation Assistant" | ✔ 可达 |
| [SOUNDRAW](https://soundraw.io/) | AI 音乐创作 | 生成免版税节拍，可逐乐器调整 | ✔ 可达 |
| [Mubert](https://mubert.com/) | AI 音乐创作 | 从文本提示生成免版税音乐 | ✔ 可达 |
| [teoria](https://www.teoria.com/) | 练习音乐 | 乐理文章、参考资料与互动练习 | ✔ 可达 |
| [虫虫钢琴](https://www.gangqinpu.com/) | 练习音乐 / 曲谱 | 免费钢琴谱、钢琴简谱与试听 | ✔ 可达 |
| [吉他社](https://www.jitashe.org/) | 吉他弹唱 | 吉他谱分享下载、教学视频 | ✔ 可达 |
| [VIP陪练](https://vippeilian.com/) | 练习音乐 | 声乐、长笛、吉他等真人老师一对一在线指导 | ✔ 可达 |

排序依据：没有流量数据，按"大众日常使用频次 × 细分类目代表性"判断，每个细分类目取 1 个（谱库、六线谱播放、吉他教学、分轨跟练、AI 写歌全球、AI 写歌国内、AI 生成国内版、乐理、练耳、国内综合曲谱）。

## 6. 对子代理报告的更正

| 子代理说法 | 主笔复核结果 |
|---|---|
| AI 音乐榜没有 Bark | suno-ai/bark 有 39,412 星，README 写明能生成音乐，按口径入榜第 2；并注明它只能生成短片段、2024-08 后未更新 ✔ |
| "歌词 / 伴奏 / beat 类无千星级仓库"，同段又写 musegan 2,048 星 | 以后者为准：这一类最高约 2,000 星 ○，没有进前十 |
| 练习 / 吉他榜未列 NeuralPi | GuitarML/NeuralPi 1,235 星，吉他效果器，在口径内，入榜第 3 ✔ |
| 练习 / 吉他榜未列 guitarix | brummer10/guitarix 692 星，在口径内，入榜第 6 ✔ |
| 海绵音乐"页面未标注运营方" | 页面描述写明"抖音旗下" ✔ |
| Riffusion 单列为独立站 | riffusion.com 现在落到 Google Flow Music，两个域名标题相同 ✔ |

## 7. 难点与现实差异

| 现实差异 | 说明 |
|---|---|
| 开源供给与需求错位 | 练琴、弹唱是大众需求，开源主榜最高只有 3,210 星；热度在"分轨"和"AI 写歌"两头 ✔ |
| 迭代快、归档多 | so-vits-svc（2023-11 后无推送）、jukebox、Demucs、magenta、muzic 都已归档 ✔ |
| 仓库自述不等于效果 | ACE-Step 1.5 自称超过几乎所有商业替代品，这是仓库自述，没有独立评测 ○ |
| 翻唱涉及权益 | so-vits-svc 的 README 声明仅限学术和虚构角色使用 ○；用真人音色翻唱涉及声音权益和著作权，各平台规则不一，本次未核对法规 `?` |
| 商业产品主导日常使用 | 找谱、跟练、AI 写歌，普通用户用的都是商业站和应用；开源集中在引擎和模型层 ✔ |
| 网站验证受网络限制 | Suno、musicca、chordify 本机超时；Songsterr、JustinGuitar、Yousician 对脚本请求有拦截 ✔ |

## 8. 中国特殊情况

| 事项 | 说明 |
|---|---|
| 国内可直连的 AI 音乐创作站 | 海绵音乐（页面标免费）、Mureka、网易天音、Flow Music、Udio、AIVA、SOUNDRAW、Mubert 本机都能打开 ✔；Suno 本机超时 ✔ |
| 国内曲谱与练习站 | 弹琴吧、虫虫钢琴、吉他社、VIP陪练（真人一对一）✔ |
| 国外 AI 音乐站自动转向国内域名 | mureka.ai 本机访问时转到国内版本 ✔ |
| AI 生成音乐的发布要求 | 标识、备案、版权归属等要求本次未核实 `?` |
| 对教育产品的含义（判断） | "AI 分轨跟练"和"AI 写歌"门槛低、成品听得见，适合亲子共学。08 文档列举的非学科方向是 3D 打印、编程、机器人，没提音乐；音乐属艺术类非学科，这一点是我的判断。真人音色翻唱不宜作为未成年人课程内容 |

## 9. 未能核实的部分

- 没有安装运行任何仓库，也没有注册任何网站账号；功能描述来自仓库描述、README 开头和页面标题、描述。
- 子代理读 README 得到的细节（能否本地运行、显存要求、安装包形式）没有逐条复核。
- coqui-ai/TTS、fish-speech、CosyVoice 是否支持唱歌没有核实，按"通用 TTS"处理。
- 歌词、伴奏、beat 类的最高星数（约 2,000）来自子代理报告 ○。
- Suno、musicca、chordify 本机超时；Songsterr、JustinGuitar、Yousician 的完整页面内容没有读到。
- 天工 SkyMusic、X Studio 没有找到可验证的官网首页，未列入 ○。
- SmartGuitarAmp（22）、tuitar（27）的星 / fork 比偏高，fork 量级正常，没有进一步核查。
- 网站排序是判断，没有流量数据支撑。
