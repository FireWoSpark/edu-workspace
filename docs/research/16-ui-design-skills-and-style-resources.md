# 16 · UI 设计：做界面的 Skill Top 10，以及风格、模板与理念的参考

> 调研日：2026-12-18。星数、fork 数、归档状态、许可证由主笔用 GitHub 仓库 API 逐一复核；技能内容来自主笔读的 SKILL.md 与 README；网站可达性由主笔本机抓取，被拦截的站点改用另一条抓取通道复读并单独标注。两个子代理分头检索，主笔复核后改了 12 处，另有 2 处复核一致（见 §8）。
> 证据标注：`✔` 主笔亲自读到（GitHub API、SKILL.md、README、页面标题与描述、页面正文、公开接口）；`○` 子代理读原文后转述，或仅见检索摘要，主笔未复核；`?` 未核实或没找到。
> 相关：[按问题看：算命、万能下载、热门领域与技能市场](./13-problem-first-usecases.md)（Skill / Plugin 市场在那里）· [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [调研脚本与子代理提示词](./playbook/README.md)

## 1. 结论先行

1. **做界面的 Skill 已经很集中。** 前四名都在 12.7 万星以上：Anthropic 官方合集里的 frontend-design（20.9 万星）、ui-ux-pro-max（16.5 万）、taste-skill（13.1 万）、impeccable（12.8 万）✔。2026 年这一类 Skill 的主打卖点几乎都是"去掉 AI 味"：hallmark 的仓库描述自称 "Anti-AI-slop design skill"，impeccable 自带 63 条检测规则，Anthropic 的技能里直接列了 5 条"AI 生成设计的典型特征" ✔。
2. **"有哪些风格"有三类现成答案。** 检索表（ui-ux-pro-max：80 种，本机已装的旧版有 79 种）；带样张的风格库（huashu-design：92 种，hallmark：50 个主题）；按品牌拆解的风格文件（awesome-design-md：134 份）✔。
3. **想补"风格名词"，中文资料够用。** 优设"设计风格"标签页首屏有 62 篇文章链接，其中《AI 时代 Vibe Design 必备的 10 种 UI 风格名词》《9 种设计师必知的设计风格》正对这个需求 ✔；huashu-design 的风格库每种都写了参考案例、视觉特征、适用场景和"还原度" ✔。
4. **想看"长什么样"，三个来源最直接。** hallmark 官网的 50 个主题页（每个配一张成品页图）、CARI 的 90 个"消费美学"类别（带示例图）、Mobbin 的 60 多万张真实产品截图 ✔。Land-book 和 Lapa Ninja 能按风格筛选，但本机脚本访问被拦 ✔。
5. **想"切一下就换一种风格"**：daisyUI 的 35 个内置主题最省事；tweakcn 和 shadcn/ui Themes 是组件库主题编辑器；Realtime Colors、Happy Hues 用来看配色 ✔。
6. **设计理念有免费的一手资料**：Laws of UX 30 条、principles.design 236 组案例 1,661 条原则、Material 3 与 Apple HIG 等大厂规范；国内有 Ant Design、TDesign、Semi Design、Arco Design ✔。
7. **两个落差。** 一是 Skill 里的"主题"多是"材料"或"品牌气质"，和教科书上的风格名词不是同一套分类 ✔；二是展示站普遍反爬或收费，awwwards、Dribbble、Behance、ui.cn 本机脚本都读不到内容 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| UI 设计 Skill | 仓库核心是一个或一组 SKILL.md，用途是界面的生成、审美判断、设计评审、配色 / 字体 / 设计 token。按"技能"排，不按"仓库"排 |
| 合集里的子技能 | 一个仓库装了很多技能时，只有与界面设计直接相关的子技能入榜，标"合集中的子技能"；同一仓库只占一行 |
| 排除 | 纯组件库（shadcn/ui）、设计工具（open-design、onlook）、MCP 服务器（Figma-Context-MCP）、与界面无关的技能（logo、文档排版、公众号排版） |
| 风格参考类仓库 | 主要价值是给出风格目录、样例或可调参数的仓库，单列一张榜（§5） |
| 网站 | 按"风格说明 / 风格展示 / 模板与可调样例 / 设计理念"四类给，每类主表最多 6 个，不强行排总榜 |
| 怎么排 | 仓库按 GitHub 星数；同时列 fork 数，用来识别星数异常。本篇两张榜的星 / fork 比在 5.7–17.4 之间，没有异常 |
| 方法 | 2 个子代理分头检索（GitHub 搜索 27 组以上）；主笔另跑 20 组搜索补漏，复核 47 个仓库的 API 数据、74 个网址。提示词原样保存在 [playbook/prompts](./playbook/prompts/) |

## 3. 做 UI 设计的 Agent Skill Top 10

| # | 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 许可证 | 做什么 | 风格清单 / 样张 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | [anthropics/skills](https://github.com/anthropics/skills) | 合集中的子技能 | 209,258 | 24,497 | 2026-12-17 | 仓库级未声明 | 先定设计方向与 token、对照需求自查、写完再评审 | 无风格表；列了 5 条"AI 味"特征当校准器 ✔ |
| 2 | [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | nextlevelbuilder/ui-ux-pro-max-skill | 独立仓库 | 165,198 | 17,315 | 2026-12-18 | MIT | 本地检索库，按产品类型给出风格、配色、字体和 UX 规则 | 有：80 种可检索风格 ✔ |
| 3 | [taste-skill](https://github.com/Leonxlnx/taste-skill) | Leonxlnx/taste-skill | 独立仓库 | 130,760 | 8,867 | 2026-12-18 | MIT | 给需求和素材，它选版式、写文案、在浏览器里检查成品 | 无固定风格表，按需求给参考图 ✔ |
| 4 | [impeccable](https://github.com/pbakaus/impeccable) | pbakaus/impeccable | 独立仓库 | 127,960 | 7,811 | 2026-12-18 | Apache-2.0 | 24 条设计指令，加评审、审计和 63 条"AI 味"检测规则 | 无风格图库，用 PRODUCT.md 记住项目定位 ✔ |
| 5 | [frontend-ui-engineering](https://github.com/addyosmani/agent-skills/blob/main/skills/frontend-ui-engineering/SKILL.md) | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 合集中的子技能 | 125,565 | 13,096 | 2026-12-03 | MIT | 生产级 UI 工程规范：可访问、响应式、遵守设计系统 | 无 ✔ |
| 6 | [hallmark](https://github.com/Nutlope/hallmark) | Nutlope/hallmark | 独立仓库 | 71,207 | 4,088 | 2026-11-11 | MIT | 从 50 个主题里"发" 3 个，按页面要完成的动作排版，在真实浏览器里检查 | 有：50 个主题，每个配一张成品页图 ✔ |
| 7 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | emilkowalski/skills | 独立仓库（23 个技能） | 66,512 | 4,040 | 2026-12-17 | MIT | 动效与界面设计工程：animate、choreograph、gestures、learn-taste、ui-research 等 | 无风格库 ✔ |
| 8 | [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 合集中的子技能 | 36,077 | 3,166 | 2026-12-11 | 仓库级未声明 | 按 Web Interface Guidelines 审查 UI 代码（只审查，不生成） | 无 ✔ |
| 9 | [huashu-design](https://github.com/alchaincyf/huashu-design) | alchaincyf/huashu-design | 独立仓库 | 32,504 | 3,373 | 2026-12-10 | MIT | 一句话出可交付设计：网页、App 原型、可编辑 PPT、信息图、小红书图文、动画 | 有：92 种风格，每种配样张和源码 ✔ |
| 10 | [stitch-skills](https://github.com/google-labs-code/stitch-skills) | google-labs-code/stitch-skills | 独立仓库（16 个技能） | 18,403 | 1,806 | 2026-12-16 | Apache-2.0 | Google Stitch 的技能库：generate-design、code-to-design、manage-design-system 等 | 无本地风格库 ✔ |

**主笔读原文补充的几点**

- **第 1 名 frontend-design（SKILL.md 9,390 字节）。** 五个小节：从内容主题出发、设计原则、"计划—对照需求—构建—评审"的流程、克制与自我评审、设计里的文字。它不给风格表，而是给校准器（原文见 §4.4）。同一个仓库里与界面相关的还有 theme-factory（10 套预设主题，附 `theme-showcase.pdf`）、canvas-design、brand-guidelines、web-artifacts-builder ✔。
- **第 2 名 ui-ux-pro-max。** README 写明 80 种可检索风格（51 种 active）、194 套配色、74 组字体搭配、141 条 UX 规则，并支持 22 个技术栈的实现指南 ✔。官网 [uupm.cc](https://www.uupm.cc/) 本机可开 ✔。你本机装的是较早的版本，差别见 §4.3。
- **第 3 名 taste-skill。** README 原文："Give it a brief and your assets. It picks a layout, writes the copy and checks the result in a browser." 安装命令 `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend`；README 有简体中文版 ✔。姊妹仓库 taste-skill-classics（85 星）收了早期风格 soft、minimalist、brutalist、gpt-taste、Stitch ✔（仓库描述）。官网 [tasteskill.dev](https://tasteskill.dev) 本机可开 ✔。
- **第 4 名 impeccable。** 安装 `npx impeccable install`，不需要账号。`/impeccable init` 生成 `PRODUCT.md`，之后的每条命令都读它。命令是"动词加对象"，例如 `/impeccable critique the pricing cards`、`/impeccable quieter the landing page`。"AI 味"检测是 63 条确定性规则，不用 LLM、不用 API key ✔。README 一行列出的适配工具有十几个，包括 Claude Code、Codex CLI、GitHub Copilot、Devin、Gemini CLI、OpenCode、Kiro、Trae、Hermes Agent ✔。
- **第 5 名 frontend-ui-engineering。** SKILL.md 开头写目标是"像 top company 里懂设计的工程师做的，而不是 AI 生成的" ✔。合集 `skills/` 下有 26 个技能目录，其余多是工程流程类 ✔。
- **第 6 名 hallmark。** README 自述 "Made by Together AI"。每个主题是一种"材料"（纸、字体、颜色、表面、组件、纹理），附一张成品页图片；4 种体裁：atmospheric、editorial、modern-minimal、playful；自带 755 张开放授权的照片；`/hallmark redesign` 重建页面，`/hallmark audit` 只报告 ✔。
- **第 9 名 huashu-design。** 作者是花叔（指南站描述）✔。流程是先出六张缩略图，再挑三版做成真稿；2026-05-14 起改为 MIT，个人和商用都免费 ✔。安装 `npx skills add alchaincyf/huashu-design`；中文指南站 [huasheng.ai](https://www.huasheng.ai/skills/huashu-design/) 本机可开 ✔。
- **第 10 名 stitch-skills。** 必须先配置 Stitch MCP 服务器和 API key 才能用 ✔；Stitch 官网本机访问超时 ✔。`plugins/` 下三个插件（stitch-build、stitch-design、stitch-utilities）共 16 个 SKILL.md ✔。

**落榜但值得知道，以及"不是 Skill"的**

| 仓库 | Stars | forks | 为什么在这里 |
|---|---|---|---|
| [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) | 17,758 | 1,460 | 第 11 名；子代理称是 Figma MCP 里做设计的技能 ○ |
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | 11,611 | 764 | 给 coding agent 过滤"通用 AI 生成感"的规则，不是生成型技能 ✔（仓库描述） |
| [dickwu/apple-design-skill](https://github.com/dickwu/apple-design-skill) | 8,780 | 656 | 基于 Apple HIG 的跨平台界面审查器 ✔（仓库描述） |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | 4,714 | 282 | 探索不同方向、并排比较、对照真实截图 refine；主笔补搜发现 ✔（仓库描述） |
| [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | 3,742 | 478 | 从调研到设计系统的全流程合集 ✔（仓库描述） |
| [s0xDk/refactoring-ui-skill](https://github.com/s0xDk/refactoring-ui-skill) | 728 | 70 | 把《Refactoring UI》书里的规则做成技能 ✔（仓库描述） |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 130,939 | 11,111 | 组件库，按口径排除 |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 112,684 | 12,639 | 设计工具，不是 Skill |
| [onlook-dev/onlook](https://github.com/onlook-dev/onlook) | 28,379 | 2,239 | 设计工具，不是 Skill |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 34,720 | 2,618 | 做网页幻灯片，不算界面设计 |
| [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | 12,404 | 597 | 子代理称它是技能注册站，真正的技能在 ibelick/skills（3,483 星）○ |
| [tw93/Kami](https://github.com/tw93/Kami) | 12,860 | 598 | 文档排版与导出，不算界面设计 |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 9,584 | 728 | logo 设计，不算界面设计 |
| [GLips/Figma-Context-MCP](https://github.com/GLips/Figma-Context-MCP) | 16,458 | 1,315 | MCP 服务器，不是 Skill |

另有一个专门收录设计技能的目录站 [designskills.xyz](https://designskills.xyz/)，站点描述称收录 119 个由设计师编写的技能 ✔；目录仓库 [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills)（4,102 星）列了 67 个 DESIGN.md 和 SKILL.md 设计技能文件 ✔（仓库描述）。

## 4. 三个自带风格库的 Skill，名单原样摘录

### 4.1 hallmark：50 个主题

`skills/hallmark/references/themes/` 下 50 个主题各一份说明、一张图片 ✔。名称：

`almanac` `arcade` `atelier` `bloom` `blueprint` `broadside` `brutal` `carnival` `cobalt` `console` `coral` `darkroom` `dose` `dusk` `editorial` `formwork` `furrow` `garden` `grid` `halftone` `hedgerow` `hum` `ink` `kiln` `loom` `lumen` `manifesto` `midnight` `newsprint` `overprint` `pasteup` `piste` `refract` `ribbon` `rim` `riso` `solstice` `specimen` `spore` `sport` `squeeze` `sticker` `studio` `terminal` `terrazzo` `ultraviolet` `vantage` `vellum` `wayfind` `werkstatt`

这些名字不是风格术语，是"材料"的名字。README 展示的例子：Dusk（银行对账产品 Closewise）、Cobalt（webhook API Relay）、Studio（身份设计工作室 Field Office）、Atelier（香水工坊 Maison Orla）✔。官网每个主题有一页：`https://www.usehallmark.com/themes/<主题名>/` ✔（README 链接；主笔抽验了 `dusk` 一页，返回 200，页面本身就是用该主题做的演示站）。

### 4.2 huashu-design：92 种风格

文件 `references/design-styles.md`，开头一行写明构成：网页 20 + PPT 20 + 信息图 20 + App 12 + 中文与东亚 12 + 小红书 8，每种都有样张 ✔。每种风格是固定格式的七项：名称（中英）、参考案例、适配场景、视觉 DNA（配色、字体、布局）、HTML 实现、字体、样张路径；并标"大胆 / 中性 / 安静"和"还原度" ✔。主笔读了前 6 条网页风格和前 5 条中文与东亚风格：

| 风格 | 派别 · 还原度 | 参考案例 | 视觉特征（摘） |
|---|---|---|---|
| 媒体级粗野主义 Editorial Brutalism | 大胆 · 98% | Bloomberg Businessweek | 纯黑纯白加超链接蓝，Helvetica 巨号标题压小正文 |
| 新粗野主义撞色信息流 Neo-Brutalism | 大胆 · 95% | The Verge 2022 改版 | 3px 粗黑描边、硬投影、高饱和撞色卡片 |
| 孟菲斯复古拼贴最大化 Memphis Maximalism | 大胆 · 72% | Gucci Vault 概念店 | 复古撞色块、错位叠放、装饰字体 |
| 糖果色凸起立体按钮游戏化 Friendly Geometric Candy | 大胆 · 85% | Duolingo | 糖果色、超粗圆体、底部硬阴影的凸起按钮 |
| 纯 CSS 几何插画 Pure-CSS Art | 大胆 · 80% | Lynn Fisher | 零素材，几何形随断点重组 |
| 巨型字黑白高对比时装大字报 Bold Big-Type Editorial | 大胆 · 88% | Jacquemus 官网 | 黑白加一个点缀色，标题占满整屏 |
| 吕敬人书籍设计 Lü Jingren Bookcraft | 安静 · 85% | 吕敬人书籍设计 | 暖纸色、版心呼吸、朱砂红只用一处 |
| 宋刻本版式 Song Block-Print Leaf | 安静 · 80% | 宋代雕版刻本 | 版框、界栏、鱼尾，竖排 |
| 民国书衣 Republic-Era Book Jacket | 中性 · 70% | 陶元庆为鲁迅设计的书封 | 低饱和纸色、白色题签条、细双线边框 |
| 上海摩登装饰艺术 Shanghai Moderne Deco | 大胆 · 78% | 月份牌、1930–40 年代上海 | 墨绿加金色，放射扇形与阶梯塔形 |
| 中文实验字体海报 Experimental Hanzi Poster | 大胆 · 85% | 当代华人平面设计师的海报 | 以汉字结构做版面 |

"还原度"是这个技能自己给的估计：用 HTML 和 CSS 能把这种风格还原到什么程度。网页部分剩下的 14 种、PPT、信息图、App、小红书各部分主笔没有读。

### 4.3 ui-ux-pro-max：80 种可检索风格（本机旧版 79 种）

上游 README 写 80 种可检索风格（51 种 active），分 43 个通用视觉类别、2 个移动端专属、4 个官方平台设计系统、1 个平台材质、1 个分析类 ✔。

你本机装的版本在 `~/.zcode/skills/ui-ux-pro-max/`，`data/styles.csv` 共 88 行：79 种可检索，其中 50 种 active、29 种 supplemental、9 种 deprecated ✔（`catalog-summary.json` 标注的核对日期是 2026-08-13）。每行 29 列，包括关键词、主色 / 辅色、动效、适合与不适合的场景、年代来源、AI 提示词关键词、CSS 关键词、实现清单、设计系统变量 ✔。查法（SKILL.md 原文）：`python3 scripts/search.py "关键词" --domain style` ✔。

两点提醒：

- **它是文字说明，不是图库。** 能查特征和实现要点，看不到示例图。
- **内容是编制出来的，不是学术出处。** `data-provenance.json` 里来源类型标的是 `derived`，带置信度分数。主笔核对了表头、条目名和数量，没有逐条核对每种风格的描述是否准确。

### 4.4 反向参考：Anthropic 列的 5 条"AI 味"

frontend-design 的 SKILL.md 第 38–43 行原文，主笔译述 ✔：

1. 暖奶油色背景（约 #F4F1EA）配高对比衬线大标题，加陶土色或暖黏土色强调（约 #D97757）。原文特意说明这是 Anthropic 自己的交互用色，所以在用户需求里出现就像是"记号"。
2. 近黑背景配单一的亮酸性绿或朱红强调色。
3. 报纸式版面：细线、零圆角、密排的分栏。
4. "SaaS 卡片套装"：内容切成一样的圆角卡片，所有东西一个圆角，每张卡片下同样的浅灰阴影，拿渐变当装饰。
5. 不论主题都会出现的模板饰件：每个标题上方全大写、字距拉开的眉标；用中点连接的元信息（'A · B · C'）；带空格破折号的 'WORD — fragment' 标签；用 #0B0B0B、#111 代替纯黑；小数据标签用等宽字体。

这份清单的价值在于反面：它是 2026 年"一眼看出是 AI 做的"的五种套路，挑风格时可以拿来对照。

## 5. 风格参考类仓库 Top 10

| # | 仓库 | Stars | forks | 最后推送 | 许可证 | 有什么 |
|---|---|---|---|---|---|---|
| 1 | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 142,289 | 15,364 | 2026-12-11 | MIT | 134 份按真实网站拆解的 DESIGN.md，README 分 11 类，每个附一句风格描述 ✔ |
| 2 | [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | 30,079 | 2,376 | 2026-12-10 | Apache-2.0 | DESIGN.md 格式规范：机器可读的设计 token 加人可读的设计理由 ✔ |
| 3 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | 4,962 | 580 | 2026-12-14 | MIT | 15 种动效设计风格，每种有短片、提示词、源码 ✔（仓库描述） |
| 4 | [VoltAgent/awesome-claude-design](https://github.com/VoltAgent/awesome-claude-design) | 4,883 | 529 | 2026-06-20 | MIT | 68 套设计系统灵感，DESIGN.md 格式 ✔（仓库描述） |
| 5 | [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 4,102 | 385 | 2026-06-28 | MIT | 67 个 DESIGN.md 和 SKILL.md 设计技能文件的目录 ✔（仓库描述） |
| 6 | [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) | 3,329 | 325 | 2026-11-18 | MIT | 设计系统技能：DTCG token、WCAG 2.2、2,144 套设计系统 ✔（仓库描述） |
| 7 | [feimacode/open-design-agent-kit](https://github.com/feimacode/open-design-agent-kit) | 1,272 | 140 | 2026-12-18 | MIT | 在 coding agent 里做海报、社交配图、幻灯片、落地页 ✔（仓库描述） |
| 8 | [AnxForever/stylekit](https://github.com/AnxForever/stylekit) | 1,027 | 61 | 2026-12-18 | MIT | 中文站 StyleKit 的源码：154 种网页与 UI 风格，带配色、组件代码和提示词 ✔（站点描述） |
| 9 | [guanmo-ai/design-style](https://github.com/guanmo-ai/design-style) | 729 | 54 | 2026-11-30 | 未声明 | "每天一个设计风格"：动效短片、风格图、制作指南 ✔（仓库描述） |
| 10 | [Ilm-Alan/frontend-design](https://github.com/Ilm-Alan/frontend-design) | 239 | 42 | 2026-09-26 | MIT | 8 个"美学锚点"，各把配色、字体、质感锁定到具体 CSS token ✔（仓库描述） |

**DESIGN.md 是什么。** 一个 Markdown 文件，写明项目该长什么样（颜色、字体、间距、质感、规则），放进项目根目录，coding agent 读了就按它出界面。awesome-design-md 的用法原文："Copy a DESIGN.md into your project, tell your AI agent 'build me a page that looks like this'" ✔。它的条目是按品牌组织的，每条有一句风格描述，例如 Anthropic 是"暖象牙色纸面、无衬线引子接衬线正文、燕麦色胶囊按钮"，Character.AI 是"安静的锌灰色外壳、单个近黑色胶囊按钮"，DeepSeek 是"淡蓝天空里的玻璃提示框、细体 Montserrat 标题" ✔（README，主笔译述）。11 个分类是：AI 与 LLM 平台、开发者工具与 IDE、后端 / 数据库 / DevOps、效率与 SaaS、设计与创意工具、金融与加密、电商与零售、媒体与消费科技、企业与咨询、汽车、怀旧网页（Retro Web）✔。

更小的同类仓库：zeke/swiss-design-skill（170 星，瑞士国际主义单风格系统）、Leonxlnx/taste-skill-classics（85 星）、patrickkrebs/theme-factory-addon（25 星，给 theme-factory 加 100 套主题、14 类）、nicohodt/claude-code-ui-ux-skill（23 星，84 种风格、192 套配色）、wssfk12138/untemplated-ui（17 星，148 种离线风格，中文仓库）✔（均为仓库描述）。另有两个"从现有网站提取设计系统"的工具：dembrandt/dembrandt（4,321 星）、bergside/design-md-chrome（3,278 星，浏览器扩展）✔（仓库描述）。

## 6. 网站：风格说明、展示、模板、理念

### 6.1 风格说明：有哪些风格，各是什么

| 名称 | 有什么 | 免费 / 付费 | 本机可达性 | 标注 |
|---|---|---|---|---|
| [优设 · 设计风格标签页](https://www.uisdc.com/tag/%E8%AE%BE%E8%AE%A1%E9%A3%8E%E6%A0%BC) | 中文风格文章，首屏 62 篇文章链接 | 免费 | 200 | ✔ |
| [CARI 消费美学研究所](https://cari.institute/) | 90 个"消费美学"类别，标年代，每个带示例图；另有术语表、文章、项目史 | 接受捐款 ○ | 200 | ✔ |
| [StyleKit](https://stylekit.top/) | 预览 154 种网页与 UI 风格，复制配色、组件代码和 AI 提示词 | 开源 | 200 | ✔（只读了站点描述） |
| [huashu-design 风格库](https://github.com/alchaincyf/huashu-design/blob/master/references/design-styles.md) | 92 种，每种七项说明加样张（§4.2） | 免费（MIT） | GitHub 可开 | ✔ |
| [Web Design Museum](https://www.webdesignmuseum.org/) | 1990 年代到 2000 年代的网页截图，有 Y2K 美学展 | 免费 ○ | 脚本 403 | ○ |
| [Aesthetics Wiki](https://aesthetics.fandom.com/) | 美学词条库 | ? | 本机超时 | ? |

优设标签页上主笔核对了网址的几篇：

- [AI 时代 Vibe Design 必备的 10 种 UI 风格名词](https://www.uisdc.com/group/685022.html)
- [一看就懂！9 种设计师必知的设计风格，排版配色都有参考](https://www.uisdc.com/group/689249.html)
- [一张图，带你看遍所有重要的设计运动和设计风格时间线](https://www.uisdc.com/talk/121207628078.html)
- [用 4 个章节，帮你快速了解 2025 流行的新粗野主义设计](https://www.uisdc.com/neo-brutalism)
- [为什么 AI 时代的设计趋势，正在回归千禧年审美](https://www.uisdc.com/y2k-ai-design)
- [BentoUI Style！苹果发布会便当风格设计精选合集](https://www.uisdc.com/group/544232.html)

六篇主笔都确认返回 200 ✔。第二篇的页面描述写明 9 种是：瑞士风格、包豪斯、极简主义、孟菲斯、波普艺术、装饰艺术、千禧未来感、新粗野主义、玻璃拟态 ✔；第一篇的描述说从 Editorial Design、Swiss Style 讲起 ✔。

CARI 的 90 这个数来自它的公开接口 `/api/aesthetics`（`totalElements: 90`，主笔分 5 页取齐）✔；年代标签覆盖 1970 年代到 2010 年代，另有少量标为 Timeless（主笔取到的后 70 条里：1990s 19 条、1980s 14 条、2000s 14 条、2010s 11 条、1970s 8 条、Timeless 4 条）✔。它讲的是消费美学整体，不限于界面。

### 6.2 风格展示：看不同风格长什么样

| 名称 | 有什么 | 免费 / 付费 | 本机可达性 | 标注 |
|---|---|---|---|---|
| [Mobbin](https://mobbin.com/) | 60 多万张可检索的真实 App 与网页截图 | 免费限量，Pro 付费 ○ | 200 | ✔ |
| [Land-book](https://land-book.com/) | 10,741 个网站，可按 25 个风格标签筛选 | 基础免费，Pro 每月 6 美元起 | 脚本 403，另一通道可读 | ✔ |
| [Lapa Ninja](https://www.lapa.ninja/) | 7,500 多个落地页、15,000 多张截图、37,121 个区块，带风格标签 | 浏览免费，模板 29–129 美元 | 脚本 403，另一通道可读 | ✔ |
| [Hallmark 主题页](https://www.usehallmark.com/) | 50 个主题，各配一张成品页图 | 免费 | 200 | ✔（首页和 `dusk` 主题页） |
| [BentoGrids](https://bentogrids.com/) | Bento 网格案例，页面内嵌数据 286 条（界面类 204、平面类 82） | ? | 200 | ✔ |
| [Curated](https://www.curated.design/) | 真实上线的网站，可按风格和行业筛选后直接访问原站 | 2,946 个网站，按风格筛选需 Pro 每月 9 美元 ○ | 200 | ✔（描述） |

同类但本机读不到内容或只读到标题的：[Siteinspire](https://www.siteinspire.com/)（429，子代理称有 Minimal 862 个、Typographic 2,108 个 ○）、[Saasframe](https://www.saasframe.io/)（429）、[Awwwards](https://www.awwwards.com/)（403）、[Dribbble](https://dribbble.com/)（202，反爬）、[Behance](https://www.behance.net/)（超时）、[UI 中国](https://www.ui.cn/)（403）✔。

只读到标题和描述、可直连的：[Dark Design](https://www.dark.design/)（暗色网站精选）、[Httpster](https://www.httpster.net/)（创意网页设计）、[Best Website Gallery](https://bestwebsite.gallery/)、[godly.website](https://godly.website/)（现在显示为 Recent，设计灵感信息流）、[Typewolf](https://www.typewolf.com/)（字体在真实网站里的用法和搭配）、[站酷 ZCOOL](https://www.zcool.com.cn/)（中文作品平台）、[花瓣](https://huaban.com/)（中文灵感图库）✔。

Land-book 的 25 个风格标签（另一通道读到的原文）：3D、Animation、Apple Style、Background Image、Background Video、Big Footer、Big Type、Big Type in Footer、Black & White、Bottom Navigation、Bright Colors、Brutalism、Cards、Dark Colors、Flat Design、Fun、Gradient、Illustration、Light Colors、Parallax、Pastel Colors、Pattern、People、Stripe Style、Visible Borders ✔。Lapa Ninja 的风格标签及数量：Creative 5,045、Minimal 3,061、Illustration 1,501、Typography 719、Gradient 469、3D Websites 178、Isometric 146、Retro Style 105、Bento Grid 75、Pattern 67 ✔。

### 6.3 模板与可调样例：切一下就换一种风格

| 名称 | 有什么 | 免费 / 付费 | 本机可达性 | 标注 |
|---|---|---|---|---|
| [daisyUI](https://daisyui.com/) | Tailwind 组件库，35 个内置主题，官方站在导航栏一键切换 | 免费开源（43,220 星） | 200 | ✔ |
| [tweakcn](https://tweakcn.com/) | shadcn/ui 主题的可视化编辑器 | ? | 200 | ✔（标题和描述） |
| [shadcn/ui Themes](https://ui.shadcn.com/themes) | 选组件库、图标、基色、主题、字体，生成自己的版本 | ? | 200 | ✔（标题和描述） |
| [Realtime Colors](https://www.realtimecolors.com/) | 在一个模拟真实站点的页面上实时换颜色和字体 | 免费 ○ | 200 | ✔ |
| [Happy Hues](https://www.happyhues.co/) | 点不同调色板，整站配色随之变化，看颜色的用法 | ? | 200 | ✔ |
| [Anthropic theme-factory](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | 10 套预设主题加一本样张 PDF | 免费 | GitHub 可开 | ✔ |

daisyUI 的 35 个主题（仓库里的 35 个主题文件，主笔数）：`abyss` `acid` `aqua` `autumn` `black` `bumblebee` `business` `caramellatte` `cmyk` `coffee` `corporate` `cupcake` `cyberpunk` `dark` `dim` `dracula` `emerald` `fantasy` `forest` `garden` `halloween` `lemonade` `light` `lofi` `luxury` `night` `nord` `pastel` `retro` `silk` `sunset` `synthwave` `valentine` `winter` `wireframe` ✔。theme-factory 的 10 套：arctic-frost、botanical-garden、desert-rose、forest-canopy、golden-hour、midnight-galaxy、modern-minimalist、ocean-depths、sunset-boulevard、tech-innovation ✔。

单点生成器，本机都可直连：[neobrutalism.dev](https://neobrutalism.dev/)（64 个新粗野主义组件，基于 shadcn/ui）、[neumorphism.io](https://neumorphism.io/)（新拟态阴影）、[CSS Gradient](https://cssgradient.io/)（渐变）、[uicolors.app](https://uicolors.app/)（Tailwind 色板）、[Shadow Palette Generator](https://www.joshwcomeau.com/shadow-palette/)（阴影）✔。

### 6.4 设计理念：原则、规范、课程

| 名称 | 有什么 | 本机可达性 | 标注 |
|---|---|---|---|
| [Laws of UX](https://lawsofux.com/) | 30 条设计法则（菲茨定律、希克定律、峰终定律等），每条一页解释。页面没标数字，是逐条数出来的 | 200（一次超时后重试成功） | ✔ |
| [principles.design](https://principles.design/) | 236 组真实公司的设计原则案例，共 1,661 条 | 200 | ✔ |
| [Material Design 3](https://m3.material.io/)、[Apple HIG](https://developer.apple.com/design/human-interface-guidelines)、[Fluent 2](https://fluent2.microsoft.design/)、[IBM Carbon](https://carbondesignsystem.com/) | 大厂设计体系规范 | 200 | ✔ |
| [Ant Design](https://ant.design/)、[TDesign](https://tdesign.tencent.com/)、[Semi Design](https://semi.design/)、[Arco Design](https://arco.design/) | 国内四套开源设计体系，中文文档；Semi 由抖音前端与 UED 团队维护 | 200 | ✔ |
| [NN/g 文章库](https://www.nngroup.com/articles/)、[IxDF](https://www.interaction-design.org/)、[Smashing Magazine](https://www.smashingmagazine.com/) | 研究型文章、课程（IxDF 自称 43 门）、长期更新的网页设计杂志 | 200 | ✔ |
| [Design Better](https://designbetter.com/) | 电子书与播客；原域名 designbetter.co 是 301 跳转，新域名本机超时 | 超时 | ○（子代理称 9 本电子书、会员每月 6 美元） |
| [Refactoring UI](https://www.refactoringui.com/) | 设计入门书 | 本机超时 | ?（子代理称书 99 美元、完整包 149 美元） |

设计体系样例库，只读到描述：[Adele](https://adele.uxpin.com/)（"经过分析的设计系统与模式库"）、[Design Systems Repo](https://designsystemsrepo.com/)、[designsystems.surf](https://designsystems.surf/) ✔。中文综合：[优设导航](https://hao.uisdc.com/)、[人人都是产品经理](https://www.woshipm.com/) ✔。

### 6.5 风格名词表（原样摘录，供查词）

| 来源 | 风格名称 | 标注 |
|---|---|---|
| 优设文章标题与页面描述 | 新粗野主义、粗野主义、玻璃拟物化、粘土拟物化、BentoUI、千禧年审美、Linear 设计风格、City 设计风、Liquid Glass；另一篇列的 9 种：瑞士风格、包豪斯、极简主义、孟菲斯、波普艺术、装饰艺术、千禧未来感、新粗野主义、玻璃拟态 | ✔ |
| huashu-design 网页风格（前 6 条） | Editorial Brutalism、Neo-Brutalism、Memphis Maximalism、Friendly Geometric Candy、Pure-CSS Art、Bold Big-Type Editorial | ✔ |
| huashu-design 中文与东亚（前 5 条） | 吕敬人书籍设计、宋刻本版式、民国书衣、上海摩登装饰艺术、中文实验字体海报 | ✔ |
| hallmark 50 主题 | almanac、arcade、atelier、bloom、blueprint、broadside、brutal、carnival、cobalt、console、coral、darkroom、dose、dusk、editorial、formwork、furrow、garden、grid、halftone、hedgerow、hum、ink、kiln、loom、lumen、manifesto、midnight、newsprint、overprint、pasteup、piste、refract、ribbon、rim、riso、solstice、specimen、spore、sport、squeeze、sticker、studio、terminal、terrazzo、ultraviolet、vantage、vellum、wayfind、werkstatt | ✔ |
| CARI 90 个类别 | Acidgrafix、Airbrush Surrealism、Austurbane、Blob World、Boho-Chic、Bubblegum Bling、Cassette Futurism、Contempo Eclectic、Corporate Cyberspace、Corporate Grunge、Corporate Hippie、Corporate Memphis、Corporate Scene、Corporate Synthwave、Corporate Vaporwave、Curly Girly、Cyberbougie、Cyberdelia、Deco-Luxe、Decoplex、Diner Kitsch、Disco Deco、Dollar Store Vernacular、Early Cyber、Eco-Beige、Electroclash、Factory Pomo、Festival Marketplace、Four Colors、Frasurbane、Frutiger Aero、Gay Nineties Revival、Gen X Soft Club、Gen-X Home、Genericana、Global Village Coffeehouse、Googie Kitsch、Graffiti Pop、Groovival、Hexatron、Hipness Purgatory、Indie Sleaze、Indiecraft、Industrial Americana、Industrial Gothic、Internet Awesomesauce、Jumbled Font、Laser Grid、Live Laugh Love、McBling、Memphis Jr.、Memphis-Milano、Metalheart、Mid Century Medieval、Millennium Disco、Mission School、Neo-Vectorheart、Neo-Y2K、Neoclassical Pomo、Neon Ooze、New Wave Tropical、Nouveau Organic、Nu-Brutalism、Pacific Punk Wave、Paperback Chic、Pastel Southwestern、Pixelscape、Polychrome、Pomo Faux Ruins、Preschool Pop、Pulp Fantasy、Rad Dog / Neon Surf、Radical Surrealism、Renaissance Revival、Silicon Dreams、Soft Colonial Wanderlust、Sportsbrut、Superflat Pop、Supergraphic Ultramodern、Themed Spaces、Ultramodern Revival、Urban Grunge、Utopian Scholastic、Vector Minimalism、Vectorheart、Wacky Pomo、Whimsicraft、Whimsigothic、Y2K Aesthetic、Zen-X | ✔ |
| Land-book 风格标签 | 见 §6.2，25 个 | ✔ |
| Lapa Ninja 风格标签 | 3D Websites、Creative、Minimal、Illustration、Typography、Gradient、Isometric、Retro Style、Bento Grid、Pattern | ✔ |
| daisyUI 35 个主题 | 见 §6.3 | ✔ |
| 本机 ui-ux-pro-max（旧版 88 行） | 类型分布：通用 48、落地页 8、BI 与分析 10、移动端 17、平台与系统 4、平台材质 1。代表条目：Minimalism & Swiss Style、Bauhaus (包豪斯)、Memphis Design、Editorial Grid / Magazine、Neumorphism、Glassmorphism、Claymorphism、Bento Box Grid、Y2K Aesthetic、Vaporwave、Cyberpunk UI、Pixel Art、AI-Native UI、Liquid Glass、Fluent 2 | ✔ |

## 7. 给"不了解风格"的人的一条路径（判断）

以下四步是主笔的判断，不是事实；每一步靠的是上面哪一节写在括号里。

1. **先建词汇。** 读优设那两篇"风格名词"和"9 种设计风格"（§6.1），再过一遍 huashu-design 风格库的网页 20 种（§4.2）。目标是看到页面能说出名字。
2. **再看图，攒三个自己喜欢的。** hallmark 50 个主题页（§4.1）、CARI（§6.1）、Mobbin 和 Land-book 按风格筛（§6.2）。记下名字，以后提需求直接用这个词。
3. **然后上手一个带风格库的 Skill。** 要中文说明和样张，选 huashu-design；要英文体系和可检索表，选 ui-ux-pro-max（本机已装）或 hallmark；想"照某品牌的气质做"，用 awesome-design-md 的 DESIGN.md（§5）。无论用哪个，拿 §4.4 的五条对照一下成品。
4. **最后补理念。** Laws of UX（§6.4）讲为什么；对应平台看 Material 3 或 Apple HIG；做 B 端看 Ant Design 或 TDesign。

## 8. 对子代理报告的更正

| 子代理的报告 | 复核结果 |
|---|---|
| 风格参考类子榜第一名是 plugin87/ux-ui-agent-skills（3,329 星） | **漏了 VoltAgent/awesome-design-md（142,289 星）和 google-labs-code/design.md（30,079 星）。** 主笔补搜"DESIGN.md"这个词才发现。这类仓库不叫 skill，按"skill"搜不到（推断）。§5 的 10 行里有 7 行是主笔补搜到的 → §5 |
| huashu-design 的所有者写作 `alchestcyf` | 按这个拼写仓库 API 取不到（404）；正确的是 `alchaincyf/huashu-design`，README 里的安装命令可证 → §3 |
| stitch-skills 有"11 个"技能 | 仓库里共 16 个 SKILL.md（主笔数） → §3 |
| "社区公认反 AI 味四强" | 只来自搜索摘要，没有可靠依据，已删 |
| 搜索摘要里的星数（hallmark 30.5K、impeccable 10K） | 与 API 精确值相差一个量级，一律以 API 为准 |
| 落榜表里没有 anti-slop、oil-ui、frontend-slides | 主笔补搜发现并补入 → §3 |
| ui-ux-pro-max"80 种风格（51 激活）" | 与 README 一致 ✔；补充：本机装的是 79 种（50 激活）的旧版 → §4.3 |
| 优设设计风格标签页"114 篇文章" | 主笔在首屏数到 62 篇文章链接，114 未能复核 → §6.1 |
| BentoGrids"300 多组" | 页面内嵌数据 286 条（主笔数） → §6.2 |
| CARI"1970 年代至今" | 接口里的年代标签到 2010 年代为止；条目数是 90 → §6.1 |
| "godly.website 已 301 跳转到 recent.design" | 主笔访问原网址直接返回 200，标题是 "Recent — Design Inspiration"。结论一致：这个站已改名为 Recent |
| "components.gallery 域名已失效" | 主笔这边是连接失败（状态码 000），不能区分"失效"和"本机连不上"，已改写 |
| Web Design Museum"数千张截图、Y2K 展 1996–2005" | 主笔两条通道都是 403，没能读到。保留为 ○ |
| Land-book 10,741 个、Pro 6 美元起；Lapa Ninja 7,500 多个、37,121 个区块、模板 29–129 美元；Laws of UX 30 条；Mobbin 60 多万张；principles.design 236 组 | 主笔复读，全部一致 ✔ |

子代理的星数、fork 数、推送日期、许可证共 30 个仓库，与主笔复核对得上（同日内星数相差 2–7 星）。

## 9. 难点与现实差异

1. **"风格"没有统一的分类体系。** 同一份名单里混着四种切法：按年代（CARI：Y2K、Frutiger Aero）；按视觉手法（新粗野主义、玻璃拟态）；按"材料"（hallmark 的 50 个名字）；按品牌（awesome-design-md 的 134 家）。查到一个名字，不等于在另一处能查到 ✔。
2. **清单是文字，图在别处。** 只有 hallmark 和 huashu-design 自带样张；ui-ux-pro-max、awesome-design-md 是纯文字。想"看展示"要另去展示站 ✔。
3. **星数最高的不带风格库。** 前五名里只有 ui-ux-pro-max 自带风格表；Anthropic 的 frontend-design 走的是另一条路：从内容主题出发，再避开五条套路 ✔。
4. **展示站普遍反爬或收费。** 本机脚本读不到内容的有 9 个（状态码 403、429 或 202）。两条抓取通道的结果也不一样：lawsofux.com 批量测超时、单独抓成功；Web Design Museum 两条都失败 ✔。
5. **带浏览器检查的 Skill 依赖本地环境。** taste-skill、hallmark 都声明会在浏览器里检查成品；具体要装什么，以各仓库为准，主笔没有逐个核对 ?
6. **许可证要看到子技能一级。** anthropics/skills 和 vercel-labs/agent-skills 仓库级没有许可证声明；theme-factory 目录里另带 `LICENSE.txt` ✔，其余子技能是否都带，主笔没有逐个核对 ?。
7. **版本漂移。** 本机装的 ui-ux-pro-max 比上游少一种风格；huashu-design 的仓库描述写 3.4，README 已写到 3.5 ✔。

## 10. 中国特殊情况

- **中文原生内容不少。** 优设的风格文章、huashu-design（含"中文与东亚设计 12 种"）、StyleKit（中文站，154 种风格）、guanmo-ai/design-style（"每天一个设计风格"）、wssfk12138/untemplated-ui（148 种离线风格）✔。
- **国内四套开源设计体系都能直连**：Ant Design、TDesign、Semi Design、Arco Design ✔。
- **本机直连可用**：优设、Mobbin、CARI、daisyUI、tweakcn、shadcn/ui Themes、Realtime Colors、Happy Hues、Laws of UX、principles.design、Material 3、Apple HIG、hallmark 官网、taste-skill 官网、impeccable 官网、uupm.cc、huasheng.ai、站酷、花瓣、优设导航、人人都是产品经理 ✔。
- **本机连不上**（状态码 000，不等于网站不存在）：Aesthetics Wiki、getdesign.md（awesome-design-md 的官网）、Stitch 官网、Refactoring UI、designbetter.com、minimal.gallery、ui.glass、Behance ✔。
- **脚本被拦，浏览器一般能开（未验证）**：Land-book、Lapa Ninja、Web Design Museum（Cloudflare 验证页）、Awwwards、UI 中国、Dribbble、Siteinspire、Saasframe ✔。

## 11. 未能核实的部分

1. Web Design Museum、Aesthetics Wiki、Siteinspire、Saasframe、Dribbble、Behance、Awwwards、UI 中国的站内内容（被拦或超时）。
2. getdesign.md、stitch.withgoogle.com、refactoringui.com 的内容（本机超时）。
3. 除 Land-book 和 Lapa Ninja 外，各站的付费价格都只来自子代理（○）。
4. StyleKit 的 154 种风格只读了站点描述；huashu-design 的 92 种只读了 11 条；ui-ux-pro-max 的风格描述没有逐条核对准确性。
5. hallmark 的"8 个 tone 词"、taste-skill 的内部脚本、ui-ux-pro-max 是否有浏览器截图检查、ibelick/ui-skills 是否只是注册站：都是子代理的说法（○），主笔未复核。
6. hallmark 的 50 个主题页，主笔只抽验了 `dusk` 一个。
7. 两张榜单之外是否还有漏网的仓库：主笔补了 20 组搜索，但 GitHub 搜索按词匹配，换一个叫法就可能漏掉，awesome-design-md 就是这样漏的。
