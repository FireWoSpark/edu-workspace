# 21 · OpenMAIC 搭配 OpenBMB 做私有模型：配置与可行性

> 调研日：2026-12-19。OpenMAIC 以 `main` 分支当日状态为准（v1.7.0，2026-12-18 发布）。主笔读了 OpenMAIC 的 README（1,089 行）、配置文档、配置示例、`.env.example`、`docker-compose.yml` 和 7 个源码文件；读了 OpenBMB 四个仓库的 README 和 3 份部署指南；用 ModelScope 接口取了模型文件的实际大小；读了 OpenMAIC 的 7 条 issue。没有部署任何东西，没有运行任何模型。
> 证据标注：`✔` 主笔亲自读到（GitHub API、README、文档、源码、issue 正文、ModelScope 接口）；`○` 转述别人（厂商自述、issue 里用户的自述、本工作区早期文档）；`?` 未核实或没找到。标"判断"的段落是主笔的意见。
> 相关：[01 · GitHub Top 10](./01-github-top-repos.md)（OpenMAIC 是 A 榜第 2 名）· [02 · 技术选型](./02-tech-stack.md)（已提到 OpenMAIC 的语音可以换成本地模型）· [05 · 探索式学习](./05-agents-exploratory-learning.md) · [08 · 中国情况](./08-china-context.md) · [09 · 政策分析](./09-policy-latest-analysis.md)

## 1. 结论先行

1. **这个方案在配置层面已经成立，不用改代码。** OpenMAIC 1.7.0 把每一处用到模型的地方做成"槽位"，任何 OpenAI 兼容的服务填一个地址就能接（`preset: openai-compatible`）。配置文档的完整示例里，官方自己就把课堂对话槽位指给了本地模型（Ollama 上的 `qwen3:8b`），大纲和内容仍然用云端大模型 ✔。
2. **实时环节不只是对话。** 对话类槽位一共 12 个，只有 `classroom` 一个是课堂实时用的，其余 11 个都是课前生成用的 ✔。但实时环节还有三样：学员说话要语音识别，老师的即时回答要配音，课堂上还可能联网搜索，各占一个槽位，也得本地化才算数据不出校 ✔。其中语音合成只有一个槽位，不分课前和课堂，定了本地就只能整体本地 ✔。
3. **课堂对话是整个方案里最难的一块。** 课堂有一个"导演"，每一轮靠工具调用把发言权交给老师或同学，还要读白板、读场景、搜网页。接口的报错文案原文是 "Pi classroom chat requires a model that supports tool calling" ✔。MiniCPM5-15B-A2.5B 自称支持工具调用和长程多轮，但要配上专门的解析器才行 ✔。
4. **两家现在没有看得见的正式合作。** OpenMAIC 里已经有 OpenBMB 的两个组件：VoxCPM2（语音合成，2026-04 接入）和 MiniCPM-OCR（文档解析，2026-11 接入），都是社区贡献者提交的；OpenBMB 的仓库里没有一处提到 OpenMAIC；MiniCPM5 也不在 OpenMAIC 的内置模型清单里，要走"任意 OpenAI 兼容服务"这条通用通道 ✔。
5. **最省的一档配置**（判断）：课前用云端大模型生成；课堂实时用一台带 16–24 GB 显存显卡的机器，跑 MiniCPM5-15B-A2.5B（4 位量化文件 8.49 GiB，厂商说 16 GB 的机器可用）加 VoxCPM2 语音合成（显存约 8 GB）；语音识别用 FunASR，纯 CPU 能跑。纯 CPU 做语音合成有真实的失败记录：有人在两核服务器上让一行旁白重试了 60 多次 ✔。
6. **许可没有障碍。** OpenMAIC 是 MIT；MiniCPM5、VoxCPM、MiniCPM-OCR 都是 Apache-2.0，VoxCPM 明确写了可商用 ✔。两家同出清华：OpenMAIC 属于清华 THU-MAIC，MiniCPM 的开发方是面壁智能、清华 THUNLP 和人大高瓴 ✔。
7. **最大的不确定性不是配置，是质量。** 一个激活 2.5B 的模型能不能当好课堂导演，没有任何数据；社区在今年 3 月就对"云端大模型驱动的课堂讨论"有强烈抱怨，说助教抢话、内容不深（issue #152，18 条评论）✔。好消息是 OpenMAIC 仓库里自带课堂导演的评测脚本，换模型之前可以先量 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| "私有模型"指什么 | 把 OpenMAIC 调用的云端模型换成 OpenBMB 的开源模型，部署在自己的机器或学校内网里，数据不出校 |
| OpenMAIC 的版本 | 1.7.0。它和今年 3 月的 0.1 版差别很大，本篇以现在的代码和文档为准（见 §3） |
| 配置情况包括 | 两部分：OpenMAIC 自己怎么配模型（§4）；换成本地模型后机器要多大（§7、§8） |
| 数字从哪来 | 星数、许可证、推送日期来自 GitHub 仓库 API；文件大小来自 ModelScope 接口；速度、显存、评测分数都是厂商在 README 里的自述，主笔没有复测 |
| 没做的 | 没有部署，没有跑模型，没有验证厂商的评测分数。§8 的配置档位是主笔根据文件大小和厂商数字做的估算 |

