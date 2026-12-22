# 29 · 抽取 CSS / 设计样式的 Agent Skill Top 10：从网页、截图、代码、Figma 把样式提取出来

> 调研日：2026-12-21。星数、fork 数、建仓日期、归档状态、许可证由主笔用 GitHub 仓库 API 逐一复核（111 个仓库）；技能内容来自主笔读的 91 份 SKILL.md 和若干 README。没有安装、没有运行任何技能，结论里的"依赖"都来自 SKILL.md 与 README 的原文。
> 证据标注：`✔` 主笔亲自读到（GitHub API、SKILL.md、README）；`○` 只见仓库描述或搜索摘要；`?` 未核实或没找到。
> 相关：[UI 设计：做界面的 Skill Top 10](./16-ui-design-skills-and-style-resources.md)（那里排的是"做界面"，本篇排的是"从已有的东西里抽样式"）· [网页模板与去 AI 味](./22-web-templates-anti-slop-ui-humanizer-top-10.md) · [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [调研脚本](./playbook/README.md) · [原始数据](./data/extract-css-skills/README.md)

## 1. 结论先行

1. **"抽取样式"的 Skill 分两大家族。** A 类把样式**归纳**成可复用的东西——CSS 变量、设计令牌、DESIGN.md、风格指南，或一个新建的设计技能；B 类把样式**用掉**——复刻整站。本篇 Top 10 是 A 类，B 类单列在 §5。候选池 1,112 个仓库，入围 89 个，加上追查大合集时补进的 22 个，共 111 个逐个用 API 复核 ✔。
2. **星数前三名都在大合集里，是子技能或子流程，而且各有前提。** impeccable 的 `extract` 流程（129,040 星）是从**自己的代码库**里把重复组件和硬编码值整理成令牌，不读网页；claude-code-templates 的 `design-mirror`（35,150 星）从网址抽令牌再套到你的代码，但**必须带 Bright Data 的付费 API key**；stitch-skills 的 `extract-design-md`（18,606 星）主要面向源代码，网址是第二模式 ✔。
3. **独立仓库里，从网址一把抽出、不用任何账号或 key 的是两个。** `Manavarya09/design-extract`（5,377 星）：`npx designlang <url>`，无头浏览器读实时 DOM，README 自称"Needs Node.js 20 or later. No account, no API key"，输出里有 `variables.css`、Tailwind 配置、shadcn 主题、W3C DTCG 令牌；`arvindrk/extract-design-system`（416 星，第 11 名）：`npx extract-design-system <url>`，输出 `tokens.css`、`tokens.json` ✔。
4. **真正产出 CSS 文件的很少。** 多数"抽取"技能的产物是 DESIGN.md——给 AI 读的散文，不是样式表。要机器可读的 CSS 变量，认准 designlang、extract-design-system、rico-skills（`variables.css`、`theme.css`，第 13 名）；来源是 Figma 时是 figma-console-mcp 的 `design-tokens-sync`（Figma 变量 → CSS 自定义属性 / Tailwind / SCSS）✔。
5. **怎么读到"计算样式"分四派，决定你要装什么。** ① 自己起无头浏览器跑脚本：designlang、extract-design-system、stitch 的网址模式（要 Node + Puppeteer）；② 要 Playwright MCP：senlindesign/taste-skill（首次下载约 100 MB Chromium）；③ 要 `agent-browser` 命令行：Paidax01/web-to-design-md，用 `agent-browser eval` 读计算样式、CSS 变量和样式表规则，并明文"Do not use screenshots as a default evidence source"；④ 不跑脚本，纯提示词让 agent 自己看：Trystan-SA 的 design-system-extract、hue ✔。
6. **名字撞车多。** `dembrandt`（4,342 星）和 `ScreenCoder`（3,027 星）描述里像 Skill，目录里没有 SKILL.md，是命令行工具和研究系统；`senlindesign/taste-skill`（597 星，拆站）与 16 文档第 3 名 `Leonxlnx/taste-skill`（131,862 星，做界面）是两个仓库 ✔。
7. **长尾极长、同质化。** 按仓库描述粗筛，池子里"网址 / 截图 → 令牌或 DESIGN.md"类有 168 个，其中 114 个在 10 星以下；复刻类 71 个，49 个在 10 星以下 ○。星数最高的相关仓库不是抽取器，而是抽好的成品库 `VoltAgent/awesome-design-md`（143,512 星，没有 SKILL.md）✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 抽取 CSS / 样式的 Skill | 仓库里有 SKILL.md（或是合集中的子技能），用途是把一个已有来源（网页、截图、Figma、代码）的样式整理成可复用的东西：CSS 变量、设计令牌、DESIGN.md、风格指南，或一个新的设计技能。按"技能"排，不按"仓库"排 |
| 两大家族 | A 抽取并归纳（§3、§4）；B 抽取并复刻（§5）。克隆类技能也会量 CSS，但产物是整站代码，没有单独的令牌文件，所以不进 Top 10 |
| 合集中的子技能 | 一个仓库装了很多技能时，只有与"抽取样式"直接相关的子技能入榜，标"合集中的子技能"；同一仓库只占一行。impeccable 的 `extract` 是 SKILL.md 命令表里的一条流程，标"子流程" |
| 排除 | 没有 SKILL.md 的命令行工具、浏览器扩展、桌面应用、MCP 服务器本体（§6）；已经抽好的 DESIGN.md 成品库（§7）；与网页样式无关的"风格提取"和撞名仓库（§8） |
| 怎么排 | 按 GitHub 仓库星数；同时列 fork 数，用来识别星数异常。Top 10 的星 / fork 比在 7.9–17.3 之间，没有异常。星数是仓库整体的，不是子技能自己的——大合集里的子技能因此天然靠前，读榜时先看"来源 → 产物"那一列 |
| 日期与数字 | 全部取自 2026-12-21 当天的仓库 API；建仓日期写在建仓不到一年的行里，方便看新旧 |
| 只读 | 没有安装、没有运行任何技能；"要装什么""要不要 key"都抄自 SKILL.md 和 README 的原文 |
| 许可证一栏 | "无"是仓库里没有许可证文件（API 返回 none），默认版权保留；NOASSERTION 是 GitHub 没能识别许可证类型，要自己打开 LICENSE 看 |
| 方法 | GitHub 搜索 95 组（仓库 79 组、代码 12 组、README 4 组，分两轮）合成候选池 1,112 个仓库 → 入围 89 个、追查时补 22 个 → 仓库 API 复核 → 列目录树数 SKILL.md → 读 91 份 SKILL.md 的 front matter 和标题，对榜上的技能再读正文。查询原文和原始结果在 [data/extract-css-skills](./data/extract-css-skills/README.md) |

## 3. 抽取样式并归纳的 Skill Top 10

| # | 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 建仓 | 许可证 | 来源 → 产物 | 怎么读样式、要装什么 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `extract` 流程 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 合集中的子流程 | 129,040 | 7,903 | 2026-12-21 | 2025-11-16 | Apache-2.0 | 自己的代码库 → 重复组件、硬编码的色值 / 间距 / 字号整理成令牌和组件，写回设计系统目录 | 不读网页。纯流程 6 步：发现设计系统 → 找模式 → 计划 → 抽取 → 迁移 → 写文档；SKILL.md 命令表第 47 行 ✔ |
| 2 | `design-mirror` | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | 合集中的子技能（934 个之一） | 35,150 | 4,443 | 2026-12-21 | 2025-07-04 | MIT | 网址 → 配色、字体、间距、圆角、阴影、组件样式 → 套到你的代码库 | 靠 Bright Data Web Unlocker 截图 + 抓 HTML；Setup 写明要 `BRIGHTDATA_API_KEY` 和 `BRIGHTDATA_UNLOCKER_ZONE` 两个环境变量，是付费服务 ✔ |
| 3 | `stitch::extract-design-md` | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 合集中的子技能 | 18,606 | 1,813 | 2026-12-16 | 2026-01-16 | Apache-2.0 | 前端源代码（主）或网址 → Stitch 兼容的 DESIGN.md | 源码模式只读文件；网址模式用自带脚本起 Puppeteer 无头 Chrome 本地渲染并截图，原文"No API key and no third-party extraction service"。SKILL.md 19,780 字节 ✔ |
| 4 | `extract-design` | [Manavarya09/design-extract](https://github.com/Manavarya09/design-extract) | 独立仓库 | 5,377 | 440 | 2026-12-09 | 2026-04-15 | MIT | 网址 → 8 类文件：`*-design-language.md`、`preview.html`、`design-tokens.json`（W3C DTCG）、`tailwind.config.js`、`variables.css`、`figma-variables.json`、`theme.js`、`shadcn-theme.css`；另打 WCAG 分 | SKILL.md 只有 3,344 字节，是 `npx designlang <url>` 的壳；README："points a headless browser at any URL and reads the design system off the live DOM"，要 Node.js 20+，不用账号和 key ✔ |
| 5 | `design-dna` | [zanwei/design-dna](https://github.com/zanwei/design-dna) | 独立仓库 | 2,298 | 142 | 2026-08-28 | 2026-03-23 | MIT | 图片 / 截图 / 网址 → Design DNA JSON（令牌、定性风格、视觉特效三个维度）→ 可再用这份 JSON 生成页面 | 截图先跑 `scripts/measure-colors.mjs` 实测颜色，原文"Do not estimate hex values by eye"；网址只写"fetch and analyze the page's visual design"；成品用 `scripts/verify.mjs` 按 ΔE 打分 ✔ |
| 6 | `design-system-extract` | [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) | 合集中的子技能 | 2,086 | 248 | 2026-11-23 | 2026-04-27 | MIT | 代码库 / 品牌手册 / 截图 → 项目自己格式的令牌文件（CSS 变量、Tailwind 主题、TypeScript 或 DTCG JSON）+ 一份"产品哪里和自己不一致"的报告 | 纯提示词，没有脚本：读主题文件，按出现频次排色值和间距，合并近似值（`#2563EB` 和 `#2564EB` 算一个蓝），按角色命名。SKILL.md 3,753 字节 ✔ |
| 7 | `hue` | [dominikmartn/hue](https://github.com/dominikmartn/hue) | 独立仓库 | 994 | 76 | 2026-11-10 | 2026-04-12 | MIT | 品牌名 / 网址 / 本地代码库 / 截图 / 文字描述 → 一套新的设计语言技能（SKILL.md、tokens.md、components.md、platform-mapping.md、preview.html） | SKILL.md 62,649 字节、13 个阶段；网址用 `curl` 抓原始 HTML 配 `rg` 解析，写明"Preferred: Use Chrome DevTools MCP when available"以拿到计算值；支持 Claude Code 和 Codex ✔ |
| 8 | `taste-skill` | [senlindesign/taste-skill](https://github.com/senlindesign/taste-skill) | 独立仓库 | 597 | 57 | 2026-07-07 | 2026-05-24 | **无** | 网址 → `{domain}.md` + `{domain}.json`：令牌（颜色、字体、间距、圆角、阴影、栅格）加"taste DNA"（设计取舍） | 硬性要求 Playwright MCP（`npx -y @playwright/mcp@latest`，首次下载约 100 MB Chromium）；真实浏览器抓 DOM 和截图后跑 4 步分析。与 Leonxlnx/taste-skill 无关 ✔ |
| 9 | `style-extractor` | [Lucent-Snow/style-extractor](https://github.com/Lucent-Snow/style-extractor) | 独立仓库 | 467 | 27 | 2026-03-13 | 2026-02-03 | **无** | 网址或网页仓库 → 风格指南 + 动效附录：语义令牌、组件与状态规则、运行时动画证据 | 写给 Codex；带 5 个脚本（`transition-scanner.js` 扫过渡和 @keyframes、`interaction-diff.js`、`motion-tools.js`、`library-detect.js`、`extract-keyframes.py`）；开工前要先读一份"参考包"（9nine 或 MotherDuck）当质量标杆 ✔ |
| 10 | `web-to-design-md` | [Paidax01/web-to-design-md](https://github.com/Paidax01/web-to-design-md) | 独立仓库 | 452 | 36 | 2026-04-18 | 2026-04-18 | **无** | 网址 → design.md / DESIGN.md（视觉语言、布局系统、交互模式、内容风格） | 以 `agent-browser eval` 为主抽取层：DOM、计算样式、CSS 变量、可读的样式表规则；明文"Do not use screenshots as a default evidence source"，也明文不许悄悄退回 Playwright 或 Chrome CLI；`agent-browser` 缺了先帮装 ✔ |

读榜时要注意的三点：

- **第 1、2 名不能直接拿来"从网页抽 CSS"。** impeccable 的 `extract` 第一步是"Find the design system, component library, or shared UI directory"，对象是你自己的仓库；design-mirror 的全部捕获都走 Bright Data，没有 key 就跑不起来 ✔。
- **第 8、9、10 名没有许可证。** 仓库里读不到 LICENSE（API 返回 none），默认版权保留，商用前要问作者 ✔。
- **第 4 名的技能本身很薄。** 3 KB 的 SKILL.md 只做了三件事：装 `designlang`、跑命令、把产物念给用户听；能力全在 npm 包里。同类"壳技能"还有第 11 名（2 KB → `npx extract-design-system`）和第 22 名 brandmd（→ `npx brandmd`）✔。

## 4. 第 11 名往后，以及按手头的来源怎么选

### 4.1 第 11–24 名

| # | 技能 | 仓库 | Stars | forks | 最后推送 | 许可证 | 来源 → 产物 | 要装什么 |
|---|---|---|---|---|---|---|---|---|
| 11 | `extract-design-system` | [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | 416 | 38 | 2026-09-05 | MIT | 网址 → `.extract-design-system/raw.json`、`normalized.json`，再生成 `design-system/tokens.json`、`design-system/tokens.css` | `npx playwright install chromium`，然后 `npx extract-design-system <url>` ✔ |
| 12 | `extract-design` | [danielvm-git/bigpowers](https://github.com/danielvm-git/bigpowers) | 300 | 23 | 2026-12-21 | MIT | HTML 原型（claude.ai/design 或任何有样式的页面）→ Google 格式的 DESIGN.md：机器可读令牌 + AI 写的说明 | Puppeteer；front matter 标 `model: sonnet` ✔ |
| 13 | `rico-design-md` | [ricocc/rico-skills](https://github.com/ricocc/rico-skills) | 280 | 38 | 2026-11-05 | MIT | 网址 → DESIGN.md、preview.html、tokens.json（DTCG）、`variables.css`、`theme.css`；可在几种格式间互转 | 未读脚本细节 ? |
| 14 | `anydesign` | [uxKero/anydesign](https://github.com/uxKero/anydesign) | 272 | 19 | 2026-09-15 | MIT | 截图 / 网址 / Figma 文件 → design.md（令牌、组件、布局、品牌规则）；或只抄一个元素（导航栏、卡片）写成 element.md | 有脚本；设了 token 预算 ✔ |
| 15 | `design-md` | [TerminalSkills/skills](https://github.com/TerminalSkills/skills) | 246 | 46 | 2026-12-12 | Apache-2.0 | 目标网站 → DESIGN.md（Stitch 结构）；也能直接用现成的 DESIGN.md | SKILL.md 4,488 字节；推荐 awesome-design-md 的现成文件 ✔ |
| 16 | `brand-to-design-md` | [shaom/brand-to-design-md-skill](https://github.com/shaom/brand-to-design-md-skill) | 214 | 18 | 2026-08-08 | 无 | 品牌官网 / 新闻稿页 → DESIGN.md，可选一个单文件 HTML 演示 | 自称"source-aware"，每个值注明出处 ✔ |
| 17 | `extract-design-system` | [espennilsen/pi](https://github.com/espennilsen/pi) | 122 | 13 | 2026-12-11 | MIT | 网址（公开或 localhost）→ 结构化令牌，可选写进 Penpot 项目 | 有头 Playwright 浏览器跑脚本，再补一轮 CSS 源文件分析 ✔ |
| 18 | 模式 J「制作 DESIGN.md」 | [leishifu666/lsf-website-design](https://github.com/leishifu666/lsf-website-design) | 112 | 9 | 2026-12-03 | MIT | 网站 / 仓库 → DESIGN.md（中文；它是九种模式的总入口，J 模式专管这件事） | 自带评审流程，视觉评审可用 Gemini / Claude ✔ |
| 19 | `figma-extract-design-system` | [southleft/figma-console-mcp-skills](https://github.com/southleft/figma-console-mcp-skills) | 103 | 6 | 2026-08-16 | MIT | 没有设计系统的已上线应用代码 → DTCG 令牌 + Storybook 包，可选回写 Figma | 同一仓库另有 `figma-export-tokens`（见 §4.3）✔ |
| 20 | `get-web-design` | [liaocaoxuezhe/get-web-design](https://github.com/liaocaoxuezhe/get-web-design) | 79 | 10 | 2026-09-12 | 无 | 网址 → DESIGN.md（中文；"不用单独的 API key"，由当前 agent 分析 DOM 和计算 CSS） | 自述是 design-extractor Chrome 扩展的命令行移植版 ✔ |
| 21 | `design-md-extractor` | [jpoindexter/design-md-extractor](https://github.com/jpoindexter/design-md-extractor) | 76 | 5 | 2026-12-10 | MIT | 公开网站 → DESIGN.md | SKILL.md 只有 1 KB ✔ |
| 22 | `brandmd` | [yuvrajangadsingh/brandmd](https://github.com/yuvrajangadsingh/brandmd) | 76 | 6 | 2026-11-18 | MIT | 网址 → DESIGN.md | `npx brandmd`；allowed-tools 只开了 `Bash(npx brandmd *)`、Read、Write ✔ |
| 23 | `getdesign` | [MohtashamMurshid/getdesign](https://github.com/MohtashamMurshid/getdesign) | 58 | 5 | 2026-09-13 | MIT | 网址 → 9 节的 design.md | 只用 agent 自带的 WebFetch、截图和写文件 ✔ |
| 24 | `figma-explorer` | [allan-simon/figma-kiwi-protocol](https://github.com/allan-simon/figma-kiwi-protocol) | 55 | 4 | 2026-05-13 | MIT | Figma 文件 → 场景图、SVG、CSS 属性，"no REST API rate limits" | 解 Figma 的二进制 Kiwi 协议：要在 Chrome 里抓 WebSocket 帧，要配环境变量 ✔ |

再往后的同题技能（都在 30 星以下）：`ake77-code/distill-design`（27，网址 → DESIGN.md，可选 preview.html）、`nathanonn/agent-skills` 的 `extract-design-md`（23，用 playwright-cli 读 CSS 自定义属性和计算样式，再用官方 linter 校验）、`kalilfagundes/design-system-extractor-skill`（12，Python 预处理以免撑爆上下文，产物是带原站片段的 HTML 文档）、`KunalKumarkkr01/design-system-extractor`（8，要求 Chrome DevTools MCP）、`obaid1dev/dea`（8，先量再建）、`Ramones2333/Design-System-Extraction-skill`（8，来源可以是 Figma、截图、Storybook、CSS 文件）、`ryanwei0815/design-system-extractor`（3，只吃截图，带"性格评分"）、`kevincostes/design-steal`（1，拆成一份可复用的品牌设计技能）✔（均读过 SKILL.md 的 description）。

### 4.2 按手头的来源选（判断）

| 你手上有什么 | 想要 CSS / 令牌文件 | 想要 DESIGN.md（给 AI 读的） |
|---|---|---|
| 只有一个网址，不想注册、不想付费 | design-extract（`npx designlang`，Node 20+）；extract-design-system（`npx`，要 Playwright Chromium） | web-to-design-md（要 `agent-browser`）；extract-design-md 的网址模式（要 Puppeteer）；brandmd；get-web-design |
| 已经装了 Playwright MCP | taste-skill（senlindesign） | 同左 |
| 已经装了 Chrome DevTools MCP | hue（产物是一整个新技能，含 tokens.md） | hue；KunalKumarkkr01/design-system-extractor |
| 只有截图或设计稿图片 | design-dna（先实测颜色，再出 JSON）；ryanwei0815/design-system-extractor | anydesign |
| 有源代码 | impeccable 的 `extract`；design-system-extract；extract-design-md 的源码模式；figma-extract-design-system | 同左；bigpowers 的 extract-design（吃 HTML 原型） |
| 有 Figma 文件 | figma-console-mcp 的 `design-tokens-sync`（→ CSS 自定义属性、Tailwind、SCSS、DTCG 等）；figma-console-mcp-skills 的 `figma-export-tokens` | anydesign（支持 Figma 链接）；work-with-design-systems |
| 在意动效和交互 | style-extractor（5 个动效脚本）；yazzang-homelab/replica-suite 的 `web-extract-styles`（1 星，按区块出计算样式 dump、hover / scroll / click 状态差分）；sergeapollonov/webtrace 的 `reverse-engineer-website`（0 星，W3C 令牌 + Tailwind v4 @theme，Playwright / CDP 本地跑，"zero API keys"） | luukalleman/clone-study（第 2b 阶段专门抽令牌） |

### 4.3 来源是 Figma 的两个大仓库

| 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 许可证 | 来源 → 产物 | 依赖 |
|---|---|---|---|---|---|---|---|---|
| `design-tokens-sync`、`import-web-page` | [southleft/figma-console-mcp](https://github.com/southleft/figma-console-mcp) | 合集中的子技能（MCP 服务器自带 9 个技能） | 3,643 | 326 | 2026-12-16 | MIT | `design-tokens-sync`：Figma 变量 ↔ 代码，格式含 DTCG、CSS 自定义属性、Tailwind v4/v3、SCSS、TypeScript、JSON、Style Dictionary、Tokens Studio；`import-web-page`：把网页、localhost 或一段 HTML 导进 Figma 变成可编辑图层，并报告哪些值在文件里没有对应令牌 | 要 Figma 桌面版和这个 MCP 服务器；两个技能都要求先 dry run ✔ |
| `figma-extract-design-system`、`figma-export-tokens` | [southleft/figma-console-mcp-skills](https://github.com/southleft/figma-console-mcp-skills) | 合集中的子技能（23 个） | 103 | 6 | 2026-08-16 | MIT | `figma-export-tokens`：Figma 变量 → 令牌文件（格式同上）；`figma-extract-design-system`：应用代码 → 令牌和 Storybook | 上一行那套能力改写成给 Figma 原生 agent 用的 Markdown 技能 ✔ |
| `work-with-design-systems` | [natdexterra/work-with-design-systems](https://github.com/natdexterra/work-with-design-systems) | 独立仓库 | 54 | 3 | 2026-10-20 | MIT | Figma 设计系统的只读审计和构建，可选把 tokens.css 导到代码库 | SKILL.md 37,959 字节；需要连接 Figma ✔ |

### 4.4 和"自己写探针读计算样式"相比，这些技能多做了什么（判断）

只读若干关键元素的 `getComputedStyle`，这些技能还做了五件事：① 读 `:root` 上的 CSS 自定义属性和整张样式表规则，而不只是元素上算出来的值（web-to-design-md、nathanonn）；② 抓 hover、focus、滚动前后的状态差分和 `@keyframes`（style-extractor、replica-suite）；③ 分辨率切换抓断点（TerminalSkills 的 clone-website、pi）；④ 合并近似值并命名——把 `#2563EB` 和 `#2564EB` 判成一个蓝（Trystan-SA 第 3 阶段），或者只保留用了 3 次以上的模式（impeccable）；⑤ 对比度和 WCAG 打分（designlang、realtahailyas 的 replica-design）。反过来，这些技能也都止于"读到的值"，没有任何一个声称能拿到被删掉的源码。

## 5. 第二类：抽取并复刻（克隆类 Skill）

克隆类技能把 CSS 抽取藏在"侦察"一步里，产物是整站代码。按星数列前 16 个，都是主笔读过 SKILL.md 的 description 的 ✔。

| # | 技能 | 仓库 | Stars | forks | 最后推送 | 许可证 | 做什么 | 和 CSS 抽取有关的部分 |
|---|---|---|---|---|---|---|---|---|
| 1 | `clone-website` | [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | 41,364 | 6,073 | 2026-12-21 | MIT | 网址 → 本地可运行代码，含真实内容、素材、响应式和交互；Map → Observe before building → Build → Compare / repair → Deliver | SKILL.md 6,762 字节，没有单独的令牌产物 |
| 2 | `vision-skills` | [Anionex/agent-vision-toolkit](https://github.com/Anionex/agent-vision-toolkit) | 1,272 | 52 | 2026-12-17 | MIT | 本地视觉命令行（glance、ground、detect、trace、crop），让纯文本模型能看图；"还原成 HTML/SVG"是用途之一 | 相邻：是看图工具，不是拆样式 |
| 3 | `claude-skill-web-clone` | [Jane-xiaoer/claude-skill-web-clone](https://github.com/Jane-xiaoer/claude-skill-web-clone) | 1,158 | 133 | 2026-06-30 | MIT | 复刻方法论（中文）："真源码至上"——先去 GitHub 找源码，再浏览器侦察；静态站 / React 内容站 / WebGL 站三条路 | 有浏览器探针一步，但没有令牌文件 |
| 4 | `draw-ui` | [oil-oil/draw-ui](https://github.com/oil-oil/draw-ui) | 581 | 85 | 2026-11-25 | 无 | 出 UI 设计稿；按需把设计稿或截图还原成 HTML/CSS 或小程序 | 输入是截图，不读网页 |
| 5 | `clone-website` | [TerminalSkills/skills](https://github.com/TerminalSkills/skills) | 246 | 46 | 2026-12-12 | Apache-2.0 | 抓页面、断点、设计令牌、素材和交互状态，写进 `capture/`，再逐段重建并比对 | 明确把 design tokens 列为捕获项；SKILL.md 22,381 字节 |
| 6 | `perfect-web-clone-skill` | [ericshang98/perfect-web-clone-skill](https://github.com/ericshang98/perfect-web-clone-skill) | 202 | 16 | 2026-08-22 | MIT | 网址 → Vite + React 复刻，自带一套确定性的"手和眼"循环：取证、计划、逐段实现、比对、修复 | 有"捕获可信证据"一步 |
| 7 | `ky-design-to-html` | [KyrieCheungYep/ky-design-to-html-skill](https://github.com/KyrieCheungYep/ky-design-to-html-skill) | 166 | 23 | 2026-06-02 | 无 | 截图、导出的设计稿 → HTML/CSS，先拆布局、分离素材 | 输入是图片 |
| 8 | `clone-website` | [braxtonROSE4/clone-any-website](https://github.com/braxtonROSE4/clone-any-website) | 74 | 7 | 2026-11-13 | 无 | 像素级复刻：抓 DOM、**CSS design tokens**、素材、字体和编译后的 JS 配置，逆向滚动动画 | front matter 写了 tested-with ego lite、实测过的站点 |
| 9 | `web-experience-cloner` | [Kris77z/web-experience-cloner](https://github.com/Kris77z/web-experience-cloner) | 71 | 5 | 2026-07-09 | MIT | 中文；动效站（WebGL、GSAP、Framer 导出）的逆向、离线复刻 | 静态反混淆 + 运行时拦截 |
| 10 | `clone-any-website` | [promptwhisper/clone-any-website-skill](https://github.com/promptwhisper/clone-any-website-skill) | 70 | 8 | 2026-08-30 | MIT | 公开网站 → 干净的本地项目，用可复现的视觉、交互、媒体、控制台、网络证据验收 | 明文"Untrusted Target Content" |
| 11 | `dittu` | [Manish-Tamang/dittu](https://github.com/Manish-Tamang/dittu) | 54 | 10 | 2026-12-11 | MIT | `dittu` 命令行把网站前端（布局、CSS、字体、图片、滚动动画）克隆进 Next.js / Astro，用像素差评分 | SKILL.md 2,592 字节，是 CLI 的壳 |
| 12 | `clone-study` | [luukalleman/clone-study](https://github.com/luukalleman/clone-study) | 27 | 7 | 2026-04-20 | MIT | Awwwards 级网站的"学习并重做"：抓结构、令牌、动画、素材清单，差异驱动循环 | **第 2b 阶段就是 Design token extraction** |
| 13 | `ui-reverse-engineering` | [voidmatcha/ui-clone-skills](https://github.com/voidmatcha/ui-clone-skills) | 24 | 4 | 2026-12-19 | Apache-2.0 | 三个技能：ui-capture 抓证据、ui-reverse-engineering 抽 CSS / 素材 / 滚动与动画、visual-debug 诊断差异 | description 明写"extract CSS, assets, scroll and animation behavior without building" |
| 14 | `web-clone-prompt` | [xiaopu-ai/web-clone-prompt](https://github.com/xiaopu-ai/web-clone-prompt) | 24 | 2 | 2026-07-02 | MIT | 中文；截图或网址 → 一份"确定性复刻 prompt"，精确到每个 hex、每条 Tailwind class | 产物是提示词 |
| 15 | `true-web-clone` | [SkyNotSilent/true-web-clone](https://github.com/SkyNotSilent/true-web-clone) | 17 | 1 | 2026-07-09 | MIT | "source-first, asset-first"的本地克隆，保留动画运行时、Lottie、GSAP、Swiper | 本机 web-clone-benchmark 用的就是它 ○ |
| 16 | `reverse-engineer-website`（webtrace） | [sergeapollonov/webtrace](https://github.com/sergeapollonov/webtrace) | 0 | 0 | 2026-12-18 | NOASSERTION | 本地 Playwright / CDP 重建：整页截图拼接、**W3C Design Tokens + Tailwind v4 @theme**、区块几何、动效探测 | 克隆类里唯一直接产令牌文件的，但建仓才三天 |

更小的同题技能：drshailesh88/ui-cloner-skill（10）、luigiluft/ditto（9，带"换成你的品牌令牌"的 rebrand 模式）、arkleselect/Website-UI-Replica-Skill（9，Codex 用，要求先像 F12 一样采集 DOM 和计算样式）、sevzq/screenshot-to-html（20）、guataiba/isac-cli（23，已归档，带一个复刻流水线技能）✔（均读过 description）。

## 6. 不是 Skill 的工具：描述像，目录里没有 SKILL.md

| 工具 | 仓库 | Stars | 最后推送 | 许可证 | 是什么 | 为什么不在榜 |
|---|---|---|---|---|---|---|
| dembrandt | [dembrandt/dembrandt](https://github.com/dembrandt/dembrandt) | 4,342 | 2026-12-20 | MIT | `npm install -g dembrandt`，一条命令抽设计系统，"Enforce it in CI" | 目录树里 SKILL.md 0 个 ✔ |
| TypeUI DESIGN.md Extractor | [bergside/design-md-chrome](https://github.com/bergside/design-md-chrome) | 3,283 | 2026-05-25 | MIT | Chrome 扩展，生成 DESIGN.md 或 SKILL.md | 没有 SKILL.md；16 文档已列为工具 ✔ |
| ScreenCoder | [leigest519/ScreenCoder](https://github.com/leigest519/ScreenCoder) | 3,027 | 2026-09-15 | Apache-2.0 | 截图 → HTML/CSS 的多代理系统，README 标注 EMNLP 2026 Main | 没有 SKILL.md ✔ |
| design2code | [mostafasadeghi97/design2code](https://github.com/mostafasadeghi97/design2code) | 692 | 2026-07-01 | MIT | 设计图（草图、线框、Figma、XD）→ HTML/CSS/JS | 没有 SKILL.md ✔ |
| Design-Learn | [GalaxyXieyu/Design-Learn](https://github.com/GalaxyXieyu/Design-Learn) | 171 | 2026-04-19 | MIT | Chrome + MCP 工作流，把参考站点的视觉语言变成 AI 可查询的规则 | 没有 SKILL.md ✔ |
| design-memory | [memvid/design-memory](https://github.com/memvid/design-memory) | 131 | 2026-02-15 | 无 | 确定性分析 + LLM 解读，从网站抽设计系统 | 没有 SKILL.md ✔ |
| stackmd | [Dragoon0x/stackmd](https://github.com/Dragoon0x/stackmd) | 87 | 2026-04-21 | NOASSERTION | `npx stackmd <url>` → STACK.md（品牌声音、UX 模式、视觉设计等产品 DNA） | 没有 SKILL.md ✔ |
| design-oracle | [jomvick/design-oracle](https://github.com/jomvick/design-oracle) | 81 | 2026-08-09 | MIT | Playwright 全页捕获，导出 Tailwind 配置、React 组件、令牌或 DESIGN.md；可当 MCP | 没有 SKILL.md ✔ |
| DesignMD | [byadityaraj/designmd](https://github.com/byadityaraj/designmd) | 80 | 2026-10-25 | MIT | 网页、CLI、MCP 三种入口，产物可以是 DESIGN.md 或 SKILL.md | 它**生成** SKILL.md，自己不是技能 ✔ |
| designpull | [hasi98/designpull](https://github.com/hasi98/designpull) | 56 | 2026-05-02 | MIT | Chrome 扩展，把全页截图和令牌发给你自己选的模型（Gemini / OpenAI / Claude / Ollama） | 没有 SKILL.md；要自带模型 key ✔ |
| ScreenWeave | [AyushPandey218/ScreenWeave](https://github.com/AyushPandey218/ScreenWeave) | 45 | 2026-12-10 | MIT | 截图 → HTML/CSS 或 React，本地 OCR，不需要付费推理 | 没有 SKILL.md ✔ |
| OpenStyle | [deepelementlab/openstyle](https://github.com/deepelementlab/openstyle) | 10 | 2026-05-03 | MIT | Python CLI，解析 HTML 模板的样式表和 DOM，输出 DESIGN.md | 没有 SKILL.md ✔ |
| imprint | [woai3c/imprint](https://github.com/woai3c/imprint) | 6 | 2026-09-19 | MIT | 桌面应用 + npm 包，导出 CSS 变量和 Tailwind v4 @theme | 没有 SKILL.md ✔ |
| website-design-systems-mcp | [Kargatharaakash/website-design-systems-mcp](https://github.com/Kargatharaakash/website-design-systems-mcp) | 21 | 2026-02-13 | MIT | MCP 服务器 | 没有 SKILL.md ✔ |
| design-md-figma | [bergside/design-md-figma](https://github.com/bergside/design-md-figma) | 162 | 2026-05-25 | MIT | Figma 插件 | 唯一的 SKILL.md 是"怎么开发 Figma 插件"的通用技能，与抽取无关 ✔ |

## 7. 已经抽好的成品库：是产物，不是抽取器

| 仓库 | Stars | forks | 最后推送 | 许可证 | 是什么 |
|---|---|---|---|---|---|
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 143,512 | 15,449 | 2026-12-11 | MIT | 各品牌 DESIGN.md 合集，"Drop one into your project"；没有 SKILL.md。16 文档写作时记的是 134 份 ✔ |
| [kwakseongjae/oh-my-design](https://github.com/kwakseongjae/oh-my-design) | 679 | 54 | 2026-12-14 | MIT | 一条命令安装"500+ quality-graded company DESIGN.md"；目录里有 90 个 SKILL.md，主笔没有逐个读 ? |
| [context-dot-dev/designmd-supply](https://github.com/context-dot-dev/designmd-supply) | 334 | 36 | 2026-12-19 | MIT | DESIGN.md 供应库 ○ |
| [ricocc/brands-design-md](https://github.com/ricocc/brands-design-md) | 184 | 12 | 2026-08-05 | 无 | 品牌 DESIGN.md 库 ○ |
| [SpaceZephyr/brand-design-md](https://github.com/SpaceZephyr/brand-design-md) | 118 | 11 | 2026-04-10 | 无 | 一个技能：按品牌名从 getdesign.md 网站取规范再生成 UI，支持 62 个品牌 ✔ |
| [educlopez/design-bites](https://github.com/educlopez/design-bites) | 100 | 12 | 2026-11-30 | MIT | 精选网站的 DESIGN.md ○ |
| [qiuyiwu1989-star/opendesign](https://github.com/qiuyiwu1989-star/opendesign) | 76 | 4 | 2026-08-27 | NOASSERTION | 自称 1,400+ 套"从现场站点抽取、按计算样式校验过"的 11 层令牌设计系统，配一个"设计总监"技能和 MCP；偏检索与建议，不替你抽 ✔ |
| [zhuyansen/awesome-claude-design-skills](https://github.com/zhuyansen/awesome-claude-design-skills) | 44 | 8 | 2026-12-20 | NOASSERTION | 设计类技能与工具的清单，本轮靠它发现了 design-extract ○ |

## 8. 落选与撞名

| 仓库 | Stars | 为什么落选 |
|---|---|---|
| [brightdata/skills](https://github.com/brightdata/skills) | 275 | 9 个技能全是抓数据（scrape、fetch、search、browser 等），没有设计抽取；design-mirror 不在这个仓库 ✔ |
| [Railly/tinte](https://github.com/Railly/tinte) | 639 | 主体是 tinte.dev 的主题注册表和安装；"Extract Theme from Image"是把图片 POST 到 ray.tinte.dev 的在线接口（AI 模式走 Claude Haiku），不读网页 CSS ✔ |
| [smixs/visual-skills](https://github.com/smixs/visual-skills) | 970 | 出图提示词技能（Nano Banana、GPT Image），与网页无关 ✔ |
| [irenerachel/visual-style-ppt-skill](https://github.com/irenerachel/visual-style-ppt-skill) | 405 | 做图片版 PPT ✔ |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | 3,761 | `design-token` 是定义令牌，`design-token-audit` 是审计令牌覆盖率，都不从外部来源抽取 ✔ |
| [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) | 3,343 | design-tokens、migrate-design-system 是生成与迁移令牌；image-to-code 是截图 → 代码，属于 16 文档的范围 ✔ |
| [hashgraph-online/awesome-codex-plugins](https://github.com/hashgraph-online/awesome-codex-plugins) | 1,709 | 5,119 个 SKILL.md 的插件目录，按关键词筛没有对题的 ✔ |
| [TheQtCompanyRnD/agent-skills](https://github.com/TheQtCompanyRnD/agent-skills) | 601 | `qt-figma-token-extraction` 是 Qt for Python 专用 ✔ |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 131,862 | 16 文档第 3 名，做界面；只有 taste-skill 和 taste-copywriting 两个技能，没有抽取 ✔ |
| [pascalorg/skills](https://github.com/pascalorg/skills) | 105 | `web-design` 是 100 KB 的设计参考，不是抽取 ✔ |
| [irenerachel/style-pack-skill](https://github.com/irenerachel/style-pack-skill) | 66 | 从参考图、剧照提取风格 DNA 做风格包，给文生图和视频用，不针对网页 ✔ |
| [Dragoon0x/stackmd](https://github.com/Dragoon0x/stackmd) | 87 | 见 §6 ✔ |
| [DTM-repo/skills](https://github.com/DTM-repo/skills) | 7 | 品牌蒸馏（命名、口号、标志），不是样式 ✔ |
| claude-code-templates 的 `screenshot-feature-extractor` | 同上 | 从产品截图提功能清单和任务列表，不是样式 ✔ |
| zjp1997720/zhijian-skills 的 `enterprise-clone-builder` | 796 | "企业数字分身"：企业画像和文风，与网页样式无关 ✔ |
| guataiba/isac-cli | 23 | 已归档 ✔ |
| 撞名：vanilla-extract、mini-css-extract-plugin、extract-text-webpack-plugin（3,982）、webpack 各 loader、rclone、replicate.com 的技能、token-optimizer、HanLP（36,555，NLP 库） | — | 名字里有 extract / css / token / skill，主题完全不同 ○ |

## 9. 难点与现实差异

1. **星数高不等于能直接用。** 第 1 名只面向自己的代码，第 2 名绑定了付费服务；真正"给个网址就出 CSS 文件、不注册不付费"的两个，一个排第 4，一个排第 11。
2. **"Skill"常常只是命令行的壳。** design-extract 的 SKILL.md 3 KB、extract-design-system 2 KB、dittu 2.6 KB，内容都是"跑这条命令，再把产物念给用户"。能力在 npm 包里，SKILL.md 只负责告诉 agent 什么时候跑哪条命令；评价这类技能，其实是在评价背后的包。
3. **"抽取"的产物口径不一。** 多数是 DESIGN.md 散文。SKILL.md 里明确列出 CSS 文件产物的只有 designlang（`variables.css`、`shadcn-theme.css`）、extract-design-system（`tokens.css`）、rico-skills（`variables.css`、`theme.css`）、webtrace（Tailwind v4 @theme），工具里还有 imprint 和 figma-console-mcp ✔。
4. **读计算样式必须有真浏览器，而依赖分四派**（结论 5）。Playwright、Puppeteer、`@playwright/mcp` 首次都要下载 Chromium；web-to-design-md 则明文禁止悄悄退回 Playwright 或 Chrome CLI，缺 `agent-browser` 就先装。
5. **榜内三个没有许可证**（#8、#9、#10）；表外的 brand-to-design-md-skill、get-web-design、distill-design 也没有。
6. **DESIGN.md 没有统一写法。** Stitch 的 9 节格式（extract-design-md、TerminalSkills、nathanonn 写明"the google-labs-code/design.md format"）、designlang 的 design-language.md、stackmd 的 STACK.md 各不相同；文件名也在 DESIGN.md、design.md、DESIGN.html 之间变。
7. **克隆类不产令牌文件。** 4.1 万星的 clone-website 只写"Observe before building"；想要令牌文件得看 clone-study、ui-reverse-engineering、webtrace 这些 30 星以下的仓库。

## 10. 中国特殊情况

- **要装的东西都走 npm。** designlang、extract-design-system、brandmd、agent-browser、`@playwright/mcp` 都是 `npx` / `npm install`，Playwright 和 Puppeteer 还要单独下载 Chromium；国内要用镜像。本机的 github-network-bypass 技能里记了 Playwright 走 npmmirror 的绕行方式 ✔（本机事实）。
- **Bright Data 是海外付费服务。** design-mirror 要注册账号、建 Unlocker zone、付费；国内访问其控制台需要代理（判断）。
- **中文技能不少，但都排在前 20 之外**：lsf-website-design（112，中文总入口）、get-web-design（79，中文）、clone 类里的 claude-skill-web-clone（1,158）、web-experience-cloner（71）、web-clone-prompt（24）✔。
- **抽取国内站点的两个现实问题（判断，未测）**：中文字体多为自托管或按需子集化，计算样式里的 `font-family` 不一定能对应到可下载的字体文件；大站普遍有反爬和懒加载，无头浏览器读到的首屏 DOM 可能不是最终状态——designlang 提供了 `--wait` 等待参数，webtrace 自带懒加载自动滚动，stitch 的网址模式两者都没写。

## 11. 对流行说法的更正

1. **"dembrandt 是最火的抽取 CSS 的 Skill"** ——它是命令行工具，目录里没有 SKILL.md；星数最高的相关 Skill 是 impeccable 的子流程。16 文档已把 dembrandt 放在"工具"里 ✔。
2. **"brightdata/skills 里有 design-mirror"** ——design-mirror 在 davila7/claude-code-templates 的 `web-data/` 目录下，只是依赖 Bright Data；brightdata/skills 自己的 9 个技能都是抓数据 ✔。
3. **"taste-skill 能拆站"** ——能拆站的是 senlindesign/taste-skill（597 星）；16 文档里的 Leonxlnx/taste-skill（131,862 星）不做抽取，两个仓库只是同名 ✔。
4. **"ScreenCoder 是截图转代码的 Skill"** ——它是 EMNLP 2026 的多代理系统，没有 SKILL.md ✔。
5. **16 文档的几个数字变了**：stitch-skills 18,403 → 18,606；dembrandt 4,321 → 4,342；design-md-chrome 3,278 → 3,283（三天内）✔。
6. **"抽取设计系统 = 得到一份 DESIGN.md"** ——至少还有三类产物：令牌文件（DTCG / CSS 变量 / Tailwind）、新的技能（hue、design-steal）、进 Figma 或 Penpot 的变量（designlang、pi）✔。

## 12. 未能核实的部分

- 没有安装、没有运行任何技能。抽取质量——颜色准不准、字体漏不漏、对单页应用和反爬站点的表现——全部未测 ?
- designlang 自称"No account, no API key"，主笔只读了 README 和 SKILL.md，没有查 npm 包的依赖 ?
- 大合集是按关键词筛的（claude-code-templates 934 个技能、awesome-codex-plugins 5,119 个、TerminalSkills 1,159 个），没有逐个读，可能漏掉名字里没有 extract / design / token 的技能 ?
- oh-my-design 的 90 个 SKILL.md 没有读 ?
- rico-skills、anydesign 的脚本细节没有读 ?
- "长尾 168 个、其中 114 个在 10 星以下"是按仓库描述的正则粗筛，不是逐个读 SKILL.md 的结果 ○。
- GitHub 代码搜索只覆盖默认分支、有频率限制；两轮 95 组查询之外的同义词（例如法语的"extraire"、俄语的 ключ）没有试 ?
- webtrace（0 星）、replica-suite（1 星）内容对题，但没有任何人验证过 ?

## 13. 用过的搜索词

全部查询原文在 [data/extract-css-skills](./data/extract-css-skills/README.md)，这里列类别和代表词。

| 类别 | 组数 | 代表查询 |
|---|---|---|
| 命名（技能会叫什么） | 16 | `extract css skill`、`style extraction skill`、`design extractor skill`、`design tokens extraction skill`、`website to design system skill` |
| 来源（从什么抽） | 18 | `screenshot to css skill`、`figma to css skill`、`html to tailwind skill`、`url to design tokens skill`、`website to DESIGN.md`、`clone website skill` |
| 中文 | 9 | `提取样式 skill`、`提取设计系统`、`网页转 DESIGN.md`、`复刻网页 skill`、`风格提取 skill` |
| 相邻 | 8 | `design system audit skill`、`style guide generator skill`、`screenshot to code skill` |
| README 里提 | 4 | `"extract css" skill in:readme` |
| 代码（文件名限定） | 12 | `filename:SKILL.md "extract css"`、`filename:SKILL.md getComputedStyle`、`filename:SKILL.md "design tokens" extract`、`filename:SKILL.md DESIGN.md url` |
| 第二轮同义词 | 28 | `design-extract`、`design-dna`、`brand to design md`、`web to design md skill`、`reverse engineer website design skill`、`提取设计系统`、`风格提取` |
| 网页搜索 | 若干 | WebSearch 工具，一次一条（并发会触发限流），结果没有落盘 |
| 清单与本机 | — | zhuyansen/awesome-claude-design-skills 的清单；本机已装技能的来源仓库（qdriven/skill-management、TerminalSkills/skills、JCodesMore/ai-website-cloner-template、zjp1997720/zhijian-skills、Varalix-Digitech-Solutions/clone-team、SkyNotSilent/true-web-clone） |
