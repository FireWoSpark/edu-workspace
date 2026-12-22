# 样本 50 条（2026-12-18 取数；每条的完整字段见 sample-50.jsonl）

三段式：**输入** = 适用模式与触发条件；**输出** = 有没有成片可看、热度；**结构** = 控制语法骨架与可替换变量。证据 A 官方一手 / B 有成片可核对 / C 只有文本。

## Claude（17 条：提示词 12、作品 1、仓库 4）

| # | 类型 | 名称 | 热度 | 输入：适用模式 / 触发 | 结构骨架 | 可替换变量 | 证据 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 1 | 提示词 | [Get oriented in a new repository](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | 要匹配的参照物、验收方式 | A | Claude Code 官方 Prompt… |
| 2 | 提示词 | [Find where something happens](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | {behavior} | A | Claude Code 官方 Prompt… |
| 3 | 提示词 | [Find and fix a failing test](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 | {test} | A | Claude Code 官方 Prompt… |
| 4 | 提示词 | [Write tests, run them, fix failures](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 | {path} | A | Claude Code 官方 Prompt… |
| 5 | 提示词 | [Review your changes before you commit](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | 要匹配的参照物、验收方式 | A | Claude Code 官方 Prompt… |
| 6 | 提示词 | [Implement from a screenshot and self-ch…](https://code.claude.com/docs/en/prompt-library) | — | 粘贴设计图后发送 | 带自检 + 直接给材料 | 要匹配的参照物、验收方式 | A | Claude Code 官方 Prompt… |
| 7 | 提示词 | [Build a small internal tool from scratch](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | {tool} | A | Claude Code 官方 Prompt… |
| 8 | 提示词 | [Draft a spec by interview](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | {feature} | A | Claude Code 官方 Prompt… |
| 9 | 提示词 | [Fix a precise visual bug](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 带自检 + 给阈值 | {element}、{amount}、{container}、{viewport} | A | Claude Code 官方 Prompt… |
| 10 | 提示词 | [Run a security review with a subagent](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 交给子代理 | {path} | A | Claude Code 官方 Prompt… |
| 11 | 提示词 | [Turn a recurring task into a skill](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 固化成 skill / 规则 / 工具 | {name}、{steps} | A | Claude Code 官方 Prompt… |
| 12 | 提示词 | [Migrate a pattern across the codebase](https://code.claude.com/docs/en/prompt-library) | — | 直接发送 | 一句话说清要什么 | {from}、{to} | A | Claude Code 官方 Prompt… |
| 13 | 作品 | [3D Physics Playground](https://madewithclaude.com/artifact/3d-physics-playground) | — | 单文件交互式 Artifact（可 Remix） | 单文件交互式 Artifact（HTML/CSS/JS，可 Remix） | 主题与玩法、视觉风格 | B | Made with Claude 画廊 |
| 14 | 仓库 | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 241,870 ★ | A single CLAUDE.md file to improve Claude C… | 见仓库（未逐条读内容） | — | C | GitHub |
| 15 | 仓库 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60,280 ★ | A hand-picked collection of the finest of r… | 见仓库（未逐条读内容） | — | C | GitHub |
| 16 | 仓库 | [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) | 27,392 ★ | A collection of 100+ specialized Claude Cod… | 见仓库（未逐条读内容） | — | C | GitHub |
| 17 | 仓库 | [Piebald-AI/claude-code-system-prompts](https://github.com/Piebald-AI/claude-code-system-prompts) | 13,354 ★ | All parts of Claude Code's system prompt, b… | 见仓库（未逐条读内容） | — | C | GitHub |

## GPT-6.3 Astra（16 条：提示词 12、作品 2、仓库 2）

| # | 类型 | 名称 | 热度 | 输入：适用模式 / 触发 | 结构骨架 | 可替换变量 | 证据 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 35 | 提示词 | [Independent judgment](https://developers.openai.com/api/docs/guides/latest-model) | — | A user's suggestion may introduce new infor… | 系统提示词规则：情境 → 期望行为 → 例外条件 | 情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）、期望行为、例外条件 | A | OpenAI 官方文档 |
| 36 | 提示词 | [Task completion](https://developers.openai.com/api/docs/guides/latest-model) | — | For tasks that run without supervision, def… | 系统提示词规则：情境 → 期望行为 → 例外条件 | 情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）、期望行为、例外条件 | A | OpenAI 官方文档 |
| 37 | 提示词 | [Progress updates](https://developers.openai.com/api/docs/guides/latest-model) | — | If your application displays progress updat… | 系统提示词规则：情境 → 期望行为 → 例外条件 | 情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）、期望行为、例外条件 | A | OpenAI 官方文档 |
| 38 | 提示词 | [Writing for others](https://developers.openai.com/api/docs/guides/latest-model) | — | When your application turns internal notes … | 系统提示词规则：情境 → 期望行为 → 例外条件 | 情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）、期望行为、例外条件 | A | OpenAI 官方文档 |
| 39 | 提示词 | [Code-driven animation](https://developers.openai.com/api/docs/guides/latest-model) | — | Describe how the animation should move. | 系统提示词规则：情境 → 期望行为 → 例外条件 | 情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）、期望行为、例外条件 | A | OpenAI 官方文档 |
| 40 | 提示词 | [One cat prompt in Opus 5.6, GPT-6.3 Ast…](https://x.com/Lumesssss/status/2130421958408044773) | 313.7万播放 · 516 赞（2026-12-14 采… | compare | 一句话任务指令（英语，21 字符） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 41 | 提示词 | [A pirate-ship cannon battle game in Thr…](https://x.com/akakuma0219/status/2131561938668945746) | 93.8万播放 · 3075 赞（2026-12-14 采… | threejs / blender | 一句话任务指令（日语，17 字符） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 42 | 提示词 | [“Make the most AI-slop video you possib…](https://x.com/MatthewBerman/status/2131483662709592168) | 83.8万播放 · 9300 赞（2026-12-14 采… | av | 一句话任务指令（英语，44 字符；提到 video） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 43 | 提示词 | [200 gummy bears melted into one giant b…](https://x.com/0xRhinoX/status/2131500967778553909) | 51.1万播放 · 651 赞（2026-12-14 采样） | compare | 一句话任务指令（英语，61 字符） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 44 | 提示词 | [A full music video for Jay Chou's Dao X…](https://x.com/LanzhiAI/status/2131782281404506400) | 48.6万播放 · 2344 赞（2026-12-14 采… | av | 一句话任务指令（中文，15 字符；提到 mv） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 45 | 提示词 | [Red supercar on Christmas night: Astra …](https://x.com/0chob/status/2130723847787712981) | 42.1万播放 · 974 赞（2026-12-14 采样） | threejs | 一句话任务指令（英语，68 字符；提到 three.js） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 46 | 提示词 | [Guitar tab written from a performance v…](https://x.com/TacKn79/status/2131744659064172714) | 39.5万播放 · 3278 赞（2026-12-14 采… | av | 一句话任务指令（日语，9 字符） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 47 | 作品 | [The launch film 6.3 Astra made itself（6…](https://x.com/OpenAI/status/2131466959531442389) | 1925.0万播放 · 91284 赞（2026-12-1… | official | 作品（作者未公开 prompt） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 48 | 作品 | [A dog that disappears when you pause（一按…](https://x.com/Elizaveta_ai/status/2131841074440118479) | 1617.2万播放 · 58809 赞（2026-12-1… | av | 作品（作者未公开 prompt） | 任务目标（一句话）、技术栈（如 three.js / Blender / Suno）、时长与交付形式 | B | flowith-ai 聚合的 X 作品（f… |
| 49 | 仓库 | [momozi1996/awesome-gpt-6.3-astra-games](https://github.com/momozi1996/awesome-gpt-6.3-astra-games) | 201 ★ | GPT-6.3 Astra 游戏合集 🎮 154+ 款可直接在浏览器体验的 AI / … | 见仓库（未逐条读内容） | — | C | GitHub |
| 50 | 仓库 | [51bodila/101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3) | 747 ★ | unlock 101% of GPT-6.3 Astra, set up the wa… | 见仓库（未逐条读内容） | — | C | GitHub |

## MiniMax H3（17 条：提示词 14、Skill 2、仓库 1）

| # | 类型 | 名称 | 热度 | 输入：适用模式 / 触发 | 结构骨架 | 可替换变量 | 证据 | 来源 |
|---|---|---|---|---|---|---|---|---|
| 18 | 提示词 | [官方案例 1：T2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 文生视频 | 三字段式、镜头 [Shot N]、切点 At 00:0X.XXX、说话人 (S1)、台词 <d>[语言]…</d>、镜… | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | A | MiniMax 官方仓库 MiniMax-… |
| 19 | 提示词 | [官方案例 2：I2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 首帧图生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、说话人 (S1)、台词 <d>[语言]…</d>、参考标签 <P… | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | A | MiniMax 官方仓库 MiniMax-… |
| 20 | 提示词 | [官方案例 3：FL2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 首尾帧生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、镜头运动术语 | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | A | MiniMax 官方仓库 MiniMax-… |
| 21 | 提示词 | [官方案例 4：L2VA](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) | — | 尾帧图生视频 | 三字段式、首帧/尾帧对齐指令、镜头 [Shot N]、参考标签 <Picture/Video/Audio N>、镜头运… | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | A | MiniMax 官方仓库 MiniMax-… |
| 22 | Skill | [h3-prompt-writing](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md) | — | Write MiniMax H3 video generation prompts f… | 官方 SKILL.md：工作流步骤 + 参考文件（base-en.txt / ref-en.txt） | 输入模式 T2VA/I2VA/FL2VA/L2VA/Ref2VA、风格模板（8 个） | A | MiniMax 官方仓库 MiniMax-… |
| 23 | Skill | [brand-promo-video-generator](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/brand-promo-video-generator/SKILL.md) | — | For marketers and creators producing promot… | 官方 SKILL.md：工作流步骤 + 参考文件（base-en.txt / ref-en.txt） | 输入模式 T2VA/I2VA/FL2VA/L2VA/Ref2VA、风格模板（8 个） | A | MiniMax 官方仓库 MiniMax-… |
| 24 | 提示词 | [Telescope Peek At MiniMax Fashion](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 4 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | AtlasCloudAI H3 词库（标注… |
| 25 | 提示词 | [Abstract Tech MG Brand Short For H3](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 2 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | AtlasCloudAI H3 词库（标注… |
| 26 | 提示词 | [Digital Pet Compendium Interface Animat…](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 5 张参考图 · 0 段参考视频 | 自由文本（非官方字段式） | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | AtlasCloudAI H3 词库（标注… |
| 27 | 提示词 | [Character, Action, And Shot Reference](https://github.com/AtlasCloudAI/awesome-minimax-h3-prompts/blob/main/data/prompts.json) | — | 0 张参考图 · 3 段参考视频 | 自由文本（非官方字段式）、一句话任务指令 | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | AtlasCloudAI H3 词库（标注… |
| 28 | 提示词 | [Action Film Study 735905（动作短片案例 735905）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/10-second-16-9-photoreal-cinematic-wide-shot-fly-735905.json) | — | text-to-video · 10s · 16:9 | 镜头运动术语 | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | BeatAPI H3 词库 |
| 29 | 提示词 | [Made with on（Made with on）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/made-with-on-438174.json) | — | text-to-video · 15s · 16:9 | 镜头运动术语 | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | BeatAPI H3 词库 |
| 30 | 提示词 | [Six-character banquet hall battle（六人宴会厅…](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/created-with-minimax-design-578150.json) | — | text-to-video · 15s · 16:9 | 自由文本（非官方字段式） | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | BeatAPI H3 词库 |
| 31 | 提示词 | [Rain stopping fantasy mishap（止雨魔法的意外）](https://github.com/BeatAPI/awesome-minimax-h3-prompts/blob/main/prompts/video-prompt-case-877940-877940.json) | — | reference-to-video · 14s · 16:9 | 六段式、镜头 [Shot N]、切点 At 00:0X.XXX、参考标签 <Picture/Video/Audio N… | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | BeatAPI H3 词库 |
| 32 | 提示词 | [MiniMax H3 Dialogue Example & Prompt: B…](https://maxvideoai.com/video/652d2223-9c9e-4194-8a53-e71b0e95755a) | — | Text to video · 12s · 16:9 · 768P | 自由文本（非官方字段式） | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | MaxVideoAI 案例库 |
| 33 | 提示词 | [MiniMax H3 Max AI Short Film & Prompt: …](https://maxvideoai.com/video/e8380225-db8c-4634-bfd6-1c47270dde7f) | — | Text to video · 12s · 16:9 · 768P | 镜头运动术语 | 主体/说话人 (S1)(S2)、场景与风格、镜头运动（类型+幅度+速度）、切点 At 00:0X.XXX、台词 <d>… | B | MaxVideoAI 案例库 |
| 34 | 仓库 | [LoveRain1997/h3-prompt-journal](https://github.com/LoveRain1997/h3-prompt-journal) | 615 ★ | Case-study journal of MiniMax H3 prompt eng… | 见仓库（未逐条读内容） | — | C | GitHub |