## 3. OpenMAIC 现在的样子（和年初的印象不一样）

| 项 | 现状 |
|---|---|
| 仓库 | 47,958 星、7,362 个 fork，MIT，2026-03-11 建仓，最后推送 2026-12-19 ✔。01 号文档在 12-14 记的是 47,183 星 ○ |
| 形态 | 一个 Next.js 网页应用，主力语言 TypeScript ✔。要 Node.js 22.19 以上、pnpm 10、PostgreSQL 16 ✔ |
| 跑法 | Docker 两个容器（应用和数据库）✔。从 1.2.0 起课程生成在服务端进行，关掉浏览器也继续，因此不再支持 Vercel 这类无服务器部署 ✔ |
| 存储 | 课程、对话历史、学习进度、生成的媒体都存在 PostgreSQL，可选放进 S3 ✔ |
| 身份 | 四种模式：单用户、团队共用一个课程库、每个浏览器一个匿名库、接自己的账号体系 ✔ |
| 导出 | PPTX、资源包、离线 HTML、课堂 ZIP ✔。离线 HTML 是一个文件，断网也能播放旁白、字幕、测验和互动场景 ✔ |
| 版本线 | 0.1.0（2026-03-26）→ 1.0.0（08-27，智能体工作台）→ 1.2.0（10-16，服务端生成，模型配置进 `openmaic.yml`）→ 1.3.0（10-29，知识库）→ 1.5.0（11-24，新首页）→ 1.7.0（12-18，四阶段的项目式学习课堂）✔ |

和早期文档的一处出入：05 号文档写 OpenMAIC 是"LangGraph 编排"。现在的代码里，课堂编排是 TypeScript 写的"导演循环"（`lib/chat/pi/`）✔。应该是早期 Python 版的做法，主笔没有回溯旧版本确认。

OpenMAIC 的主页和 README 里没有硬件下限。唯一写了内存要求的是导出 MP4 用的渲染服务：标准档 8 GiB，低内存档 4 GiB ✔。

## 4. OpenMAIC 怎么配模型：槽位

模型配置写在一个叫 `openmaic.yml` 的文件里，服务启动时读一次。两段：`providers` 是"服务端能调哪些账号"，`slots` 是"每一处用到模型的地方用哪个" ✔。另外有三个开关：`lock` 把某些槽位对所有人固定；`allowUserKeys: false` 禁止用户自己添加云端账号；给某个槽位写 `null` 就把这项能力关掉 ✔。

