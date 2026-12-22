# 20 · Logo 与 VI 设计：Agent Skill Top 10（含"颜色、图案怎么和主题匹配"）

> 调研日：2026-12-19，分两轮。第一轮排 Logo 与 VI 的 Skill；第二轮回答"颜色、图案怎么选才和主题匹配"，先审查第一轮的技能里有没有，再补一张榜。星数、fork 数、最后推送、许可证由主笔用 GitHub 仓库 API 逐一复核（96 个仓库）；技能内容来自主笔读的 SKILL.md、参考文件、README 和仓库目录树。两轮都没有派子代理，也没有运行任何一个技能。
> 证据标注：`✔` 主笔亲自读到（GitHub API、SKILL.md、参考文件、README、页面标题与描述）；`○` 只看到检索摘要或文件名，主笔没有读内容；`?` 未核实或没找到。标"判断"的段落是主笔的意见，不是读到的事实。
> 相关：[16 · UI 设计：做界面的 Skill Top 10](./16-ui-design-skills-and-style-resources.md)（本篇只排 Logo 与 VI，界面类不重复）· [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [调研脚本](./playbook/README.md)

## 1. 结论先行

**做 Logo 与 VI，用哪个 Skill**

1. **Logo 设计的头名是 kaankiziltug/logo-design-skill（9,617 星）。** 它让 agent 用代码画 SVG：先出三个概念，测到 16 px，用户选定后再做整套交付；带审计、预览、渲染三个脚本，流程里没有调用出图模型的步骤 ✔。
2. **第二名走的是另一条路。** s1dashu/ip-as-logo-skill（6,920 星）做"IP 形象即 Logo"：极简、圆润、拟人的方形角色，必须有顶级出图模型（首选 GPT Image 2）；它点名支持豆包、Coze、WorkBuddy ✔。
3. **你本机的 ui-ux-pro-max 只装了主技能。** 它所在的仓库还有一个 `design` 技能，带 55 种 Logo 风格和一套 CIP（企业视觉识别）数据：50 项交付物、20 种风格、20 个行业；出图走 Gemini 或第三方接口。本机那份的检索脚本没有 logo 这个域 ✔。
4. **要"Logo + VI + 品牌手册"一条龙，中文有现成的。** ziguishian/brand-design-skill（227 星）把流程写成 8 个状态，最后两步是 VI 系统延展和 HTML 品牌手册；它是给 Codex 写的，靠 Codex 出图 ✔。
5. **只要规范文档、不要图，有两个大的合集。** rampstackco/claude-skills（1,196 星，110 个技能）里的 logo-design、brand-identity、brand-style-guide 三个技能是接着用的；arnabbagxd/Brand-building-skills（1,012 星，29 个技能）出的是"视觉识别简报"和"品牌规范" ✔。
6. **这一类比 UI 设计小一个量级。** 16 号文档的 UI 榜首是 20.9 万星，这里独立仓库的榜首是 9,617 星，第 10 名只有 227 星 ✔。
7. **三个"名字像、内容不是"的坑。** Anthropic 官方合集里的 brand-guidelines 是把 Anthropic 自家的品牌色和字体套到产物上；genjutsu（1,018 星）说的 "visual identity" 是界面的视觉方向；inkloom（3,155 星）是专用模型，目录里没有 SKILL.md ✔。

**颜色、图案怎么和主题匹配**

8. **上面的 10 个里，5 个有、3 个有一部分、2 个没有。** 有的是 ui-ux-pro-max 的 design、kaankiziltug、rampstackco、fatihaydost、ziguishian；有一部分的是 s1dashu（形象怎么选有规则，颜色固定）、op7418（图案有对照，颜色没有）、arnabbagxd（只给提问和模板，不给依据）；没有的是 scenario-brand-kit（只管配色的结构）和 neonwatty（只问用户喜欢什么颜色）。逐个的证据见 §5。
9. **最直接的"查表"是 ui-ux-pro-max 的 design。** 55 个行业，每个行业一行：推荐风格、主色、字体、常见符号、情绪、要避免什么。例如医疗行业是蓝和青绿系、十字 / 心形 / 脉搏符号、"避免红色（血）" ✔。
10. **最像"方法"的是 rampstackco 的 brand-archetype-system。** 12 种品牌原型乘 18 个行业，每种原型给出起始配色、字体搭配、图像方向，以及"什么时候选、什么时候别选"；另有一套五步调整法，原文是 "The starter palette is a relationship between values, not absolute hex codes. Preserve the relationship; shift the values." ✔。
11. **图案是缺口。** 颜色有查表也有方法；图案只有 op7418 的"哪种图案适合什么产品"（偏科技类）和 kaankiziltug 的"从标志的部件派生图案"，没有按行业查图案的表。中国传统纹样有 375 星的图录（dososo），但它是素材库，不是技能，而且许可证不允许商用 ✔。
12. **好的技能都把"行业 → 颜色"的联想表降了一级。** kaankiziltug 写的是"起稿用的词汇，不是规则"；fatihaydost 写的是"联想是词汇，不是理由"；meodai/skill.color-expert（708 星）写的是叙事里的颜色意义"要一个故事一个故事地看，不能查象征表"。它们共同的主张是：查表起稿，靠差异化定稿 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| 范围 | 用途是 Logo 设计、VI（品牌视觉识别系统）设计、品牌规范 / 品牌手册的 Agent Skill（SKILL.md 形式）。UI / UX 设计的 Top 10 在 16 号文档，本篇不重复排，两份合起来才是三类的全貌（见 §11） |
| 第一张榜怎么排 | 按技能排。合集里只有与 Logo / VI 直接相关的子技能入榜，标"合集中的子技能"；同一仓库只占一行，星数是整个仓库的。产出是图还是文档都算 |
| 第一张榜排除什么 | 只做 Logo 动画的；只套用某一家公司品牌的；模型而非技能；文件格式规范；角色一致性库；做落地页的 |
| 第二张榜收什么 | 技能里读得到"从主题（行业、受众、品牌个性、文化）推到颜色或图案"的规则、对照表或选择步骤。只列问题、不给判断依据的不入榜，留在 §5 的审查表里 |
| 第二张榜排除什么 | 只给界面配色的（另列在 §10）；素材库和数据站（另列在 §10） |
| 怎么排 | 两张榜都按仓库星数；同时列 fork 数。第一张榜 10 行的星 / fork 比在 7.1–20.8 之间 |
| 方法 | 主笔跑了 178 组 GitHub 搜索（关键词、topic、星数门槛、作者，中英文都有，清单在 §15），其中 1 组写法不对报错；复核 96 个仓库的 API 数据，读了 40 多个仓库的目录树、近 40 个 SKILL.md 和 16 份参考文件。数 SKILL.md 的那一步事后整理成了 [playbook](./playbook/README.md) 里的 `07_list_skills.sh` |
| 没做的 | 没有运行任何一个技能（只读原则）。成品质量、出图效果、各技能给的规则准不准，都没有实测 |

## 3. Logo 与 VI 设计的 Agent Skill Top 10

| # | 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 许可证 | 做什么 | 怎么出图 / 依赖 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/design/SKILL.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 合集中的子技能 | 165,427 | 17,330 | 2026-12-18 | MIT | Logo 生成加企业视觉识别（CIP）：风格、配色、行业三张检索表，生成 VI 应用样机和 HTML 展示页 | 要出图模型：Gemini（Nano Banana），或 Atlas Cloud、MuAPI、MartLLM ✔ |
| 2 | logo-design | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 独立仓库 | 9,617 | 731 | 2026-12-07 | MIT | 7 个阶段：发现、研究、概念、SVG 构建、测试、给用户选、做整套交付 | 不需要出图模型。agent 写 SVG，三个脚本做审计、预览、渲染 ✔ |
| 3 | ip-as-logo | [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) | 独立仓库 | 6,920 | 332 | 2026-11-06 | MIT | 把 IP 形象当 Logo：4–7 个大形体、三种颜色、一次出六个候选 | 必须有顶级出图模型：首选 GPT Image 2 ✔ |
| 4 | [scenario-brand-kit](https://github.com/scenario-labs/skills/blob/main/skills/scenario-brand-kit/SKILL.md) | [scenario-labs/skills](https://github.com/scenario-labs/skills) | 合集中的子技能 | 5,156 | 504 | 2026-12-18 | MIT | 先写规格书，再出可编辑 SVG 的标志、配色与字体规范、单色 / 反白 / favicon 变体、应用样机 | 绑定 Scenario 平台（它的 MCP 或 API key）✔ |
| 5 | logo-generator | [op7418/logo-generator-skill](https://github.com/op7418/logo-generator-skill) | 独立仓库 | 2,454 | 187 | 2026-04-15 | 未声明 | 按产品信息出 6 个以上 SVG 方案，再做 12 种背景的高端展示图 | SVG 由 agent 写；展示图用 Gemini（Nano Banana），要填 API key ✔ |
| 6 | [logo-design](https://github.com/rampstackco/claude-skills/blob/main/skills/logo-design/SKILL.md)（连同 brand-identity、brand-style-guide） | [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 合集中的子技能（110 个技能） | 1,196 | 169 | 2026-11-16 | MIT | 多种架构的标志方案 → 完整的视觉识别系统 → 品牌规范 / 品牌书 | 以文档和规格为主；应用样机可以出图，也可以画示意图 ✔ |
| 7 | brand-identity、brand-guidelines | [arnabbagxd/Brand-building-skills](https://github.com/arnabbagxd/Brand-building-skills) | 合集中的子技能（29 个技能） | 1,012 | 128 | 2026-11-06 | MIT | 出"视觉识别简报"（8 节）和"品牌规范"（5 部分）；同仓库还有命名、包装、改版 | 不画图，只写文档 ✔ |
| 8 | brand-identity | [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | 独立仓库 | 598 | 44 | 2026-12-09 | MIT | 一份简报出成套方案：标志、字体、配色一起设计，脚本做度量，选定后交品牌规范包 | 不需要出图模型。要 Python 3.10+ 和 Chromium 系浏览器 ✔ |
| 9 | logo-designer | [neonwatty/logo-designer-skill](https://github.com/neonwatty/logo-designer-skill) | 独立仓库 | 234 | 27 | 2026-11-28 | MIT | 访谈 → 并行探索 → 迭代 → 导出 PNG，带预览页 | 不需要出图模型。agent 写 SVG ✔ |
| 10 | brand-design-skill | [ziguishian/brand-design-skill](https://github.com/ziguishian/brand-design-skill) | 独立仓库 | 227 | 13 | 2026-06-27 | 未声明 | 8 个状态：需求、访谈、设计方向、Logo 图像、选定、最终资产、VI 延展、HTML 品牌手册 | 靠 agent 自带的出图能力（为 Codex 写的）✔ |

两处"未声明"的含义不一样：op7418 的 README 写的是 "MIT License"，但仓库里没有许可证文件；ziguishian 的 README 里 License 一节还是模板文字，原文是 "Add your preferred open-source license before publishing…" ✔。两个仓库的 API 许可证字段都是 none ✔。

## 4. 主笔读原文补充的几点

- **第 1 名 design（SKILL.md 14,904 字节，版本 2.1.0）。** 仓库的 `.claude/skills/` 下有 7 个技能：banner-design、brand、design、design-system、slides、ui-styling、ui-ux-pro-max；design 是 2026-03-10 加进来的，署名 claudekit ✔。Logo 部分有三张各 55 行的表：风格、配色、行业指引；CIP 部分有 50 项交付物，分 11 类：核心标识 2、办公用品 5、宣传品 8、门禁 3、办公环境 6、服装 5、车辆 3、数字端 7、产品 4、活动 6、文档 1；另有 20 种风格、20 个行业、20 个样机场景 ✔。出图默认 `gemini-2.5-flash-image`，可选 `gemini-3-pro-image` ✔。你本机 `~/.zcode/skills/ui-ux-pro-max/` 的 `search.py` 只有 style、color、chart、landing、product、ux、typography、icons、gsap、react、web、google-fonts 这些域，data 目录里没有 logo 和 cip ✔。三张表的内容见 §7。
- **第 2 名 kaankiziltug。** 五种模式：新设计、评审、改版、系统（规范、子品牌、图案、动效）、从已有标志出 favicon 和应用图标 ✔。有"快速通道"：最多问五个问题，或者直接出三个概念。每次运行在概念做完后停下，把图给用户看，等用户选了再做整套交付 ✔。三个脚本：`svg_audit.py` 查活文字、位图、滤镜、颜色数、渐变、描边、近似角度、过小的细节、居中、复杂度；`preview_sheet.py` 生成测试页（尺寸阶梯、16 和 32 px、各种背景、单色、眯眼模糊、镜像旋转、favicon / 页头 / 卡片场景、和竞品并排）；`render_png.py` 渲染透明 PNG、给测试页截图、生成 `favicon.ico`，按 cairosvg、rsvg-convert、Inkscape、无头 Chrome、macOS Quick Look 的顺序找可用的渲染器 ✔。README 点名支持 Claude、Gemini CLI、Codex CLI、Cursor、GitHub Copilot，并放了 28 个示例 ✔。官网 [designway.md/logo](https://designway.md/logo) 本机可开 ✔。
- **第 3 名 s1dashu。** 仓库只有 5 个文件，核心是一份 17,023 字节的 SKILL.md ✔。规则是：一个主导剪影，由大约 4–7 个大的基本形组成；默认三种颜色（两个主体色加一个背景色）；兼容的 agent 可以用子代理并行出六个候选 ✔。提示词里要求把要画的东西描述成"一张图"，不告诉出图模型它是 logo 或应用图标 ✔。官网 [visualskills.dev/ip-as-logo](https://visualskills.dev/ip-as-logo) 本机可开，README 称上面的现成 Logo 可免费商用 ✔。它的星 / fork 比是 20.8，榜内最高，没到本轮用的 50 这条异常线 ✔。
- **第 4 名 scenario-brand-kit（13,693 字节）。** 流程是"先定后画"：先和用户写一份规格书（4–6 个色值和各自的角色、两套字体和各自的用途），标志只生成一次、成为真正的矢量，之后处处引用这一份 ✔。调用的是 Scenario MCP 的工具（recommend、asset_get、asset_download、upload_asset、asset_analyze、collection_create），还要装同仓库的兄弟技能（scenario、scenario-inspiration、scenario-image、scenario-text-overlay 等）✔。整个仓库有 207 个 SKILL.md，另有多类是 3D、视频、音频方向 ✔。
- **第 5 名 op7418。** 五个阶段：收集信息 → 模式匹配并生成 SVG → 迭代 → 生成展示图 → 交付。README 中英双语；要 `pip install -r requirements.txt`，并在 `.env` 里填 `GEMINI_API_KEY`；展示图用 "Gemini 3.1 Flash Image Preview (Nano Banana)" ✔。安装命令是 `npx skills add https://github.com/op7418/logo-generator-skill.git` ✔。建仓和最后推送都在 2026-04-15，之后没有更新 ✔。
- **第 6 名 rampstackco。** README 自称 "110 stack-agnostic skills covering brand, design, content, SEO, dev, ops, growth, and research"，主笔在非 dist 目录下数到 110 个 SKILL.md ✔。logo-design（23,396 字节）从五个考量出发：标志架构、字体气质、图形手法、应用场景、克制；输出一份 `logo-variants.md`，每个方案写明架构、字体、图形描述、色值、适用场景、它传达什么、它"不是什么"，另配 3–5 个应用样机（至少页头、名片、favicon）。原文说样机 "can be image-generated or schematic" ✔。brand-identity 覆盖标志、色彩、字体、图像与插画、动效五个要素，输出到 `identity/` 目录，原文说这些文件 "feed directly into brand-style-guide" ✔。brand-style-guide 分 8 节，从故事到"做与不做" ✔。官网 [rampstack.co](https://rampstack.co) 本机可开，页面上写的是 103 个技能，和 README 的 110 对不上 ✔。
- **第 7 名 arnabbagxd。** brand-identity 输出 8 节简报：识别策略陈述、Logo 方向、配色、字体、图像与摄影风格、图标与插画、设计原则、品牌表达；brand-guidelines 输出 5 部分：品牌基础、视觉识别、语言识别、信息、品牌应用 ✔。第一次提交在 2026-06-10，说明写的是 "Initial release: 14 brand building skills for AI agents"；现在 29 个 SKILL.md 里约一半是营销类（Google Ads、Meta Ads、网红营销等）✔。安装 `npx skills add arnabbagxd/brand-building-skills` ✔。
- **第 8 名 fatihaydost。** 流程是：一轮提问 → 出几套方案（16 和 32 px 的联系表）→ 每个标志修一个缺陷、修两轮 → 构建（配色角色、审计、卡片、展板）→ 用户选 → 交付包（PDF、标志文件、tokens、字体表）。README 原文："The agent designs; the scripts measure." ✔。标志的画法是在 100 单位的网格上用填充的基本形拼，用布尔运算挖空，不用 `<text>` 元素 ✔。它在本地运行，联网只为了 Google Fonts、PyPI 和你给出的站点；为 Claude Code、Codex、Gemini CLI、Antigravity、Cursor 而做，README 称在 Claude Code 里做过端到端测试 ✔。仓库里带了 .codex-plugin、.cursor-plugin、.antigravity-plugin 和韩语翻译 ✔。
- **第 9 名 neonwatty。** README 只有 2,357 字节。四个阶段加可选的"接入代码仓库"；探索阶段用子代理并行生成，产出 `logos/preview.html`；导出 PNG ✔。安装办法是把仓库地址给你的 agent，让它自己装 ✔。
- **第 10 名 ziguishian。** README 说它的目标是让 Codex "behave like a senior brand design director, not a quick logo generator" ✔。最高优先级的规则是"不得模拟同意"：每个关口都要用户明确批准才能往下走 ✔。安装是把目录复制到 `~/.codex/skills/brand-design-skill`；README 有中文版 ✔。最后推送是 2026-06-27，近半年没有更新 ✔。

## 5. 这些技能里有没有"颜色、图案怎么和主题匹配"

结论：5 个有、3 个有一部分、2 个没有。"有"的标准是主笔读到了规则、对照表或选择步骤的原文。

| 技能 | 颜色：有没有"按主题选"的规则 | 图案 / 图形：有没有 | 结论 |
|---|---|---|---|
| ui-ux-pro-max 的 design | 有。55 个行业的对照表，每个行业给出推荐风格、主色、字体、常见符号、情绪、要避免什么；55 套配色各写"适合"和"不适合"；另有一份按颜色和按行业分的色彩心理 | 有。同一张表的"常见符号"列 | 有，查表型 |
| kaankiziltug | 有。先黑白后上色；一张"颜色 → 常见联想 → 注意"的表，并写明文化差异 | 有一半。图案从标志的部件或网格派生；1,400 多个真实 Logo 按行业、情绪、手法分类 | 有，规则加参照库 |
| s1dashu | 没有。固定三种颜色，不随主题变 | 有一半。每个形象或隐喻要对应一个产品属性或品牌承诺 | 部分 |
| scenario-brand-kit | 没有。只规定配色的结构：4–6 个色值各管什么、强调色只能有一个 | 没有 | 没有 |
| op7418 | 没有。只问"单色还是指定颜色" | 有。每种图案写明"适合什么产品" | 部分 |
| rampstackco | 有。12 种原型各有起始配色和理由；按受众、品类、情感方向、竞争位置四件事调整 | 有。每种原型有"图像方向" | 有，方法加数据 |
| arnabbagxd | 有一部分。模板要求写出"主色为什么这样选""避开哪些俗套"，但不给判断依据 | 有一部分。要求列 3 个可借鉴的真实 Logo，说明各借什么 | 部分 |
| fatihaydost | 有，是另一派。"先不同，再合适"；一条决策是色相、彩度、明度、底色四件事 | 有一半。要求一句话说清同时产生标志、字体、配色的那个视觉想法 | 有，原则型 |
| neonwatty | 没有。只问用户：用项目已有的颜色、"我按感觉配"、或指定颜色 | 没有。只要求几个方案的隐喻、字体风格、版式各不相同 | 没有 |
| ziguishian | 有。先定义行业的视觉代码、要避开的俗套、信任信号、差异信号；6 类行业各有一段提示 | 同左 | 有，按行业的提示 |

各条的原文依据在 §7。

## 6. 按主题选颜色和图案：包含这些内容的 Skill Top 10

排序口径同 §3：按仓库星数，合集中的子技能入榜后同一仓库只占一行。表里的 10 个，7 个已经在 §3 的榜上，另外 3 个（meodai、amirmushichge、zstvns）是第二轮新找到的。

| # | 技能 | 仓库 | Stars | 类型 | 主题怎么定 | 颜色怎么定 | 图案 / 图形怎么定 |
|---|---|---|---|---|---|---|---|
| 1 | [design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/.claude/skills/design/SKILL.md) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 165,427 | 查表 | 55 个行业里选一个 | 行业表里的主色；配色表按"适合 / 不适合"筛 | 行业表里的常见符号和推荐风格 |
| 2 | [logo-design](https://github.com/kaankiziltug/logo-design-skill/blob/main/skills/logo-design/references/color.md) | [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 9,617 | 规则加参照库 | 发现阶段写简报；库里按行业、情绪查 | 先黑白后上色；联想表加文化差异；拥有一种颜色；和谐体系；用几种 | 从标志派生；查同品类的真实 Logo |
| 3 | ip-as-logo | [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) | 6,920 | 原则 | 产品做什么、给谁用、什么感觉 | 固定三种，不按主题 | 形象绑定产品属性或品牌承诺 |
| 4 | [logo-generator](https://github.com/op7418/logo-generator-skill/blob/main/references/design_patterns.md) | [op7418/logo-generator-skill](https://github.com/op7418/logo-generator-skill) | 2,454 | 图案对照 | 产品的特征 | 不按主题 | 图案手册里每种图案写"适合什么产品" |
| 5 | [brand-archetype-system](https://github.com/rampstackco/claude-skills/blob/main/skills/brand-archetype-system/SKILL.md)（连同 creative-direction） | [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 1,196 | 方法加数据 | 先在四个轴上定位，再看行业文件 | 原型的起始配色，按四件事调整 | 原型的图像方向；插画简报、摄影简报 |
| 6 | [color-expert](https://github.com/meodai/skill.color-expert) | meodai/skill.color-expert | 708 | 色彩科学 | 不按行业，按"性格"：淡、灰、深、鲜、暗 | 色相优先的和谐法是弱规则；彩度和明度比色相更能预测情绪；可读性看明度差 | 不管 |
| 7 | brand-identity | [fatihaydost/brand-identity-skill](https://github.com/fatihaydost/brand-identity-skill) | 598 | 原则（带证据标注） | 一句话机制 | 先不同，再合适；色相、彩度、明度、底色 | 一个想法三种表达；只能有一个"响"的成分 |
| 8 | brand-design-skill | [ziguishian/brand-design-skill](https://github.com/ziguishian/brand-design-skill) | 227 | 行业提示 | 6 类行业 | 行业代码、俗套、信任信号、差异信号 | 同左 |
| 9 | brand-system-skill | [amirmushichge/brand-system-skill](https://github.com/amirmushichge/brand-system-skill) | 208 | 参考图定方向 | 拆解一张参考图：可迁移的原则、只属于这张图的部分、可转译的机会 | 一套颜色逻辑 | 一个核心图形装置 |
| 10 | [design-skills](https://github.com/zstvns/design-skills/blob/main/skills/brand-strategy/references/attribute-spectrums.md)（brand-strategy、creative-direction） | [zstvns/design-skills](https://github.com/zstvns/design-skills) | 88 | 方法 | 11 组两极滑块里挑 4–6 组给品牌定位，再把落点读成一种"感觉" | 方向板里必须出现真实配色 | 方向板里必须有母题、纹理、图案、图标、图像 |

新找到的三个：meodai/skill.color-expert 是 708 星、45 个 fork，最后推送 2026-10-21，许可证 CC-BY-4.0；amirmushichge 是 208 星、21 个 fork，2026-12-08，CC-BY-4.0；zstvns 是 88 星、9 个 fork，2026-12-18，MIT ✔。

**落榜但值得知道**

| 仓库 | Stars | 为什么在这里 |
|---|---|---|
| [SanbaoAI/logo-generator-skill](https://github.com/SanbaoAI/logo-generator-skill) | 80 | 第 11 名。流程里写明"提取 2–4 条专属于这份简报的象征路线，避开品类俗套" ✔ |
| [webkubor/logo-brand-designer](https://github.com/webkubor/logo-brand-designer) | 68 | 第 12 名。"配色门槛"一节：颜色要先回答功能问题，每组的颜色要有依据、有来源或原理，新品牌用不同色系探索定位 ✔ |
| [esyion/china-color-palette](https://github.com/esyion/china-color-palette) | 17 | 第 13 名，中国主题最对口的配色技能，见 §13。526 色的传统色库，按朝代、节日、器物预设配色 ✔ |
| [cxancher/Color-Palette-Skill](https://github.com/cxancher/Color-Palette-Skill) | 7 | 1,052 套以上配色，覆盖 100 多个行业，按项目类型和情绪推荐；偏前端 ✔ |
| [projectnamedate/color-theory-skill](https://github.com/projectnamedate/color-theory-skill) | 3 | 和谐法、60-30-10、可访问性、设计 token ✔ |

## 7. 主笔读原文补充：它们怎么判断"匹配"

- **ui-ux-pro-max 的 design：按行业查。** `industries.csv` 的列是：行业、关键词、推荐风格、主色、字体、常见符号、情绪、最佳实践、要避免的。科技一行是"极简、抽象标记、渐变、几何；#6366F1 等三色；现代无衬线；电路节点、数据、无限环；创新、向前"；医疗一行是"避免红色（血）、避免过度临床感" ✔。`colors.csv` 每套配色带关键词、心理联想、适合和不适合，例如 "Classic Blue Trust" 适合金融、法律、医疗，不适合娱乐、儿童、活泼类 ✔。另有 `logo-color-psychology.md`：先按颜色写含义、适用行业、示例色值、搭配，再按行业写组合，最后是和谐类型和可访问性 ✔。行业共 55 个，从科技、医疗、金融一直到婚礼活动、咖啡、清洁服务 ✔。
- **kaankiziltug：给规则，不给定论。** `color.md` 九节：操作的顺序、联想及其局限、拥有一种颜色、和谐体系、用几种颜色、实际再现（RGB、CMYK、Pantone）、可访问性与对比、库数据、配色说明模板。开头写明颜色从属于形状，"design in black first, add colour after the concept is chosen"。联想表的原话是 "useful as a starting vocabulary, never as a rule"，蓝的一行提醒"它是科技、金融、医疗的默认色，很难 standout"；表后单独一段讲文化：白色在欧洲大部分地区是纯洁、在东亚部分地区是丧事，红色在中国是喜庆 ✔。图案在 `identity-system.md` 第 5 节：图案是仅次于 Logo 的品牌元素，"尽量从标志的部件出发：一个碎片、构图网格、关键角度"；标志里取不出来，就另起一套与 logo 同级或刻意对比的视觉语言；网格的形状决定性格 ✔。参照库是 1,400 多个真实 Logo、约 1,200 个品牌，每个按标志类型、手法、几何、题材、字体、情绪、行业打过标签，用途是"看一个品类现在长什么样"；库指南里提醒这些 Logo 是商标，只供学习 ✔。
- **s1dashu：形象要有理由。** 原文要求 "propose three genuinely different IP subjects or metaphors. Tie each one to a different product attribute or brand promise; do not return three arbitrary animals with no rationale"；默认题材是大众熟悉的动物，物体、机器、幻想物要有明确的产品理由 ✔。颜色是死规定：每个候选正好三种语义色 ✔。
- **op7418：图案对照产品。** `design_patterns.md` 有 722 行，分"基本元素"（点阵、几何形、线系、节点网络）和"组合策略"，每种图案带一段 "Suitable for"：节点网络适合分布式系统、区块链、网络基础设施；点阵适合 AI、数据平台、科学工具；螺旋适合迭代、循环、处理 ✔。带 "Suitable for" 的 11 处全是科技和互联网产品，没有传统行业的对照 ✔。SKILL.md 第 2 阶段只说 "Match patterns to product characteristics" ✔。
- **rampstackco：先定位，再取默认值，再调整。** brand-archetype-system 自我定位是 "a starting-point library, not a methodology library"：12 种原型（编辑式克制、技术精确、温暖亲切、大胆自信、活泼有劲、奢华考究、临床可信赖、粗犷实用、复古怀旧、极简本质、鲜艳饱和、纪实诚实），18 个行业（B2B 软件开发工具、金融科技、直接面向消费者的时尚、美容、食品饮料、酒店旅游、媒体出版、教育科技、游戏娱乐、房产、加密货币等），每种原型一份文件，写清四个轴上的位置、起始配色和理由、字体搭配、版式、图像方向、语调样本、什么时候选、什么时候别选、怎么调整、范例品牌 ✔。例如"奢华考究"：暖白纸色加一个深色强调色，"Pure white feels cheap in this archetype"；图像方向是必须用真实摄影，"Decorative imagery: none"；别选的情形包括"品牌没有摄影预算"和"产品其实不高端（视觉会像戏服）" ✔。调整方法在 `01-how-to-apply-an-archetype.md`，五步：找到原型的设计空间 → 把简报映射到可调的维度（受众、品类、情感方向、竞争位置）→ 调整配色（保留关系、移动色值）→ 调整字体 → 写语调样本；另有跨原型检查和"什么时候中途放弃原型" ✔。行业文件给该行业的常见原型和反例，教育科技一份写的是"受众年龄决定原型"，并列出 Duolingo、Khan Academy、MasterClass、Coursera 等各自的类型 ✔。creative-direction 是上游技能：带用户走四个轴（语调、审美、受众关系、感官抱负），产出一份美学简报给下游技能引用 ✔。
- **fatihaydost：先不同，再合适。** `color.md` 的策略部分每条都带证据标签（`[strong]`、`[limited]`、`[practice]`、`[popular-unsupported]`）：颜色是最弱的识别资产（引 Phua 等 2026、Ward 等 2020）；一条决策是色相、彩度、明度、底色，彩度读作力量但对温和的产品会起反效果，深色底会把色相推向负面联想；"Associations are vocabulary, not rationale"，并点名"红色能转化""颜色提升识别 80%"是没有依据的流行说法 ✔。`cohesion.md`：每个方案先写一句"机制"，同时产生标志、字体选择和配色；整套方案里只能有一个"响"的成分 ✔。论文主笔没有逐篇核对。
- **meodai/skill.color-expert：怎么配得和谐、可读。** SKILL.md 36,322 字节，内容有色空间、CSS 颜色语法、可访问性数值、和谐法、颜料混合、色温、颜色命名、工具清单 ✔。和谐法一节的小标题就是结论："Hue-first harmony is a weak standalone heuristic"（互补、三分的色相间隔本身预测不了情绪和可读性）；"Character-first harmony works"（按淡、灰、深、鲜、暗组织，"hue is usually a weaker predictor of emotional response than chroma and lightness"）；"Colour meaning in a story is per-story, not a symbolism table"；"Legibility = lightness variation" ✔。它不按行业给答案。
- **zstvns：说不出感觉时用滑块。** `attribute-spectrums.md` 给 11 组两极：性别气质、自然或工业、精致或粗犷、暖或冷、好玩或严肃、响或静、复古或前卫、极简或极繁、轻或重、奢侈或日常、手作或机械；用法是挑 4–6 组，每一极放一张真实的图或品牌给对方看，再让对方落点；然后 "The pattern across the dots is the emotional target in latent form"，例子是"男性、工业、粗犷、冷、严肃、重、机械"合起来是"靠工程力量建立的权威感" ✔。`stylescapes.md` 要求方向板不是情绪板，而是这个品牌自己的候选资产，每个格子标明它承载的元素：颜色、字体、图标、图像、纹理、图案、界面、语调 ✔。
- **ziguishian：先定行业代码。** 原文："A brand identity must look native to its category. Do not default to generic minimal tech, generic luxury, or generic startup aesthetics." 每个项目先定义六件事：行业代码、行业俗套、购买场景、信任信号、差异信号、生产约束；6 类行业（日用器物、消费科技与家电、食品饮料、时尚美妆、B2B 与 SaaS、文化艺术与场馆）各有一段提示 ✔。
- **amirmushichge：从一张参考图出发。** 第 1 阶段拆解参考图：可迁移的原则、只属于参考的部分、可转译的机会；第 2 阶段出品牌套件，必须包含 Logo 方向、颜色系统、字体方向、一个核心图形装置、包装或主触点概念、摄影方向，并且 "one typography system, one color logic, one core graphic device" ✔。它是为 Lovart Agent 写的 ✔。

## 8. 按用途怎么选（判断）

这一节是主笔的意见，依据是 §4 和 §7 读到的内容，不是实测结果。

| 你想要 | 先试 | 理由 |
|---|---|---|
| 不依赖出图模型，要干净的矢量文件 | kaankiziltug/logo-design-skill | 代码画 SVG，自带审计和测试脚本；README 的 28 个示例可以先看效果 |
| IP 形象、吉祥物风格的 Logo | s1dashu/ip-as-logo-skill | 榜内唯一把"角色即 Logo"写成规则的；没有顶级出图模型就用不了 |
| 从 Logo 一路做到 VI 和品牌手册 | ziguishian/brand-design-skill（Codex）；fatihaydost/brand-identity-skill（Claude Code） | 前者出图像和 HTML 手册，后者出 SVG、度量结果和 PDF 规范包 |
| 先把方向和规范写清楚，再交给设计师或出图工具 | arnabbagxd/Brand-building-skills；rampstackco/claude-skills | 都是文档型，不挑模型 |
| 已经在用 Scenario | scenario-labs/skills 的 scenario-brand-kit | 流程最完整，但离开 Scenario 用不了 |
| 只要提示词，自己去别的平台出图 | SanbaoAI/logo-generator-skill | 三个技能专门出各平台的提示词（见 §9） |
| 想要一份现成的 VI 清单当检查表 | ui-ux-pro-max 仓库里的 design 技能 | CIP 的 50 项交付物就是一份应用清单，不用出图也能当参考 |
| 想知道"这个行业该用什么颜色、什么图形" | ui-ux-pro-max 仓库里的 design 技能 | 55 个行业的对照表，一行就是答案的起稿 |
| 想学"怎么从主题推到配色和图像"的方法 | rampstackco 的 brand-archetype-system，再读 creative-direction | 有定位（四轴）、有默认值（原型）、有调整法（五步），还有"什么时候别选" |
| 怕落到行业俗套 | fatihaydost 的 color.md；kaankiziltug 的 color.md | 两份都把联想表降成"词汇"，要求靠差异化和文化语境定稿 |
| 对方说不出想要什么感觉 | zstvns 的 brand-strategy | 用两极滑块让对方落点，再把落点读成感觉 |
| 要做中国风主题 | esyion/china-color-palette | 按朝代、节日、器物出传统色配色；图案另找素材，见 §13 |

## 9. 合集里的其它 Logo / VI 子技能

| 仓库 | Stars | 子技能 | 做什么 | 备注 |
|---|---|---|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 165,427 | brand | 品牌语调、视觉识别、信息框架、资产管理；参考资料里有品牌规范模板和 Logo 使用规则 | 署名 claudekit ✔ |
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | 5,156 | scenario-identity-library | 给角色或道具建"身份库"：从简报或访谈建角色，积累已批准的图像集合 | 是 IP 角色一致性，不是品牌 VI ✔ |
| [rampstackco/claude-skills](https://github.com/rampstackco/claude-skills) | 1,196 | brand-archetype-system、creative-direction、art-direction、brand-discovery、brand-ideation、brand-voice | 品牌原型、创意方向、艺术指导（插画简报、摄影简报）、品牌发现、创意、语调 | 前三个读了原文，见 §7；后三个只核对了目录树路径 ✔ |
| [arnabbagxd/Brand-building-skills](https://github.com/arnabbagxd/Brand-building-skills) | 1,012 | brand-naming、brand-packaging、rebranding、personal-brand | 命名、包装、改版、个人品牌 | 只核对了目录树路径 ✔ |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | 344 | logo-animation | Logo 动画：SVG 描边、GSAP、Lottie、Remotion、After Effects | 属于动效，版本 0.1.0 ✔ |
| [SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) | 191 | space-logo-generator（19 个技能之一） | 批量出 10 个 Logo 变体，7 种风格，存到 Obsidian 的图片目录 | 调用 Gemini API（`gemini-3-pro-image-preview`）；技能正文是中文 ✔ |
| [cofoundy/brand-skills](https://github.com/cofoundy/brand-skills) | 116 | brand-identity、brand-guidelines | 和 arnabbagxd 的同名技能 | brand-identity 的描述一字不差；它的首次提交在 2026-06-16，比 arnabbagxd 晚 6 天，提交说明写的是 "absorb naming + 13 brand skills (MIT)" ✔ |
| [zstvns/design-skills](https://github.com/zstvns/design-skills) | 88 | logo-design、brand、brand-strategy、creative-direction、art-direction、mockup-design、collateral-design（共 12 个） | 按 SAD（Simple、Appropriate、Distinct）设计和评估标志；品牌策略；方向板 | 版本 1.14.0 ✔ |
| [SanbaoAI/logo-generator-skill](https://github.com/SanbaoAI/logo-generator-skill) | 80 | base-logo-generator、logo-colorway-generator、mascot-logo-generator | 出创意方向和出图提示词；有出图工具时也可以直接出图 | 提示词分 Universal、GPT Image、Midjourney、Flux、Ideogram 几套；README 有中文版 ✔ |
| [xianyu110/brand-ip-kit-skills](https://github.com/xianyu110/brand-ip-kit-skills) | 8 | logo-lockup、vi-mockup、brand-color-type-system、ip-character-sheet 等 12 个 | IP 设定板、Logo 组合、VI 样机、品牌色彩与字体系统、包装、表情包、周边、品牌手册 | 星少，但 12 个技能串起了从 IP 设定到品牌手册的整条链 ✔ |

## 10. 落榜、相邻，以及"不是 Skill"的

**第一张榜的落榜**

| 仓库 | Stars | forks | 为什么在这里 |
|---|---|---|---|
| [amirmushichge/brand-system-skill](https://github.com/amirmushichge/brand-system-skill) | 208 | 21 | 第 11 名。从一张视觉参考出发做品牌系统、传播物料和包装概念；为 Lovart Agent 写的，版本 0.2.0-alpha，许可证 CC-BY-4.0 ✔ |
| [SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) | 191 | 38 | 第 12 名，见 §9。README 徽章写 MIT，API 没有识别到许可证文件 ✔ |
| [cofoundy/brand-skills](https://github.com/cofoundy/brand-skills) | 116 | 17 | 见 §9 |
| [zstvns/design-skills](https://github.com/zstvns/design-skills) | 88 | 9 | 见 §9 |
| [SanbaoAI/logo-generator-skill](https://github.com/SanbaoAI/logo-generator-skill) | 80 | 6 | 见 §9 |
| [jgerton/brand-toolkit](https://github.com/jgerton/brand-toolkit) | 78 | 8 | 定位、信息、语调、视觉识别的方法论工具包 ✔（仓库描述） |
| [fucha1122/minimalist-bw-logo-skill](https://github.com/fucha1122/minimalist-bw-logo-skill) | 68 | 7 | 黑白极简 Logo 探索板，24 种设计手法；需要出图工具；README 有中文版 ✔ |
| [webkubor/logo-brand-designer](https://github.com/webkubor/logo-brand-designer) | 68 | 0 | 中文。先列 design token 和理念，交付透明底的 1:1 SVG、离线评审页和真实截图；交付前要过"视觉模型审核"；版本 0.10.2 ✔ |
| [designrique/ai-graphic-design-skill](https://github.com/designrique/ai-graphic-design-skill) | 50 | 10 | 用 AI 做 Logo、品牌识别和视觉资产，重点是工具选择 ✔（仓库描述） |

**相邻：星数更高，但不是"设计 Logo"**

| 仓库 | Stars | forks | 为什么在这里 |
|---|---|---|---|
| [oso95/scroll-world](https://github.com/oso95/scroll-world) | 11,926 | 1,261 | 把品牌做成可滚动的 3D 世界落地页，属于落地页 ✔（仓库描述） |
| [yanliudesign/mono-color-skill](https://github.com/yanliudesign/mono-color-skill) | 3,876 | 125 | 单色印刷风的图像技能：是一种固定风格，不负责"选哪种风格" ✔（仓库描述）；星 / fork 比 31 ✔ |
| [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) | 2,811 | 229 | 把已有的位图 Logo 还原成极简 SVG，再做动画；不设计 Logo ✔ |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | 344 | 53 | 见 §9 |
| [op7418/guizang-yingzao-skill](https://github.com/op7418/guizang-yingzao-skill) | 555 | 46 | "营造"：把建筑、街巷、器物的照片做成编辑海报；从内置配方和真实参考图里选兼容方向。做的是海报，不是 VI ✔ |
| [dacnay816y62-hub/fantasy-dongfang-jianyuehaibao](https://github.com/dacnay816y62-hub/fantasy-dongfang-jianyuehaibao) | 133 | 21 | 东方文化编辑海报的 Codex 技能 ✔（仓库描述） |
| [dacnay816y62-hub/regional-culture-poster](https://github.com/dacnay816y62-hub/regional-culture-poster) | 77 | 13 | 把中国地域文化转译成大字海报 ✔（仓库描述） |
| [threerocks/sweety-image-art-direction](https://github.com/threerocks/sweety-image-art-direction) | 102 | 11 | 修图时保住已选的画风、人物、构图；管的是"改得对不对"，不是"选什么" ✔ |
| [youngfreeFJS/film-dna](https://github.com/youngfreeFJS/film-dna) | 82 | 43 | 电影导演风格：20 位导演、5 种配色思路 ✔（仓库描述）；建仓于 2026-12-15，四天后查到 82 星对 43 个 fork，比值 1.9，原因没查到 |

**"不是 Skill"**

| 仓库 | Stars | forks | 为什么在这里 |
|---|---|---|---|
| [Inkloom-art/inkloom](https://github.com/Inkloom-art/inkloom) | 3,155 | 2,669 | Logo 设计的专用模型，401 个路径里没有 SKILL.md；fork 数几乎等于星数（比值 1.2），原因没查到（见 §14）✔ |
| [AThevon/genjutsu](https://github.com/AThevon/genjutsu) | 1,018 | 73 | 界面类。paint 技能做的是 Web、Android、Apple 应用的视觉方向和设计系统，属于 16 号文档的范围 ✔ |
| [avatune/avatune](https://github.com/avatune/avatune) | 134 | 4 | 不是 VI。仓库里只有一个生成头像主题的技能 ✔ |
| [anthropics/skills](https://github.com/anthropics/skills) 里的 brand-guidelines | 209,601 | 24,532 | 不是做 VI。SKILL.md 开头写的是 "Applies Anthropic's official brand colors and typography to any sort of artifact"，全文 2,235 字节，内容是 Anthropic 的色值和两款字体 ✔ |
| [caru-ini/stack-diagram](https://github.com/caru-ini/stack-diagram) | 3,336 | 189 | 不是设计 Logo。画技术栈架构图，图里用到各产品的官方 Logo ✔ |
| [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | 30,093 | 2,379 | 文件格式规范（DESIGN.md），不是技能，见 16 号文档第 5 节 ✔ |
| [caiopizzol/brand.md](https://github.com/caiopizzol/brand.md) | 42 | 8 | 品牌身份文件的开放格式，不是技能；同类的 Sameness-Design/brand.md 是 11 星 ✔ |

**第二张榜的落榜：素材库和数据站（有内容，但不是技能）**

| 仓库 | Stars | forks | 里面是什么 |
|---|---|---|---|
| [zerosoul/chinese-colors](https://github.com/zerosoul/chinese-colors) | 2,748 | 277 | 中国传统色的在线速查表，MIT ✔（仓库描述） |
| [dososo/chinese-traditional-patterns](https://github.com/dososo/chinese-traditional-patterns) | 375 | 43 | 中国传统纹样图录，100 张高清纹样（规划 800 张），网站 wenyang.net；目录里没有 SKILL.md；许可证是 CC BY-NC 4.0，不能商用 ✔ |
| [quietstudio-pro/chinese-seamless-patterns](https://github.com/quietstudio-pro/chinese-seamless-patterns) | 0 | 0 | 104 个可平铺的 SVG 图案：13 种中国传统纹样乘 8 套配色，CC-BY-4.0 ✔（仓库描述） |

**第二张榜的落榜：只给界面配色的（归 16 号文档）**

| 仓库 | Stars | 里面是什么 |
|---|---|---|
| Leonxlnx/taste-skill | 见 16 号文档 | `directions.json` 按产品、软件、作品集、仪表盘、地点、站点六类分方向，另有 `palettes.json` 和 `styles.json` ✔ |
| Nutlope/hallmark | 见 16 号文档 | 每个主题一套 `tokens.css`、`style.css`、`base.css` 和一组照片 ✔ |
| alchaincyf/huashu-design | 见 16 号文档 | 东亚风格样张 12 套，文件名里有"传统色·二十四节气""宋代雕版""上海装饰艺术挂历"；只看了文件名 ○ |
| [bitjaru/styleseed](https://github.com/bitjaru/styleseed) | 1,109 | 给产品做设计系统的"引擎 + 配方 + 皮肤"，一个技能 22 个内部工作流；配色规则主笔没有读 ○ |

## 11. 和 16 号文档的关系

- **两份文档合起来是三类。** 16 号文档排的是"做界面"的技能，本篇排的是"做标志和品牌视觉"的技能。你这次问的 UI / UX、Logo、VI 三类，各看一份。
- **交集只有一个仓库。** ui-ux-pro-max 同时是 16 号文档的第 2 名和本篇两张榜的第 1 名，因为它一个仓库装了 7 个技能，主技能做界面，design 技能做 Logo、CIP 和行业对照表。
- **"按别人的品牌出界面"归 16 号。** SpaceZephyr/design-buddy 的 space-brand-ui-design 按 62 个品牌的 DESIGN.md 写 UI 代码 ✔；VoltAgent/awesome-design-md 的 134 份按品牌拆解的风格文件，可以当成"别家的 VI 落到界面上长什么样"的参照 ✔。
- **一个仓库换了个位置。** kaankiziltug/logo-design-skill 在 16 号文档里因为"logo 设计，不算界面设计"进了落榜表（当时 9,584 星），在本篇两张榜上都是第 2 名。

## 12. 难点与现实差异

1. **名字和内容对不上，读了 SKILL.md 才能定。** 第一轮差点排错两处：Anthropic 的 brand-guidelines 有 20.9 万星，名字正对"品牌规范"，内容却是套用 Anthropic 自家品牌；反过来 ui-ux-pro-max 仓库里的 design 名字很泛，却带着目前找到的最完整的一份"行业 → 风格、颜色、符号"的对照表 ✔。
2. **有两条技术路线，选之前要想清楚。** 一条是让 agent 用代码画 SVG：kaankiziltug、neonwatty、fatihaydost 都是，不挑模型，文件是真矢量，结果可审计。另一条靠出图模型：s1dashu、ziguishian、SpaceZephyr，风格更丰富，但拿到的是位图。zstvns 的 logo-design 里有一句提醒，原文是 "An image model's 'SVG' or transparent PNG (Nano Banana 3's included) is raster inside"，所以它要求把生成结果描摹成矢量 ✔。
3. **星数多数不是 Logo 技能挣来的。** 第一张榜的第 1、4、6、7 名都是大合集，星数是整个仓库的；把它们拿掉，独立仓库的顺序是 kaankiziltug、s1dashu、op7418、fatihaydost、neonwatty、ziguishian ✔。
4. **文档型和出图型是两种东西。** arnabbagxd 出的是简报和规范文档；rampstackco 出的是带规格的方案文件，样机可出图也可画示意图 ✔。它们适合"先把方向定下来"，不适合"直接要一张图"，这一点是判断。
5. **"怎么和主题匹配"有三种做法，回答的不是同一个问题。** 查表回答"这个行业通常用什么"；方法回答"怎么从这份简报一步步推出来"；原则回答"怎么判断推出来的东西站不站得住"。只装查表，容易做成行业平均数；只装原则，agent 没有起稿的材料。这是主笔读了 §7 之后的判断。
6. **联想表被三个技能降了级。** kaankiziltug、fatihaydost、meodai 都写了"颜色联想不是规则"；fatihaydost 还给每条规则标了证据强度。查表型的 design 和 cxancher，主笔在读到的部分里没有看到类似的提醒 ○。两派并存，用的时候要知道自己用的是哪一派。
7. **图案的规则比颜色薄得多。** 颜色有 55 个行业的表、12 种原型的默认值；图案只有科技类的图案对照和"从标志派生"的规则，没有按行业查图案的表 ✔。
8. **平台绑定。** scenario-brand-kit 离开 Scenario 的 MCP 用不了；amirmushichge 的技能写着为 Lovart Agent 优化；ziguishian 依赖 agent 自带的出图能力 ✔。
9. **许可证要自己看。** op7418（README 写 MIT，没有许可证文件）、ziguishian（README 还是模板文字）、SpaceZephyr（徽章写 MIT，API 没识别到）三个仓库，GitHub 的 API 都没有给出许可证 ✔。纹样图录 dososo 是 CC BY-NC 4.0，不能商用 ✔。拿去复用或商用之前要自己确认。
10. **这是一个今年的新品类。** 第一张榜涉及 10 个仓库，除 ui-ux-pro-max（2025-11 建仓）外，其余 9 个都建于 2026 年 2 月到 10 月之间；op7418 和 ziguishian 已经半年以上没有推送 ✔。第 11 名起都在 210 星以下，中文项目的星数普遍更低（见 §13）✔。

## 13. 中国特殊情况

1. **中文关键词在 GitHub 上基本搜不到。** "VI设计 skill"、"品牌视觉 skill"、"品牌手册 skill"、"品牌识别 skill"、"商标设计 skill"、"品牌全案 skill"、"吉祥物 skill" 七组查询全部为空，"CI VI 设计" 也是空的 ✔。第二轮的 "图案 skill"、"辅助图形 skill"、"品牌调性 skill"、"品牌风格 skill"、"品牌个性 skill"、"品牌原型 skill"、"情绪板 skill" 也全部为空 ✔。中文作者的项目最后都是靠英文词和 topic 找到的。
2. **"VI" 是个歧义缩写。** 搜 "VI skill" 和 "vi-skill"，前几名是视频剪辑和"视觉"类技能（最高的是 4,015 星的视频技能合集），没有一个是 VI 设计；搜 "视觉识别 skill" 出来的是 OCR 和图像识别技能；搜 "CI design skill" 出来的是电路设计和赫尔辛基设计系统 ✔。所以英文里也得用全称 visual identity 或 brand identity。
3. **点名支持国产 agent 的不多。** s1dashu 的 README 写了支持 Codex、Coze、豆包、YouMind、Manus、Gemini Apps、Replit Agent，并且说没有这些 agent 也可以去官网直接下载现成的 ✔。genapohub/graphic-design-guide（13 星）的描述写的是"平面设计师方案产出指南……产出品牌VI / 营销物料 / 色彩体系 / 字体方案 / 版权检查"，兼容 WorkBuddy、Codex、Trae ✔（仓库描述）。
4. **出图模型是硬门槛。** 靠出图模型的技能里，s1dashu 首选 GPT Image 2，也接受 Seedance 5.0 Pro；op7418 和 SpaceZephyr 要 Gemini API key ✔。这些模型在国内能不能直接用，主笔没有核实。代码画 SVG 的三个（kaankiziltug、neonwatty、fatihaydost）不依赖出图模型，只要 agent 会写 SVG 就能试，这是判断。
5. **中文项目星数低，但有几个值得看。** webkubor/logo-brand-designer（68 星，带离线评审页）、fucha1122/minimalist-bw-logo-skill（68 星）、xianyu110/brand-ip-kit-skills（8 星，12 个技能）、yancyfeng999-star/luer-visual-design-skill（8 星，给 Hermes Agent 写的，含 VI 规范执行）✔。另有 dan-cube 的 danlogo 系列（混凝土、几何模块、徕卡风格等四个仓库）和 lqd416741359-boop/brand-vi-studio-（咖啡 VI 的 Codex 技能），检索结果里都是 0 星，主笔只看到检索摘要 ○。
6. **想要"VI 长什么样"的样本，GitHub 上有现成的。** tjuse/tju-vis（164 星）是天津大学的视觉形象识别系统，wanzhenchn/Visual_Identity_System_Chinese_University（82 星）收集了中国双一流大学的视觉形象识别系统 ✔。它们不是技能，但可以当参照。
7. **中国风主题的配色，有专门的技能，但都很小。** esyion/china-color-palette（17 星，MIT，最后推送 2026-10-20）：526 色的传统色库；触发场景包括朝代（汉唐宋明清）、节日（春节、中秋、端午）、器物（青瓷、景泰蓝、漆器、丝绸）、汉服、文创、茶馆空间、品牌包装；选色"从角色出发，不从名头出发"，一个方案 3–5 个色，必须覆盖底色、主色或辅色、文字色；可以直接用预设起稿，例如 `--from-preset 宋代淡雅`；输出带 HEX、RGB、CMYK、五行归属、文化说明、面积占比和 WCAG 对比度，色值由脚本从色库取，不估算 ✔。同类的还有 jianshu-ai/chinese-traditional-color-palette（0 星）、Ee1ex/elx-cncolor（0 星，从色卡图取传统色名）✔（仓库描述）。
8. **中式美学的"判定"和"俗套检测"，有技能在做。** hanjun88/chinese-aesthetic-skill（0 星，MIT）自称 10 个可执行引擎：判定"这个设计为什么是中国的"、检测国潮 / 古装 / 仿古 / AI 国风俗套、生成五方正色与"君臣佐使"配色等；从描述看偏向空间、建筑和三维场景 ✔（仓库描述）。仓库里另有 21 个开发流程用的技能，容易数混 ✔。
9. **纹样只有素材，没有成气候的技能。** dososo 的图录是 375 星但不能商用；quietstudio-pro 的 104 个可平铺图案是 CC-BY-4.0；husanle/bronze-pattern-design-skill（0 星）做青铜纹样的识别、重绘和应用；42-ghx/photo-to-ornament-workflow（3 星）把照片转成纹样 ✔（仓库描述）。用"超级符号 skill""辅助图形 skill"两组词搜，结果都是空的 ✔。

## 14. 未能核实的部分

1. **成品质量没有实测。** 主笔没有运行任何一个技能，所有"做得怎么样"都来自 README 的自述和示例图。
2. **各技能给的规则准不准，没有验证。** 例如"医疗行业避免红色"是技能作者的经验，主笔没有找行业标准或研究来对照。
3. **fatihaydost 引的研究没有逐篇核对。** 它在 color.md 里引了多篇论文（主笔读到的部分有五篇）来支撑"颜色是最弱的识别资产""联想不构成理由"等结论，主笔只确认了引文存在，没有打开论文。
4. **出图效果取决于模型。** 同一份技能配不同的出图模型，结果差别多大，没有数据。
5. **Scenario 的费用**、各出图模型在国内的可达性，都没有核实。
6. **inkloom 的 fork 数为什么几乎等于星数**，没有查到原因；film-dna 建仓当天 82 星对 43 个 fork，也没有查。
7. **cofoundy 是否注明了技能来自 arnabbagxd**，只看到提交说明里的 "absorb … 13 brand skills (MIT)"，没有读它的 README 和致谢。
8. **rampstack.co 写 103 个技能、README 写 110 个**，差异的原因没有查。
9. **星数增长的时间分布**，接口取不到。
10. **有几份文件只读了一部分**：rampstackco 的 12 份原型文件只读了"奢华考究"一份，18 份行业文件只读了教育科技一份；ui-ux-pro-max 的 55 行行业表只看了前 30 个行业名和前两行的内容，色彩心理一份只读了开头；cxancher 的技能只读了标题和开头；kaankiziltug 的 color.md 读了标题和联想表，其余几节没有逐行读；ui-ux-pro-max 仓库里 brand 技能只读了元信息和参考资料清单；designway.md 和 visualskills.dev 两个网站只取了标题和描述。
11. **有几份内容没读到**：threerocks 和 op7418/guizang-yingzao-skill 的 SKILL.md，接口没有返回内容，只读了 README；bitjaru/styleseed 的配色规则、huashu-design 东亚风格的具体内容没有读。
12. **§13 第 5 条末尾提到的两组仓库**只来自检索摘要，没有用 API 复核。

## 15. 附：用过的搜索词

**第一轮（94 组，有效 93 组）**

- **英文关键词（43 组）**：logo skill；logo design skill；logo-design-skill；logo claude code skill；logo codex skill；logo generator skill；logo svg skill；logo skill claude；ip logo skill；LOGO skill；VI design skill；VI skill；vi-skill；brand design skill；branding skill；brand skill；brand identity；brand identity skill；brand identity claude code；visual identity；visual identity skill；visual identity claude code；brand guidelines skill；brandbook；brandbook skill；brand book skill；brand-book skill；brand manual skill；brand kit skill；brandkit skill；identity design skill；identity system skill；corporate identity skill；CI design skill；VIS design skill；wordmark skill；brandmark skill；monogram skill；rebranding skill；mascot skill；ip mascot skill；figma skill logo；figma brand skill。
- **中文关键词（24 组）**：品牌设计 skill；VI设计 skill；logo设计 skill；标志设计 skill；品牌手册 skill；CI VI 设计；品牌视觉 skill；IP形象 skill；吉祥物 skill；品牌识别 skill；商标设计 skill；品牌全案 skill；视觉识别 skill；CIS skill；品牌形象 skill；生成 logo skill；logo 生成 skill；品牌 codex skill；品牌 VI；标志 skill claude；手册 skill brand；品牌手册；VI 设计；LOGO 设计。
- **topic（18 个）**：logo-design；branding；brand-identity；visual-identity；brand-guidelines；logo；brand-design；vi-design；identity-design；brandbook；brand-book；design-skills；ip-design；mascot；ip-mascot；brand-system；corporate-identity；vis。
- **星数门槛（6 组）**：logo skill stars:>20；brand skill stars:>20；branding skill stars:>20；identity skill stars:>15；品牌 skill stars:>5；logo stars:>100 skill。
- **作者（3 个）**：kaankiziltug；ziguishian；anthropics/skills（这一组写法不对，GitHub 报错）。

**第二轮（84 组，全部有效）**

- **英文关键词（40 组）**：color palette skill；color skill claude code；color psychology skill；brand colors skill；color system skill；palette generator skill；color theory skill；pattern design skill；seamless pattern skill；pattern skill claude code；visual direction skill；art direction skill；creative direction skill；moodboard skill；brand personality skill；brand archetype skill；visual language skill；font pairing skill；iconography skill；illustration style skill；design tokens skill brand；typography skill brand；brand pattern skill；graphic motif skill；brand symbol skill；pattern system skill brand；brand imagery skill；japanese traditional color skill；traditional color skill；color harmony skill；brand mood skill；aesthetic brief skill；design direction skill；visual identity guidelines skill；brand look skill；chinese pattern skill；traditional pattern skill；chinese aesthetic skill；dunhuang skill；motif skill design。
- **英文关键词加限定（4 组）**：color skill stars:>20；palette skill stars:>20；pattern skill stars:>20；color skill in:name,description stars:>30。
- **中文关键词（28 组）**：配色 skill；色彩 skill；颜色 skill；配色方案 skill；色彩搭配 skill；中国色 skill；传统色 skill；图案 skill；纹样 skill；国潮 skill；视觉方向 skill；艺术指导 skill；情绪板 skill；品牌个性 skill；品牌原型 skill；字体搭配 skill；配色 agent skill；色彩 claude skill；传统纹样 skill；中国传统文化 skill 设计；辅助图形 skill；超级符号 skill；视觉符号 skill；色彩心理 skill；五行 配色 skill；品牌调性 skill；品牌风格 skill；配色 skill stars:>10。
- **topic（12 个）**：color-palette；palettes；color-psychology；art-direction；creative-direction；moodboard；design-tokens；pattern-design；patterns；seamless-pattern；chinese-culture；traditional-chinese。

两轮合计 178 组。带 topic 的结果里混有大量同名的软件工程主题（"设计模式""设计 token"），要人工剔除；"pattern" 一词在 GitHub 上几乎全被代码设计模式占用，图案类技能是靠中文词和 "chinese-culture" 这个 topic 找到的。