**槽位清单**（来自源码 `lib/config/model-slots.ts` 和配置文档 ✔）

| 槽位 | 作用 | 什么时候用到 |
|---|---|---|
| `llm` | 默认对话模型，下面没单独分配的都跟着它 | — |
| `course.research` | 课程调研时改写联网搜索的词 | 课前 |
| `course.outline` | 场景大纲 | 课前 |
| `course.agents` | 老师和同学智能体的人设 | 课前 |
| `course.content` 及其下四个子槽位 | 场景内容：幻灯片、测验、互动、项目式学习 | 课前 |
| `course.actions` | 每个场景里智能体说什么、做什么 | 课前 |
| `material.chapters` | 长资料解析后的章节识别 | 课前 |
| `agent`、`agent.title` | 工作台智能体（帮老师建课），**要求支持工具调用** | 课前 |
| `classroom` | 课堂对话、测验评分、项目式学习运行时 | **课堂实时** |
| `tts` | 语音合成 | 课前（旁白）和课堂实时（即时回答） |
| `asr` | 语音识别 | 课堂实时（学员说话），课前（音视频资料转写） |
| `webSearch`、`webFetch` | 课堂中联网搜索、读网页 | 课堂实时 |
| `image`、`video`、`document` | 出图、出视频、文档解析 | 课前 |

**能接本地模型的三条通道** ✔：

- `preset: openai-compatible`：任何 OpenAI 兼容的对话服务，必填 `baseUrl`。配置示例里写的例子就是本地服务（`http://host.docker.internal:11434/v1`，模型 `qwen3:8b`）。
- `preset: ollama` 和 `preset: lemonade`：两个内置的本地服务商，不需要 API key。Lemonade 同时覆盖对话、出图、语音合成和语音识别。
- `preset: funasr-asr`（本地语音识别）、`preset: voxcpm-tts`（本地语音合成）、`preset: minicpm-ocr`（文档解析，可指向自托管）。

OpenMAIC 的对话服务商预设有 19 个，其中来自中国大陆的有 DeepSeek、Qwen、Kimi、豆包、腾讯混元、小米 MiMo、智谱 GLM、硅基流动 ✔。

**一个会影响方案的限制**：语音合成和语音识别各只有一个槽位，没有"课前"和"课堂"的子槽位之分 ✔。所以"课前旁白用云端、课堂回答用本地"在语音上做不到，只能整体用本地，或整体用云端。对话模型则可以拆，因为 `classroom` 是独立的槽位。

## 5. 哪些能预先生成，哪些必须实时

| 环节 | 槽位 | 能不能课前做好 | 依据 |
|---|---|---|---|
| 大纲、人设、各场景内容、每页讲什么 | `course.*` | 能。这些就是建课时一次性生成的 | 生成流程是"大纲 → 场景内容 → 动作"，存在服务器上 ✔ |
| 讲解旁白的配音 | `tts` | 能。旁白是跟着场景一起生成的 | `.env.example` 写明"动作和语音合成保持串行" ✔ |
| 插图、视频片段 | `image`、`video` | 能 | 同上 ✔ |
| 资料解析 | `document` | 能 | 上传资料时解析 ✔ |
| 老师讲课、测验评分、项目式学习 | `classroom` | **不能** | 源码里这三个场景都归到 `classroom` ✔ |
| 学员说话 | `asr` | **不能** | 功能清单里写"对着麦克风和 AI 老师说话" ✔ |
| 老师的即时回答配音 | `tts` | **不能** | 编排说明：老师说的可见文字都会念给学员听 ✔ |
| 课堂中查资料 | `webSearch`、`webFetch` | **不能**，可以关掉 | 关掉槽位后工具随之移除 ✔ |

两个细节说明"讲课部分本来就是预生成的"：一是 `course.actions` 槽位管的就是"智能体在每个场景里说什么、做什么"；二是导出的离线 HTML 不联网也能播放 ✔。

实时对话每一轮的量不大：编排说明里规定老师每轮说 1–2 句短句，目标是约 8 秒语音；助教上限 60 个汉字，同学上限 40 个 ✔。

## 6. 课堂对话的真实要求（读源码得到的）

- **是一个带工具的循环。** 导演可用的工具有：点名某个智能体（`call_agent`）、结束会话、提示用户发言、读白板、读场景、读课堂技能、联网搜索、读网页 ✔。
- **必须会工具调用。** `app/api/chat/pi/route.ts` 里的报错文案是 "Pi classroom chat requires a model that supports tool calling. Select one for the classroom slot…" ✔。
- **这个检查是软的。** `lib/server/model-config/llm.ts` 的注释写明：只有内置模型目录明确说"不支持"才会拒绝，目录里没有的模型直接放行 ✔。本地部署的 MiniCPM 就属于"目录里没有"，所以能不能行要靠模型自己。
- **有思考模式的模型要关掉思考。** MiniCPM5 默认开着思考，厂商 README 写明"要降低延迟就显式传 `enable_thinking: false`" ✔。OpenMAIC 的槽位支持 `thinking` 参数，但它能不能把"关思考"透传给 OpenAI 兼容的本地服务，主笔没有核实。
- **上下文窗口有隐患**（判断）。导演会按"模型的上下文窗口"来压缩历史；MiniCPM 不在目录里，窗口大小未知；本地服务通常只开 8192。两边对不上的话，长对话可能被悄悄截断。源码里有给目录外模型补元数据的机制，具体怎么配要再查。
- **可以白板传图。** 模型支持视觉时，导演能收到一张白板截图；不支持就只用文字 ✔。MiniCPM5 是纯文本模型，走文字这条路。
- **有现成的评测。** `eval/orchestration/` 下有两个脚本：一个测"学生问了问题，导演会不会派给老师"，一个测"子智能体出错后导演怎么办"。用法是 `EVAL_DIRECTOR_MODEL=服务商:模型` 后运行脚本，报告按模型写到结果目录 ✔。

## 7. OpenBMB 能提供什么

OpenBMB 是 2021-09 建的 GitHub 组织（94 个公开仓库，主页 openbmb.cn），做基础模型和系统 ✔。和这个方案有关的组件：

| 组件 | 仓库 | Stars | 规格（厂商自述） | 部署方式 | 许可证 | 对应槽位 |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | [OpenBMB/MiniCPM](https://github.com/OpenBMB/MiniCPM) | 12,174 | 混合专家，总参数 15B、激活 2.5B；上下文 524,288；2026-12-03 发布；支持并行多工具调用和长程多轮 | vLLM、SGLang、llama.cpp、Ollama、LM Studio、MLX、昇腾 | Apache-2.0 | `classroom`、`agent` |
| MiniCPM5-2B | 同上 | 同上 | 稠密 2B；上下文 131,072；2026-09-07 发布；工具调用推荐用 SGLang | 同上 | Apache-2.0 | `classroom`（低配） |
| MiniCPM5-1B | 同上 | 同上 | 稠密 1B；2026-05-19 发布 | 同上 | Apache-2.0 | 轻量任务 |
| VoxCPM2 | [OpenBMB/VoxCPM](https://github.com/OpenBMB/VoxCPM) | 44,305 | 2B 主干；显存约 8 GB；RTX 4090 上实时率约 0.30，用 Nano-vLLM 约 0.13 | Python 接口（CPU、Mac、显卡）、Nano-vLLM、vLLM-Omni、llama.cpp-omni | Apache-2.0，明确可商用 | `tts`（已接入） |
| VoxCPM1.5 | 同上 | 同上 | 0.6B 主干；显存约 6 GB；实时率约 0.15 | 同上 | 同上 | `tts` |
| MiniCPM-OCR 1.0 | [OpenBMB/MiniCPM-OCR](https://github.com/OpenBMB/MiniCPM-OCR) | 1,192 | 1.3B；每秒约 1.2 页 | Docker 镜像（要 NVIDIA 显卡、CUDA 12.9 驱动）、vLLM、SGLang、llama.cpp、Ollama | Apache-2.0 | `document`（已接入） |
| MiniCPM-o 4.5 | [OpenBMB/MiniCPM-V](https://github.com/OpenBMB/MiniCPM-V) | 27,275 | 9B 全模态：能看、能听、能实时说中文和英文 | 未细读 | Apache-2.0 | 没有对应槽位 |

MiniCPM5 的几个自述数字（都没有复测）：iPhone 18 Pro Max 上解码速度每秒 52 个 token；自称整体能力超过 Qwen3.6-35B-A3B，在 36 个基准里 22 个排第一；参加 2026 年中国数学奥林匹克拿到 123/126 的金牌成绩 ○。2B 版自称"2B 级开源最强"，平均分 53.9 ○。

**模型文件的实际大小**（ModelScope 接口 ✔）

| 模型 | 全精度 | 8 位量化 | 4 位量化 | 厂商给的机器建议 |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 30.03 GB | 15.97 GB | 9.12 GB | 32 GB 以上、24 GB 以上、16 GB ○ |
| MiniCPM5-2B | 5.04 GB | 2.68 GB | 1.56 GB | 未写 |
| MiniCPM5-1B | 2.17 GB | 1.15 GB | 0.69 GB | 未写 |

厂商提醒：文件大小之外还要给缓存和计算留内存；用投机解码的话，草稿模型也要放得下 ○。

**部署上的三个坑**（都来自 OpenBMB 自己的部署指南 ✔）：

- **现成的 Ollama 装不了 15B-A2.5B。** 指南原话是 "too new for every current Ollama release"，要自己编译 llama.cpp 的引擎再替换进去。
- **工具调用要专门的解析器。** SGLang 要加 `--tool-call-parser minicpm5 --reasoning-parser qwen3`，而且要用带某个补丁的主分支；llama.cpp 要用一个专门的分支。vLLM 的指南主笔没有读，工具调用怎么配不清楚。
- **默认参数是为思考模式调的。** 关掉思考后建议换一组采样参数 ○。

另外，面壁智能有托管接口（`https://api.modelbest.cn/v1`），OpenMAIC 里 MiniCPM-OCR 的默认地址就在这个域名下 ✔。这是一个中间选项：先接托管接口试效果，再考虑本地部署（判断）。

## 8. 配置档位（判断）

依据是 §7 的文件大小和厂商数字。每一档都没有实测。

| 档位 | 适合什么 | 机器 | 课堂对话 | 语音 | 课前生成 |
|---|---|---|---|---|---|
| 0 纯离线课件 | 只想省流量、不想维护模型 | 任何能跑 Docker 的机器 | 没有 | 旁白已配好 | 云端，导出离线 HTML |
| 1 混合、单机（建议起步） | 一个班或一台机器，数据不出校 | 一张 16–24 GB 显存的显卡，内存 32 GB | MiniCPM5-15B-A2.5B，4 位量化 | VoxCPM1.5 或 VoxCPM2；FunASR 语音识别 | 云端大模型 |
| 2 全内网、单机 | 完全不联网 | 一张 48 GB 显存的显卡 | 同上 | 同上 | 再加本地出图（Lemonade 或 ComfyUI）和 MiniCPM-OCR |
| 3 学校服务器 | 多个班共用 | 一张 48 GB 显存的显卡跑模型，用 SGLang 或 vLLM；另一台 4–8 核、16 GB 内存的机器跑 OpenMAIC 和数据库 | MiniCPM5-15B-A2.5B，用 4 位量化的 GPTQ 版 | VoxCPM2 用 vLLM-Omni；FunASR；MiniCPM-OCR | 云端或本地 |

几点说明：

- **为什么建议从"混合"起步。** 课前生成的 11 个槽位要写整份课件的 JSON，对模型要求高，云端大模型现成可用；课堂对话每轮只有一两句话，是小模型最可能胜任的部分。这正是你提的思路。
- **"混合"混得了对话，混不了语音。** 语音合成只有一个槽位，定了本地就课前旁白也用本地。好处是旁白是课前批量生成的，慢一点可以等；前提是机器带显卡（见下一条）。
- **为什么显卡是必须的。** 语音合成在没有显卡的机器上慢到不可用：issue #2116 里有人在两核服务器上跑，每个汉字约 0.12 秒，一行旁白超过 30 秒默认超时，435 个字的一行重试了 60 多次 ○。Mac 上也不快：VoxCPM2 在 M4 Pro 上用 llama.cpp-omni，实时率约 1.76，也就是生成 1 秒语音要 1.76 秒 ○。
- **响应时间估算。** 老师一轮说 30–60 个 token，按每秒 50 个以上算是 1–2 秒；8 秒语音按实时率 0.13–0.30 算是 1–2.4 秒；加上识别和导演的一轮，每轮大约 4–6 秒。前提是关掉思考模式。这个数是算出来的，不是测出来的。
- **并发没有数据。** 一个班 40 个学生各自开一个课堂同时提问，服务器扛不扛得住，厂商和 OpenMAIC 都没有给数。如果一个班只用一块大屏播放，同时只有一路对话，压力小得多。
- **24 GB 显卡余量不大。** 4 位量化的对话模型（文件 9.12 GB）加 VoxCPM2（约 8 GB）再加缓存，占了大部分；换 VoxCPM1.5（约 6 GB）会宽松一些。

## 9. 落地要做的改动

下面是主笔按文档里的格式写的示意，没有实际运行过。

**第一，写 `openmaic.yml`**（混合档）：

```yaml
providers:
  deepseek:                      # 课前生成：继续用云端
    preset: deepseek
    apiKey: ${DEEPSEEK_API_KEY}
  minicpm:                       # 课堂对话：本地 MiniCPM5
    preset: openai-compatible
    baseUrl: http://host.docker.internal:8000/v1
    models: [MiniCPM5-15B-A2.5B]
  funasr:                        # 语音识别：本地
    preset: funasr-asr
    baseUrl: http://host.docker.internal:8001/v1
  voxcpm:                        # 语音合成：本地
    preset: voxcpm-tts
    baseUrl: http://host.docker.internal:8002/v1
    options:
      backend: vllm-omni

slots:
  llm: deepseek:deepseek-flash          # 课前各个槽位都跟着它
  classroom:                            # 只有课堂对话用本地模型
    model: minicpm:MiniCPM5-15B-A2.5B
    thinking: { enabled: false }
  tts: voxcpm
  asr: funasr
  webSearch: null                       # 课堂上不联网
  video: null

lock: [classroom, tts, asr, webSearch]  # 对所有人固定
allowUserKeys: false                    # 用户不能自己接云端账号
```

对照点：这段的结构和配置文档里的完整示例一致，只是把示例里的 Ollama 换成了 MiniCPM ✔。把 `classroom`、`tts`、`asr` 锁住并关掉自带账号，是为了保证课堂上的数据只流向本地服务（判断）。

**第二，起三个本地服务**（命令来自各家的文档 ✔）：

- 对话：用 SGLang 起 OpenAI 兼容服务，带上 MiniCPM 的工具解析器。
- 语音合成：`vllm serve openbmb/VoxCPM2 --omni --port 8000`（OpenMAIC 的 VoxCPM 文档给的示例）。
- 语音识别：`funasr-server --device cpu --model sensevoice`（纯 CPU）或 `--device cuda --model fun-asr-nano`（显卡）。

**第三，三处已知要调的地方** ✔：

- 语音合成超时。默认 30 秒，环境变量 `TTS_REQUEST_TIMEOUT_MS` 可以调大；issue #2116 的报告人发现生成流程里还有一处写死的 30 秒期限 ○。
- 关思考。见 §6，能否透传没有核实。
- 上下文窗口。见 §6。

**第四，先评测再上线。** 用 `eval/orchestration/` 的两个脚本，把 `EVAL_DIRECTOR_MODEL` 指向本地 MiniCPM，看导演派活的正确率，再和云端模型比一比 ✔。

## 10. "合作"具体可以指什么（判断）

现状是 OpenMAIC 单方面适配了 OpenBMB 的两个组件，没有看到任何一方的公开表态 ✔。如果要谈合作，主笔认为对方能帮上的是这五件事：

1. **进内置模型清单。** 让 MiniCPM5 出现在 OpenMAIC 的模型目录里，带上上下文窗口、工具调用这些元数据，§6 里"窗口对不上"的隐患就没有了。
2. **给一个开箱能用的部署包。** 现在的障碍是 Ollama 装不了、SGLang 要用带补丁的主分支。一个固定的 Docker 镜像加一段 compose 配置，比什么都能降低门槛。
3. **把工具解析器送进主流版本。** 课堂导演离不开工具调用，解析器不该长期待在分支上。
4. **针对课堂场景做微调。** OpenBMB 仓库里带着整套微调指南和 Agent Skills ✔；OpenMAIC 有真实课堂的编排脚本和评测。用后者做数据微调前者，是两家真正的交集。
5. **合并成一个"教育内网版"。** 对话、语音合成、文档解析都来自 OpenBMB，一个 compose 起全部。

联系入口：OpenMAIC 的 README 写合作请发邮件到 thu_maic@mail.tsinghua.edu.cn ✔；OpenBMB 在 MiniCPM 的 README 里留了飞书群和 Discord ✔。

## 11. 难点与现实差异

1. **"只要对话"不等于"最容易"。** 课前生成难在量，课堂对话难在方式：它是一个多智能体、多工具的循环，对模型的结构化输出和指令跟随要求高，这正是小模型最弱的地方。OpenMAIC 维护者在 #271 里就提醒过："有些较小的模型不擅长输出结构化 JSON" ✔。
2. **模型清单里没有 MiniCPM。** 接得进去，但走的是通用通道，目录给不了元数据；官方示例里接的本地模型是 `qwen3:8b` 和 Gemma ✔。
3. **本地部署的问题今年集中出过一批，多数已修。** 3 月的 #271（Ollama 返回空）已通过"内置 Ollama 服务商"和"允许访问内网地址"解决；5 月的 #596（内网部署）通过"离线导出"和"服务端存储"解决；6 月的 #761（内网语音只能每台客户端单独配）从 1.2.0 起可以在服务端统一配 ✔。
4. **语音合成是硬约束。** 它既在课前用，也在课堂实时用；没有显卡做不了实时，纯 CPU 连课前都吃力 ✔。
5. **Mac 不是好的首选。** 对话模型在 Mac 上没问题（厂商专门给了 MLX 版），但语音合成在 M4 Pro 上实时率 1.76，跟不上课堂 ○。
6. **课堂讨论的质量本来就有争议。** #152 里用户抱怨助教抢话、内容停留在概念、提问记录丢失；维护者回应说自动讨论是设计如此，并为"回顾提问记录"单开了 issue ✔。换成本地小模型后，这方面只会更需要打磨。
7. **OpenMAIC 没有向量检索。** 在主笔读过的文档和槽位定义里，没有向量库或 embedding；知识库是保存上传资料并做文本搜索 ✔。课堂回答靠的是模型自己的知识加上读到的资料，这对小模型的学科准确性是考验。
8. **OpenMAIC 自己迭代很快。** 3 月到 12 月发了二十多个版本，1.7.0 是四天前发的；配置方式在 1.2.0 换过一次。做集成要盯着它的更新。

## 12. 中国特殊情况

1. **模型权重国内能下。** 主笔从本机用 ModelScope 接口取文件大小成功 ✔；MiniCPM5 的各个版本都同时发在 Hugging Face 和 ModelScope ✔。
2. **OpenMAIC 自带国内加速办法。** Docker 构建支持清华的 Alpine 镜像和 npmmirror ✔。
3. **OpenMAIC 对国产模型的支持是现成的。** 对话服务商里有 DeepSeek、Qwen、Kimi、豆包、混元、小米 MiMo、智谱 GLM、硅基流动；语音有 FunASR 和 VoxCPM2 ✔。
4. **托管接口在国内。** 面壁智能的平台地址是 `api.modelbest.cn`，不想自己部署时可以先用它 ✔。
5. **合规这一块本轮没有查。** 01 号文档的结论是"直接用已备案的模型服务，满足登记要求" ○。换成自己部署开源模型之后，生成式人工智能服务的备案、登记义务怎么算，学校自用算不算"向公众提供服务"，面向未成年人的内容安全怎么做，都要对照 08、09 号文档另外核实。OpenMAIC 自己有没有内容过滤，主笔也没有查到。
6. **两家都在国内。** 同出清华，沟通和定制没有跨公司、跨地区的问题；OpenMAIC 的论文发表在 JCST 2026（02 号文档只读了摘要 ○）。

## 13. 未能核实的部分

1. **MiniCPM5 当课堂导演的表现没有数据。** 厂商的评测都是通用基准和数学竞赛，没有多智能体课堂、工具调用可靠性的数字；主笔也没有跑评测脚本。
2. **厂商的速度、显存、评测分数都没有复测。** 每秒 52 个 token 是手机上的数字，显卡上多少没有写。
3. **OpenMAIC 的 `thinking` 参数能不能透传到 OpenAI 兼容的本地服务**，没有读代码确认。
4. **目录外模型的上下文窗口怎么补**，只看到源码里有这个机制，没有读到具体写法。
5. **并发能力没有数据。**
6. **OpenMAIC 应用本身的 CPU 和内存下限**，官方没有写；§8 里的"4–8 核、16 GB"是估算。
7. **接入 VoxCPM2 和 MiniCPM-OCR 的贡献者和 OpenBMB 有没有关系**，只看了 GitHub 资料页，查不出任职；只能说"看不到 OpenBMB 官方参与的痕迹"。
8. **两家私下有没有接触**，公开渠道查不到。
9. **合规问题**（见 §12 第 5 条）。
10. **vLLM 部署 MiniCPM5-15B-A2.5B 时工具调用怎么配**，部署指南里主笔只读到了 SGLang 和 llama.cpp 的做法。
11. **MiniCPM-o 4.5 能不能在 OpenMAIC 里用上**，没有对应的槽位，也没有细读它的部署要求。

## 14. 附：读过的东西

- **OpenMAIC**：README（英文版）、`openmaic.example.yml`、`.env.example`、`docker-compose.yml`、文档站的配置、支持的模型、部署、VoxCPM 四篇中文文档；源码 `lib/config/model-slots.ts`、`lib/chat/pi/README.md`、`director-loop.ts`、`app/api/chat/pi/route.ts`、`lib/server/model-config/llm.ts`；`eval/orchestration/` 下的说明和脚本注释。
- **OpenMAIC 的 issue**：#152、#271、#468、#596、#761、#2116、#2235；PR #2236。
- **OpenBMB**：MiniCPM、MiniCPM-V、VoxCPM、MiniCPM-OCR 四个仓库的 README；MiniCPM5-15B-A2.5B 的 Ollama、llama.cpp、SGLang 三份部署指南；MiniCPM-OCR 的常见问题。
