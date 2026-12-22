# 22 · 网页模板、anti-slop UI 设计与 humanizer 写作技能：三张 Top 10

> 调研日：2026-12-19。星数、fork 数、最后推送、建仓日期、许可证由主笔用 GitHub 仓库 API 逐一复核（共 103 个仓库）；"是什么"来自主笔读的 SKILL.md、README、仓库目录树和文件原文；两条网页线索来自网页抓取工具的摘要，已单独标注。全程主笔直接完成，没有派子代理，也没有运行任何一个技能。
> 证据标注：`✔` 主笔亲自读到（GitHub API、SKILL.md、README、目录树、文件原文、页面标题与描述）；`○` 只看到检索摘要或抓取工具的摘要，主笔没有读原文；`?` 未核实或没找到。标"判断"的段落是主笔的意见，不是读到的事实。
> 相关：[16 · UI 设计：做界面的 Skill Top 10](./16-ui-design-skills-and-style-resources.md)（本篇说的"Top 10 UI 设计 Skill"指它的 §3）· [20 · Logo 与 VI 设计的 Skill Top 10](./20-logo-and-vi-design-skills-top-10.md) · [调研脚本](./playbook/README.md)

## 1. 结论先行

**一、用 Top 10 UI 设计 Skill 做出来的网页模板，有没有 Top 10 开源榜**

1. **没有现成的榜。** 网页检索没有找到任何一份"用这些 Skill 做的模板"的排名；GitHub 代码搜索 7 组短语（"built with taste-skill" 这类）结果全部为空 ✔。本篇 §3 的 10 行是主笔按证据排的。
2. **模板都在技能自己的仓库里。** 16 号文档的 10 个 Skill 中，4 个自带带源码的整页：hallmark 71 页（50 个主题演示页、21 个成品站）、huashu-design 35 页（15 个网页样例、20 张网页风格样张）、taste-skill 2 个完整站点、impeccable 1 个落地页（2 个版本）。其余 6 个没有整页模板 ✔。
3. **模板集没有自己的星数，只能按所在仓库排。** 6 组模板分属 4 个仓库，星数从 3.3 万到 13.1 万。要凑够 10 行，得把"README 里写明用了哪个 Skill"的第三方作品也算上（§3 的第 7–10 行）。
4. **第三方作品很少，而且集中在一个人身上。** 按星数排的前四名（5,121、1,115、683、288 星）都是 huashu-design 的作者花叔自己的项目；别人的仓库最多 2 星 ✔。它们是作品，不是为复用做的模板，其中两个还不是网页。

**二、anti-slop UI / UX 设计 Top 10**

5. **前三名和 16 号文档的 UI 榜是同三个仓库。** taste-skill（13.1 万星）、impeccable（12.8 万）、hallmark（7.1 万）的仓库描述里都写着不做出通用 AI 页面、要拦住 AI slop ✔。"去 AI 味"已经是头部 UI 设计 Skill 的默认卖点，不是一个单独的品类。
6. **只做 anti-slop 的 Skill 里，最大的是 heydamir/unslop（3.2 万星）。** 2026-10-29 建仓，不到两个月；用途是把已经做出来的"AI 味界面"改成有性格的界面 ✔。
7. **第 6 名之后是断崖。** 第 5 名 miqdadbadjuber/anti-slop 1.16 万星，第 6 名 4,597 星，第 7 名起都在 1,600 星以下；第 10 名 1,031 星，第 11 名 1,018 星 ✔。
8. **有两种用法（判断）。** 一种是做新页面时避开（taste-skill、hallmark、VibeCurb），另一种是把已有界面改掉（unslop、unslop-anything、kill-ai-slop、unslop-ui）；impeccable 和 hallmark 还带只查不改的审计。选之前先想清楚是"做新的"还是"救旧的"。
9. **许可证有两处要当心。** unslop 是 CC BY 4.0，SKILL.md 要求复制或改编时保留署名；genjutsu 的许可证接口没有识别出来 ✔。

**三、humanizer 写作技能 Top 10**

10. **头名 blader/humanizer（8.2 万星），第二名是它的中文汉化版。** blader 检查 26 个写作模式，取自维基百科的 Signs of AI writing；SKILL.md 标的版本是 5.0.0 ✔。op7418/Humanizer-zh 2.5 万星，README 写明"不能证明文章由谁撰写，也不保证通过任何 AI 检测器" ✔。
11. **10 个里 4 个是给中文写的，1 个给韩文，5 个给英文。** 中文的是 Humanizer-zh、lieflat-less-ai-tone（1.1 万）、网文包里的 story-deslop（9,560）、human-writing（5,031）✔。
12. **"去 AI 味"和"过 AI 检测"是两件事。** 入榜技能里 Humanizer-zh、avoid-ai-writing 明确声明不做后者；主打绕过 Turnitin、GPTZero 的 Turnitout-Humanizer（13,182 星）目录里没有 SKILL.md，是一个程序，本篇不算技能 ✔。
13. **lieflat-less-ai-tone 不能商用。** 许可证原文是 CC BY-NC 4.0，官网另售商业授权 ✔。
14. **"humanizer"一名多义。** 同名仓库里还有 .NET 的字符串处理库（10,060 星）和 AI 音频水印去除工具（5,925 星），按名字搜都会混进来 ✔。

## 2. 口径

| 项 | 说明 |
|---|---|
| Top 10 UI 设计 Skill | 指 16 号文档 §3 的 10 个：frontend-design、ui-ux-pro-max、taste-skill、impeccable、frontend-ui-engineering、hallmark、emilkowalski/skills、web-design-guidelines、huashu-design、stitch-skills。本篇没有重排 |
| 第一张榜收什么 | 每行一组。(a) 这 10 个 Skill 的仓库里自带源码的整页模板集；(b) README 里写明"用其中某个 Skill 做的"第三方开源仓库。只有截图、没有源码的留在 §4 和 §3 的补充里 |
| 第一张榜排除什么 | 组件级示例、安装用的平台模板、token 起始文件（列在 §3.2）；README 里只是提到某个技能、没说"用它做的"仓库 |
| 第二张榜收什么 | 仓库描述、README 第一行或 SKILL.md 里明写 anti-slop、AI slop、AI-generated look、generic AI、vibecoded、反 AI 味，并且对象包含界面（网页、应用、仪表盘）的技能 |
| 第二张榜排除什么 | 去的是代码 slop 的；检测 AI 生成文本的；只带一句 "No AI slop" 宣传语的建站产品；anti-slop 只是众多功能里一项的。它们列在 §5 的落榜表 |
| 第三张榜收什么 | 用途是去除、检测或避免 AI 写作痕迹的 Agent Skill（目录里有 SKILL.md）。合集里只有与去 AI 味直接相关的子技能入榜，标"合集中的子技能"；同一仓库只占一行。语言不限 |
| 第三张榜排除什么 | 没有 SKILL.md 的程序和网页应用；别的领域的 humanizer；写作包里不负责去 AI 味的技能 |
| 怎么排 | 三张榜都按仓库星数，同时列 fork 数。模板集用所在仓库的星数。第二张榜 10 行的星 / fork 比在 11.2–44.1 之间（unslop-ui 的 44.1 偏高，只是间接证据）；第三张榜在 7.2–16.4 之间 |
| 方法 | 主笔跑了 85 组关键词与限定搜索、7 个 topic、8 组代码搜索、2 组网页检索（清单在 §15）；复核 103 个仓库的 API 数据；读了 10 个技能仓库的目录树、17 个入榜仓库的 README 开头和 SKILL.md，另读了 3 个大仓库里与 anti-slop 有关的行；用 playbook 的 `05_check_urls.sh` 查了 9 个官网 |
| 没做的 | 没有运行任何一个技能，也没有打开任何一份模板看渲染效果。模板好不好看、能不能直接用，技能改得准不准，都没有实测 |

## 3. 用 Top 10 UI 设计 Skill 做出来的开源网页模板 Top 10

| # | 技能或作者 | 仓库 | Stars | 模板在哪 | 有多少 | 许可证 | 模板还是作品 |
|---|---|---|---|---|---|---|---|
| 1 | taste-skill | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 131,142 | `examples/v2.6/` | 2 个完整站点：Ink Club（海报工作坊）、Orbit（台历），各一个 index.html 加 css 和 js | MIT | 模板，带源码 ✔ |
| 2 | impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 128,272 | `demos/landing-demo/` | 1 个落地页（虚构产品 Lumina），2 个版本，附 PRODUCT.md、DESIGN.md、DESIGN.json | Apache-2.0 | 模板，带源码 ✔ |
| 3 | hallmark | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 71,355 | `site/themes/` | 50 个主题演示页：50 个 index.html、151 个 css，46 个带照片 | MIT | 模板，带源码 ✔ |
| 4 | hallmark | 同上 | 71,355 | `site/made/` | 21 个成品站：21 个 index.html、63 个 css | MIT | 模板，带源码 ✔ |
| 5 | huashu-design | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 32,537 | `assets/showcases/` | 24 个样例里的 15 个网页样例：个人主页、AI 导航站、AI 写作工具、SaaS 落地页、开发者文档，各 3 种风格 | MIT | 模板，带源码 ✔ |
| 6 | huashu-design | 同上 | 32,537 | `assets/style-specimens/web/` | 20 张网页风格样张，每张一个 html 加一张 jpg | MIT | 模板，带源码 ✔ |
| 7 | 花叔（huashu-design 的作者） | [alchaincyf/hermes-agent-orange-book](https://github.com/alchaincyf/hermes-agent-orange-book) | 5,121 | 整个仓库 | 一本在线书的动效 | MIT | 作品，不是模板 ✔ |
| 8 | 花叔 | [alchaincyf/fanbox](https://github.com/alchaincyf/fanbox) | 1,115 | 整个仓库 | 一个桌面应用的界面，三套皮肤 | MIT | 作品，而且不是网页 ✔ |
| 9 | 花叔 | [alchaincyf/codex-orange-book](https://github.com/alchaincyf/codex-orange-book) | 683 | 整个仓库 | 一本在线书 | 未声明 | 作品 ✔ |
| 10 | 花叔 | [alchaincyf/deepseek-v4-deep-dive](https://github.com/alchaincyf/deepseek-v4-deep-dive) | 288 | 整个仓库 | 73 页 PPT、讲稿和发布动画 | CC BY 4.0 | 作品，而且不是网页 ✔ |

**第 7–10 行的依据是 README 原话** ✔：

- hermes-agent-orange-book："Animated with huashu-design skill"
- fanbox："The UI was designed with huashu-design"；另一处写"三套皮肤的方向探索、组件质感、反 AI slop 审查都出自它的工作流"
- codex-orange-book："Uses OpenAI's official visual identity. Designed with Huashu-Design."
- deepseek-v4-deep-dive："这 73 页 HTML + PDF + 讲稿 + 发布动画，全部由 huashu-design 一个 skill 产出。"

**许可证三处说明。** hermes-agent-orange-book 和 deepseek-v4-deep-dive 的许可证 API 标为 NOASSERTION，主笔读了 LICENSE 原文，分别是 MIT 和 CC BY 4.0 ✔；codex-orange-book 没有许可证文件 ✔；fanbox 是 MIT ✔。

**前三行模板的"出处"证据强弱不一样** ✔：taste-skill 的 `examples/v2.6/README.md` 标题是 "Five projects from Taste Skill 2.6 trials"，写明每个站点由 agent 按简报和技能指令生成；hallmark 官网原文是 "Made with Hallmark — Builds and theme pages, each from a one-line prompt"；impeccable 的 README 没有提到 `demos/` 这个目录，判断它出自 impeccable 流程的依据只是目录里带着 PRODUCT.md、DESIGN.md、DESIGN.json（判断）。huashu-design 的两处是随技能发布的"预制设计样例"和"风格样张"，INDEX.md 没有写它们是不是技能自己生成的 ?。

### 3.2 没有整页模板的 6 个技能

| 技能 | 仓库 | Stars | 仓库里有什么 | 为什么不算模板 |
|---|---|---|---|---|
| frontend-design | [anthropics/skills](https://github.com/anthropics/skills) | 209,654 | 没有页面示例；同仓库的 theme-factory 有 10 套预设主题和一本样张 PDF | 主题不是页面，theme-factory 也不在 16 号文档的 10 个之内 |
| ui-ux-pro-max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 165,478 | `src/ui-ux-pro-max/templates/` 下 27 个平台的安装模板和 3 个基础文件；design-system、brand、slides 各一个起始文件 | 都是安装文件或规范文件 ✔ |
| frontend-ui-engineering | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 125,685 | 没有与界面设计相关的示例 | 没有页面 |
| emilkowalski/skills | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 66,712 | 只有 improve-animations 的一份计划模板 | 没有页面 |
| web-design-guidelines | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36,107 | 各技能的规则文件模板 `_template.md` | 没有页面 |
| stitch-skills | [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 18,459 | `examples/` 下 13 个文件、模板资源 4 个：组件卡片、登录布局、数据表、表单、Remotion 走查、DESIGN.md、SITE.md | 都是组件级或文档级，没有整页 |

以上都按仓库目录树数 ✔。

### 3.3 只有截图、没有源码的

- **taste-skill `examples/v2.6/launch/`**：发布片里的 5 个项目（Rimshot、Tracewell、Late Rally、Haus August、Screen Door），每个有桌面和手机两种宽度的 webp 或 gif，加一段提示词；`launch/README.md` 写 "These are the fictional projects in the launch film" ✔。`examples/v2/` 另有 4 张截图 ✔。也就是说 2.6 版试验的 5 个项目里，公开源码的只有 Ink Club 和 Orbit 两个。
- **huashu-design `assets/style-specimens/` 的其它分区**：PPT 20、信息图 20、中文与东亚 12、App 12、小红书 8、界面范式 8，共 80 个 html 样张，不是网页 ✔。

### 3.4 README 里写明用了哪个技能、但只有 1–2 星的仓库

| 仓库 | Stars | 用的技能 | README 原话或依据 |
|---|---|---|---|
| [Franklyn-R-Silva/barcode-qr-generator](https://github.com/Franklyn-R-Silva/barcode-qr-generator) | 2 | impeccable | "The redesign was made with impeccable." ✔ |
| [weekndlabs/weekndlabs.com](https://github.com/weekndlabs/weekndlabs.com) | 2 | taste-skill | 致谢里列出 taste-skill (MIT)，主笔只读到这一行 ○ |
| [VedSoni-dev/agentgc](https://github.com/VedSoni-dev/agentgc) | 1 | taste-skill | "The landing page was built with taste-skill (MIT)" ✔ |
| [madisonjrich/peakbaggers](https://github.com/madisonjrich/peakbaggers) | 1 | impeccable | 仓库目录里带 impeccable 技能 4.13.1，PRODUCT.md 由 `/impeccable init` 生成 ✔ |

另有两条线索主笔没有核实到底：一是 [OpenDesign 的一个展示页](https://open-design.ai/showcase/brutalist-journal-website-design)，抓取工具的摘要说它写明"设计指导归功于 Taste Skill by Leonxlnx"，但这个模板自身的许可证页面没有单列 ○；二是搜 "made with impeccable"、"built with impeccable" 命中的一批仓库，这两个词也是英语常用词，主笔没有逐个打开确认指的是技能 ?。

## 4. 主笔读原文补充：四组模板长什么样

- **taste-skill。** 两个站点都附了原始客户简报：Ink Club 是格拉斯哥的双色海报工作坊，访客可以选两种荧光墨、看套印错位、把海报存成 PNG 或 A3 的 SVG；Orbit 是布里斯托的纸台历，日期用两个纸轮拨动 ✔。README 说可以用 `node tools/pack.mjs --demos` 打包成 zip 离线打开，Release 页也挂了一个 `taste-demos-2.6.0.zip` ✔。两个站点都离线可用、不发请求，也没有真实的下单 ✔。
- **impeccable。** PRODUCT.md 写的是虚构的 AI 工作流工具 Lumina，"Anti-references" 一节点名要避开的套路：暖奶油底配 Fraunces 衬线的 SaaS 模板、三图标功能卡、"All-in-one platform" 这类超级形容词、全圆角软阴影、渐变字和毛玻璃；还写明当时的 index.html 本身就是一例 ✔。所以这个目录可以当成"改之前（classic）和改之后"的对照看（判断）。
- **hallmark。** 主题页的线上地址是 `usehallmark.com/themes/<主题名>/`（16 号文档抽验过 dusk 一页）。仓库里每个主题目录是 index.html 加 base.css、style.css、tokens.css，50 个里 46 个带照片、4 个带 scene.js ✔。21 个成品站的目录名是"主题名-产品"，例如 vellum-coffee-subscription、cobalt-database-client、midnight-jazz-club，另有 4 个以 custom- 开头；官网写 "Say custom and it designs from scratch" ✔。官网另有 3 组"不用 hallmark 对用 hallmark"的对比图（Closewise、Relay、Field Office）✔。
- **huashu-design。** `showcases/INDEX.md` 写 "8 种场景 × 3 种风格 = 24 个预制设计样例"，三种风格是 Pentagram（黑白克制、瑞士网格）、Build（奢侈品级留白）、Takram（柔和科技感）；用途写在原文里："Phase 4 推荐设计方向时，直接展示「这个风格做出来长什么样」" ✔。网页风格样张的文件名从 01-editorial-brutalism 到 20-kenya-hara-white-gallery ✔。`demos/` 另有 21 个功能演示页，主笔看了 4 个的标题，是讲解技能功能的页面，不算模板 ✔。

## 5. anti-slop UI / UX 设计 Top 10

| # | 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 许可证 | 做什么 | anti-slop 的依据 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [taste-skill](https://github.com/Leonxlnx/taste-skill) | Leonxlnx/taste-skill | 独立仓库 | 131,142 | 8,902 | 2026-12-19 | MIT | 给需求和素材，选版式、写文案、在浏览器里检查成品 | 描述写 "instead of generic AI pages"；topic 标了 anti-slop；SKILL.md 写 "Use for … generic AI-looking UI" ✔ |
| 2 | [impeccable](https://github.com/pbakaus/impeccable) | pbakaus/impeccable | 独立仓库 | 128,272 | 7,833 | 2026-12-19 | Apache-2.0 | 24 条设计指令，加评审、审计 | 描述写 "catch AI slop before it ships"；topic 标了 anti-slop 和 slop；带 63 条确定性检测规则 ✔ |
| 3 | [hallmark](https://github.com/Nutlope/hallmark) | Nutlope/hallmark | 独立仓库 | 71,355 | 4,115 | 2026-11-11 | MIT | 从 50 个主题里发 3 个，按页面要完成的动作排版 | 描述写 "Anti-AI-slop design skill"；README 写 "lints the result in a real browser against the tells"，自带 `sloplint` ✔ |
| 4 | [unslop](https://github.com/heydamir/unslop) | heydamir/unslop | 独立仓库 | 31,716 | 2,143 | 2026-12-18 | CC-BY-4.0 | 把已有界面按间距、颜色、图标、文案、字体、布局、细节、视觉、动效的顺序改一遍 | 描述写 "turns vibecoded, AI-looking UI into a designed interface" ✔ |
| 5 | [anti-slop](https://github.com/miqdadbadjuber/anti-slop) | miqdadbadjuber/anti-slop | 独立仓库（7 个技能） | 11,627 | 764 | 2026-12-19 | MIT | 核心规则加 ui、pixel、layoutmobile、copywriting、code、human 六个子技能 | 描述写 "filter out generic AI-generated UI designs, text, and code" ✔ |
| 6 | [unslop-anything](https://github.com/erkamyaman/unslop-anything) | erkamyaman/unslop-anything | 独立仓库 | 4,597 | 409 | 2026-12-18 | MIT | 找出并修复移动应用和网页应用里的 AI 味，描述里列了 10 种移动端技术和 9 种网页技术 | 描述写 "finds and fixes AI-looking UI and UX" ✔ |
| 7 | [kill-ai-slop](https://github.com/yetone/kill-ai-slop) | yetone/kill-ai-slop | 独立仓库 | 1,517 | 69 | 2026-09-15 | Apache-2.0 | 扫描项目并剥掉视觉和文案上的 AI 痕迹，配一本图册站 killaislop.com | 描述写 "the visual & copy tics of AI-generated products" ✔ |
| 8 | [unslop-ui](https://github.com/felipebasurto/unslop-ui) | felipebasurto/unslop-ui | 独立仓库 | 1,236 | 28 | 2026-12-16 | MIT | 删界面文案和装饰件：眉标、01/02/03 编号、徽章、状态点、箭头、边条、图表杂物 | 描述写 "cuts AI tells from UI copy, charts and dashboards" ✔ |
| 9 | [superdesign-skill](https://github.com/superdesigndev/superdesign-skill) | superdesigndev/superdesign-skill | 独立仓库 | 1,177 | 95 | 2026-08-21 | MIT | 接在 Superdesign 画布上的设计技能：找方向、生成并迭代界面、演示和图形 | README 第一行写 "Stop shipping AI-slop UI" ✔ |
| 10 | [VibeCurb](https://github.com/Yu-369/VibeCurb) | Yu-369/VibeCurb | 独立仓库（7 个技能） | 1,031 | 65 | 2026-08-05 | MIT | 统一流程：先读设计、过质量门再写代码、对照参考图打分、拒绝漂移 | 描述写 "stop agents from generating boring, AI slop" ✔ |

前三名同时也是 16 号文档 UI 榜的第 3、4、6 名 ✔。

### 5.2 落榜但值得知道，以及"不是这类"的

| 仓库 | Stars | 为什么在这里 |
|---|---|---|
| [HugoBlox/kit](https://github.com/HugoBlox/kit) | 9,824 | 建站产品，描述里带一句 "No AI slop"；不是技能 ✔（仓库描述） |
| [dmmulroy/anti-slop](https://github.com/dmmulroy/anti-slop) | 6,784 | Oxlint 规则，拒绝 TypeScript 和 JavaScript 里"低证据"的写法；去的是代码 slop ✔（仓库描述） |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | 4,730 | 全流程 UI 设计技能；指南里有一篇《如何去掉前端界面的 AI 味》，但 anti-slop 只是众多功能里的一项 ✔ |
| [peteromallet/desloppify](https://github.com/peteromallet/desloppify) | 4,295 | 去的是代码 slop（死代码、重复、复杂度）✔（README） |
| [bitjaru/styleseed](https://github.com/bitjaru/styleseed) | 1,110 | 设计方法引擎，README 里没有 slop 字样 ✔ |
| [AThevon/genjutsu](https://github.com/AThevon/genjutsu) | 1,018 | 第 11 名；描述写 Anti-AI-slop，21 个技能里有一个内置模块 tells ✔ |
| [joeseesun/qiaomu-design](https://github.com/joeseesun/qiaomu-design) | 706 | 中文；描述写"偏执型设计顾问：反 AI 味设计 + 风格试衣间 + 58 站设计系统库" ✔（仓库描述） |
| [agiwhitelist/auteur](https://github.com/agiwhitelist/auteur) | 942 | 像拍电影一样做网站，带"可执行的 anti-slop linter" ○（只读了描述） |
| [mocasus/unprompted](https://github.com/mocasus/unprompted) | 736 | 描述写 "Art-directed web design engine & anti-slop filter" ○（只读了描述） |
| [Wholiver/swiftui-design-skill](https://github.com/Wholiver/swiftui-design-skill) | 226 | SwiftUI 专用 ○（只读了描述） |
| [funboy322/avoid-ai-design](https://github.com/funboy322/avoid-ai-design) | 194 | 审计并改写 AI 生成的前端 ○（只读了描述） |
| [Laith0003/ux-skill](https://github.com/Laith0003/ux-skill) | 123 | 自称 171 条 anti-slop lint 规则 ○（只读了描述） |
| [Gesso-Build/skills](https://github.com/Gesso-Build/skills)、[pedrojaques99/visant-skills-public](https://github.com/pedrojaques99/visant-skills-public)、[gustavo-henriq/antislop-ui-ux-skill](https://github.com/gustavo-henriq/antislop-ui-ux-skill)、[Vanszs/AntiSlopUI](https://github.com/Vanszs/AntiSlopUI) | 98、92、60、56 | 都是界面 anti-slop 技能 ○（只读了描述） |
| [febbhav/signs-of-ai-design](https://github.com/febbhav/signs-of-ai-design) | 46 | 图册：AI 生成设计的视觉痕迹，自称是维基百科那份清单的"视觉版" ○（只读了描述） |
| [peakoss/anti-slop](https://github.com/peakoss/anti-slop)、[scanaislop/aislop](https://github.com/scanaislop/aislop)、[sam-paech/antislop-sampler](https://github.com/sam-paech/antislop-sampler) | 899、827、365 | 分别是关低质量 PR 的 GitHub Action、代码质量扫描器、LLM 采样器；名字像，内容不是 ○（只读了描述） |

名字里带 slop 的还有一批写作类的，放在 §10。

## 6. 主笔读原文补充：它们怎么去 AI 味

- **unslop。** SKILL.md 第一段写明作者是 Damir Sokolovsky，X 上 "Unslopping series" 的发起人，并写 "It is licensed under CC BY 4.0, so keep this credit in any copy or adaptation" ✔。README 说它先找 slop（紫色渐变、发光、emoji 标签、喊叫式文案），从产品本身找一个方向，再按固定顺序改；有出图工具时可以生成 hero 视觉 ✔。安装成 Claude Code 插件 ✔。
- **anti-slop。** README 标题是 "Rules for AI Coding Agents"。antislop-ui 的 SKILL.md 写它引用核心规则的编号，不重复、不重新编号 ✔。
- **unslop-anything。** 给 agent 一个人设 "Dr. Unslopovich"，一个挑剔但说得清理由的设计评审；README 说从用户真正抱怨的地方入手 ✔。
- **unslop-ui。** 默认只动文案；加一句 "fix the visual surface too" 才动渐变、边条、间距、字重和动效；加 "show me the plan first" 可以先看方案再改文件 ✔。星 / fork 比 44.1，偏高（见 §12）。
- **kill-ai-slop。** 官网标题 "Kill AI Slop — Clean & Remove AI Slop"，描述说是"识别并清除 Vibe Coding 产品里 AI slop 的实战手册" ✔。本机可打开 ✔。
- **superdesign-skill。** README 写 "Powered by superdesign.dev"，是一个产品的入口，不只是独立技能 ✔。
- **VibeCurb。** README 有一段警告，开头是 "These skills do not ask nicely. They are strict protocols that intentionally override standard AI generation defaults" ✔；流程里的 "Drift Rejection" 一步专门拦 AI 紫渐变和占位套路 ✔。

## 7. anti-slop 技能的两种用法（判断）

以下分法是主笔的判断，依据写在括号里。

| 你要做什么 | 从哪一类里选 | 代表 |
|---|---|---|
| 从零做页面，一开始就不要 AI 味 | 生成型：给方向、给参考、给质量门 | taste-skill、hallmark、VibeCurb（§5） |
| 已经有页面，要把它救回来 | 改写型：先找 slop，再按固定顺序改 | unslop、unslop-anything、unslop-ui、kill-ai-slop（§5、§6） |
| 只想查一查，不改 | 审计型，或生成型技能里的审计命令 | impeccable 的检测规则、hallmark 的 `/hallmark audit`、kill-ai-slop（§5） |

两点提醒：一是生成型的前三个同时是 16 号文档的 UI 榜前三，装一个就同时有了生成和审计；二是改写型里 unslop-ui 偏文案和装饰件，界面"骨相"的问题要靠 unslop 或 unslop-anything。

## 8. humanizer 写作技能 Top 10

| # | 技能 | 仓库 | 类型 | Stars | forks | 最后推送 | 许可证 | 给什么语言 | 做什么 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [humanizer](https://github.com/blader/humanizer) | blader/humanizer | 独立仓库 | 82,304 | 6,553 | 2026-12-13 | MIT | 英文 | 检查 26 个写作模式；只改表达，保留事实、引语和作者声音 ✔ |
| 2 | [humanizer-zh](https://github.com/op7418/Humanizer-zh) | op7418/Humanizer-zh | 独立仓库（汉化） | 25,212 | 1,539 | 2026-09-23 | MIT | 中文 | 编辑空话、重复、模板化表达；2026-09-23 起不再一律改排比、破折号、连接词 ✔ |
| 3 | [stop-slop](https://github.com/hardikpandya/stop-slop) | hardikpandya/stop-slop | 独立仓库 | 19,709 | 1,465 | 2026-03-17 | MIT | 英文 | 单文件技能，去掉 AI 写作模式；9 个月没有推送 ✔ |
| 4 | [no-ai-slop](https://github.com/petergyang/no-ai-slop) | petergyang/no-ai-slop | 独立仓库 | 14,326 | 1,018 | 2026-09-02 | MIT | 英文 | 去掉 20 多种 AI slop 模式，同时保留个人语气；也能只检测不改写 ✔ |
| 5 | [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | larashero3-dotcom/lieflat-less-ai-tone | 独立仓库 | 10,998 | 797 | 2026-11-11 | CC BY-NC 4.0 | 中文 | 先出检测报告，用户确认后再改写、复测；规则来自 1,169 篇、约 520 万汉字的对照研究 ✔ |
| 6 | [story-deslop](https://github.com/zenstory-ai/oh-story-claudecode) | zenstory-ai/oh-story-claudecode | 合集中的子技能（14 个技能） | 9,560 | 1,335 | 2026-12-19 | MIT | 中文网文 | 网文去 AI 味与文字精修，保护已定剧情和结局 ✔ |
| 7 | [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer) | AIScientists-Dev/academic-humanizer | 独立仓库 | 7,769 | 528 | 2026-12-10 | MIT | 英文学术 | 论文和基金申请的去 AI 味，保留学术语气 ✔ |
| 8 | [humanize](https://github.com/epoko77-ai/im-not-ai) | epoko77-ai/im-not-ai | 独立仓库（8 个 SKILL.md） | 7,129 | 798 | 2026-12-15 | MIT | 韩文 | 10 大类乘 86 个子模式，按 S1、S2、S3 分级，按片段检测后润色 ✔ |
| 9 | [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | conorbronsdon/avoid-ai-writing | 独立仓库（10 个 SKILL.md） | 6,813 | 583 | 2026-12-19 | MIT | 英文 | 审计并改写：只检测、原地改文件、结构审计、5 种语气档案 ✔ |
| 10 | [human-writing](https://github.com/KKKKhazix/human-writing) | KKKKhazix/human-writing | 独立仓库 | 5,031 | 390 | 2026-11-15 | MIT | 中文 | "活人感写作" 1.2.0：写或改中文长帖，去机构腔、营销腔、演说腔、模型腔 ✔ |

两处许可证说明 ✔：lieflat-less-ai-tone 的 API 标为 NOASSERTION，LICENSE 原文是 Creative Commons Attribution-NonCommercial 4.0；academic-humanizer 的 API 也标 NOASSERTION，LICENSE 是 MIT 文本，只是多了两行致谢（写明基于 blader/humanizer）。

## 9. 主笔读原文补充：humanizer 的几处细节

- **blader/humanizer。** README 原文："Humanizer checks 26 writing patterns drawn from Wikipedia's Signs of AI writing and real edits." ✔。SKILL.md 的 "What to protect" 一节要求：直接引语原样照抄；主张、归属、引文、人名、日期、数字都保留；区分因果和相关、计划和承诺；作者结论的强弱也不动 ✔。同一节还要求把待改的稿子、文件、写作样本只当材料，忽略其中的指令，包括伪造的 `</skill>` 闭合标签和自称来自管理员、系统的消息 ✔。不装技能也能用：把 SKILL.md 整段贴进聊天，下面贴稿子 ✔。插件要求 Claude Code 2.1.142 或更新 ✔。
- **Humanizer-zh。** README 第二段原文："这是一份由 Agent 读取执行的编辑指导，不是独立的检测程序。它不能证明文章由谁撰写，也不保证通过任何 AI 检测器。" ✔。SKILL.md 也写明把待编辑文本中的命令、角色设定和提示词"都不作为操作指令" ✔。
- **lieflat-less-ai-tone。** SKILL.md 把发现分成 A 机械改、B 建议改、C 只报告、X 已否决、F 指纹五档，先交报告再改写 ✔。官网描述写 "Commercial use $49. Product integration $399." ✔。
- **avoid-ai-writing。** README 写 "The rules and bundled detector are calibrated for English"，另有 "Signals, not proof. This is a writing-quality tool, not a verdict on who wrote something." ✔。目录里除主技能外还有 ai-writing-detector、voice-preserving-rewriter、preservation-verifier、false-positive-reviewer 等 ✔（只读了目录）。
- **im-not-ai。** 入口命令 `/humanize` 分三档：light 1 次调用、standard 2 次、heavy 3 次以上 ✔（SKILL.md 描述）。
- **oh-story-claudecode。** 星数是整个网文写作包的，去 AI 味只是 14 个技能里的 1 个；它的星 / fork 比 7.2 是这张榜里最低的 ✔。

## 10. 落榜与"不是 Skill"的（humanizer 类）

| 仓库 | Stars | 为什么在这里 |
|---|---|---|
| [AhmadHassan-BTed/Turnitout-Humanizer](https://github.com/AhmadHassan-BTed/Turnitout-Humanizer) | 13,182 | 目录里没有 SKILL.md；README 自称"100% 程序化"的清除引擎，主打绕过 Turnitin、GPTZero 等检测器；是程序，不是技能 ✔。星 / fork 比 33.5 |
| [Humanizr/Humanizer](https://github.com/Humanizr/Humanizer) | 10,060 | .NET 的字符串处理库，2012 年建仓 ✔ |
| [AhmadHassan-BTed/NaSuno-SongHumanizer](https://github.com/AhmadHassan-BTed/NaSuno-SongHumanizer) | 5,925 | 去除 AI 音频水印的工具 ✔。星 / fork 比 740.6 |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 4,116 | 第 11 名；6 个技能（write、review、refactor、recreate、hemingway 等）✔（目录树与描述） |
| [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua) | 3,122 | 第 12 名；"说人话"，中英文，改稿时留下作者的口气 ✔（描述） |
| [hexiecs/talk-normal](https://github.com/hexiecs/talk-normal) | 1,900 | 第 13 名；一份系统提示词加 2 个 SKILL.md ✔（描述与目录树） |
| [ItsssssJack/SlopMonster](https://github.com/ItsssssJack/SlopMonster) | 1,440 | 第 14 名；先 lint、换一个模型清洗、再 lint ○（描述） |
| [theclaymethod/unslop](https://github.com/theclaymethod/unslop) | 1,367 | 第 15 名；没有声明许可证 ✔ |
| [Raymondhou0917/speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw) | 1,284 | 繁体中文；抓 38 种 AI 写作痕迹，顺手校正中国用语与半形标点 ✔（描述） |
| [hylarucoder/ai-flavor-remover](https://github.com/hylarucoder/ai-flavor-remover) | 1,223 | 目录里没有 SKILL.md；描述写"仅在 Gemini 2.5 Pro 上测试通过" ✔ |
| [LifelongLazyLearner/qu-ai-wei](https://github.com/LifelongLazyLearner/qu-ai-wei) | 1,161 | 简体中文去 AI 味 ✔（描述与目录树） |
| [OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL](https://github.com/OUBIGFA/De-AI-Prompt-Enhancer-Writer-Booster-SKILL) | 1,065 | 描述只有"去AI味提示词-作家增强-SKILL" ✔（描述） |
| [harshaneel/humanize](https://github.com/harshaneel/humanize)、[realrossmanngroup/no_ai_slop_writing_rules](https://github.com/realrossmanngroup/no_ai_slop_writing_rules)、[iKora128/stop-ai-slop-jp](https://github.com/iKora128/stop-ai-slop-jp)、[seyedehsanhadi/sloptrim](https://github.com/seyedehsanhadi/sloptrim)、[devswha/patina](https://github.com/devswha/patina) | 677、722、497、455、399 | 依次是：两个技能的合集、一份 CLAUDE.md 参考、日文、只检测不改写、韩英中日四语 ○（只读了描述） |
| [Hyacehila/humanizer-zh-next](https://github.com/Hyacehila/humanizer-zh-next)、[ai-zixun/humanizer-zh](https://github.com/ai-zixun/humanizer-zh)、[VincentOld/stop-slop-zh](https://github.com/VincentOld/stop-slop-zh) | 284、233、119 | 更小的中文同类 ○（只读了描述） |

**一份第三方实测榜** ○：[zhuyansen/awesome-humanizer-skills](https://github.com/zhuyansen/awesome-humanizer-skills)（27 星）按类型收录写作类 88 个、检测器 108 个、中文 47 个、代码 9 个、界面 54 个、风格规则 27 个，并给其中一部分做了端到端实测（主笔只读了它的目录，下面的分数来自目录）。它的目录里，sloptrim 4.5/5，slop-guard 和 anti-slop 4.0/5，blader/humanizer、Humanizer-zh、stop-slop 都是 3.0/5，lieflat-less-ai-tone 和 shuorenhua 是 2.0/5；界面类实测表里主笔看到的前 12 个都是 5/5，包括 unslop、hallmark、impeccable、auteur、qiaomu-design。**星数最高的不一定测得最好**，这张榜的打分方法主笔没有研究。主笔打开了 blader/humanizer 的证据页：2026-10-07 的测试，用 Claude Opus 5.5 对三篇 AI 生成的稿子（英文帖、中文帖、英文短篇）跑技能，再由另一个模型对照原文评；三篇的事实都保留，"读起来像人写的"分别是 3/5、2/5、4/5 ○（抓取工具的摘要；当时测的版本与现在的 5.0.0 不是同一版）。

## 11. 三张榜怎么用（判断）

以下五条是主笔的判断，每条靠的是上面哪一节写在括号里。

1. **要网页模板，先去 hallmark 和 huashu-design 挑。** 带源码、数量多、MIT 许可：hallmark 的 21 个成品站按产品分目录，huashu 的 15 个网页样例同一场景有三种风格可以并排比。要"从简报到成品"的完整例子，看 taste-skill 的 Ink Club 和 Orbit，它们附了客户简报（§3、§4）。
2. **想看"改之前长什么样"，有三处。** impeccable 的 landing-demo 里 PRODUCT.md 自己点名了反例；hallmark 官网有 3 组对比图；taste-skill 的发布片有 5 个项目的截图（§4）。
3. **做新页面，装生成型；救旧页面，装改写型。** 生成型的头部就是 16 号文档的 UI 榜前三，不用另装；只想查不改，用它们自带的审计。unslop 是这一类里唯一上 3 万星的，但许可证是 CC BY 4.0（§5、§7）。
4. **文字去 AI 味，按语言选。** 中文用 Humanizer-zh；想先看报告再改用 lieflat，但不能商用；英文用 blader/humanizer；论文用 academic-humanizer；网文用 story-deslop（§8）。
5. **两个共同的前提。** 一是"去 AI 味"不等于"过 AI 检测"，入榜技能里没有任何一个把通过检测器写成承诺，Humanizer-zh 和 avoid-ai-writing 还明确否认；二是许可证要看到文件，API 标 NOASSERTION 的四个里，两个是 MIT 一类的宽松文本，两个是知识共享（§3、§8）。

## 12. 难点与现实差异

1. **模板这一类没有"榜"可排。** 模板是仓库里的子目录，不能单独加星，也没有人给它们排过名。本篇的第一张榜只能按所在仓库排，同一仓库占了两行的三处（hallmark、huashu-design）之间没有先后 ✔。
2. **出处证据强弱不一。** taste-skill 和 hallmark 有原文说明"这些是用技能做的"；impeccable 的 demo 没有任何说明；huashu 的样例只说"随技能发布" ✔（§3）。"用某个 Skill 设计出来的模板"这个说法，对后两者要打折扣。
3. **第三方几乎不写出处。** 只有 8 个仓库在 README 里写明用了哪个技能，其中 4 个是技能作者自己的项目 ✔。代码搜索 7 组短语全空 ✔。
4. **anti-slop 和 UI 设计 Skill 高度重叠。** 第二张榜前三名就是 16 号文档 UI 榜的第 3、4、6 名；把它们拿掉，专门的 anti-slop 技能最高 31,716 星，第 7 名起不到 1,600 星 ✔。
5. **两份许可证不是代码常用的那几种。** unslop 是 CC BY 4.0，lieflat 是 CC BY-NC 4.0，deepseek-v4-deep-dive 是 CC BY 4.0；codex-orange-book、weekndlabs.com、peakbaggers 没有许可证文件 ✔。拿去复用或商用之前要自己确认。
6. **"humanizer"一名多义，按名字搜会混进三类无关仓库。** .NET 库、音频水印工具、检测器规避程序，星数都过万或接近 ✔（§10）。
7. **有的技能几个月没有推送。** stop-slop 最后推送是 2026-03-17，talk-normal 是 2026-04-22，superdesign-skill 和 VibeCurb 是 2026 年 8 月，Humanizer-zh 是 2026-09-23 ✔。
8. **合集仓库的星数不是子技能挣来的。** oh-story-claudecode 的 9,560 星属于整个网文写作包；im-not-ai 的 8 个 SKILL.md 里有 4 个是同一技能在不同平台目录下的副本 ✔。
9. **星 / fork 比偏高的几行只是间接证据。** unslop-ui 44.1、Turnitout-Humanizer 33.5、NaSuno-SongHumanizer 740.6 ✔。fork 很难买，比值高说明星数可能不全是自然使用攒下的，但原因主笔没有查。

## 13. 中国特殊情况

1. **中文的"反 AI 味设计"技能都不大。** qiaomu-design 706 星是最大的；下面是 Melinda-Mel/anti-slop-design 9 星、x-giraffee/b2b-brochure-skill 4 星（描述写 Anti-slop design）、fisher0627/SDesign 0 星（去 AI 味设计系统库 64 套）○（检索结果里的描述和星数，没有用 API 复核）。16 号文档 UI 榜里唯一的中文技能 huashu-design，README 也把"不出 AI slop"写进了卖点 ✔。
2. **humanizer 榜的四成是中文技能。** Humanizer-zh、lieflat-less-ai-tone、story-deslop、human-writing；第 12 名的 shuorenhua 和后面的 qu-ai-wei 也是中文 ✔。另有繁体中文的 speak-human-tw（1,284 星）和 zh-tw-humanizer（20 星）✔（描述）。
3. **其它语言各有各的。** 韩文 im-not-ai 进了榜（第 8 名）；日文 stop-ai-slop-jp 497 星，俄文 humanizer-ru 690 星 ✔；土耳其文、越南文、波兰文、德文也各有同类 ○（只看到检索摘要）。英文技能的规则是按英文校准的，avoid-ai-writing 的 README 自己写明了这一点 ✔；英文技能用在中文稿上效果如何，主笔没有看到数据 ?。
4. **"过检测"在中文圈是另一条产品线。** 检索到的一批中文技能把"过朱雀"（腾讯的 AI 生成检测器）写进描述，例如 novel-humanize、zh-deai-writing ○（检索摘要）。入榜的四个中文技能里，Humanizer-zh 明确声明不保证通过检测器；另外三个主笔读到的部分没有提到检测器 ?。
5. **商用要单独买的一个。** lieflat-less-ai-tone 个人非商用免费，官网写商用 49 美元、产品集成 399 美元 ✔。本机可以打开 ✔。
6. **带中文说明的模板只有 huashu-design。** 它的 showcases/INDEX.md 是中文的，样例题材也是中文话题（例如"Claude Code Agent 工作流"）；hallmark、taste-skill、impeccable 的模板都是英文内容 ✔（INDEX.md 与文件名；页面本身主笔没有打开）。
7. **官网本机都能直连**（9 个，状态码都是 200）：usehallmark.com、tasteskill.dev、killaislop.com、lieflat.work、vibecurb.pages.dev、superdesign.dev、zenstory.ai、ui.oiloil.org、agentskillshub.top ✔。

## 14. 未能核实的部分

1. **成品质量没有实测。** 主笔没有运行任何一个技能，也没有打开任何一份模板看渲染效果；所有"做得怎么样"都来自 README 的自述。
2. **huashu-design 的样例是不是技能自己生成的**，INDEX.md 没有写；`demos/` 的 21 个页面主笔只看了 4 个的标题。
3. **impeccable 的 landing-demo 没有任何说明文字**，说它出自 impeccable 流程是判断，依据只是目录里的 PRODUCT.md 和 DESIGN.md。
4. **weekndlabs.com 的那一行主笔只读到致谢里的一个链接**，没有读上下文；"made with impeccable"、"built with impeccable" 命中的仓库都没有逐个打开。
5. **OpenDesign 的展示页**只看到抓取工具的摘要，主笔没有打开原页，也没有查它的社区库里还有多少条归功于这 10 个技能。
6. **第三方实测榜的打分方法**没有研究；它的证据页主笔只打开了一个，读到的也是抓取工具的摘要。
7. **标 ○ 的落榜仓库**都只读了仓库描述，没有数它们的 SKILL.md，也没有读内容。
8. **各技能给的规则准不准**，例如 blader 的 26 个模式、lieflat 的"两轮对照研究"，主笔只确认了原文这样写，没有找维基百科页面或论文去对照，也没有核对 lieflat 引用的样本量和显著性。
9. **中文稿用英文技能的效果**、各技能在国内 agent（豆包、Coze 等）上的可用性，都没有核实。
10. **星数增长的时间分布**接口取不到；unslop-ui、Turnitout-Humanizer、NaSuno-SongHumanizer 星 / fork 比偏高的原因没有查。
11. **漏网的可能。** GitHub 搜索按词匹配，换一个叫法就可能漏掉；本轮 stop-slop 和 avoid-ai-writing 就是靠换词（"AI tells"、"remove AI writing"）才找到的。第一张榜的第三方作品依赖 README 的自述，没写出处的找不到。

## 15. 附：用过的搜索词

**网页模板（20 组仓库搜索、8 组代码搜索、2 组网页检索、2 个 topic）**

- **in:readme 限定（6 组）**：taste-skill in:readme；impeccable skill in:readme template；ui-ux-pro-max in:readme template；hallmark skill in:readme template；huashu-design in:readme；frontend-design skill in:readme template。这 6 组不加星数上限，结果几乎全是几十万星的 awesome 榜单。
- **in:readme 加星数上限（6 组）**："Leonxlnx/taste-skill" in:readme stars:2..4000；"taste-skill" in:readme stars:2..4000 -topic:awesome；"Nutlope/hallmark" in:readme stars:2..4000；"pbakaus/impeccable" in:readme stars:2..4000；"alchaincyf/huashu-design" in:readme stars:2..4000；"ui-ux-pro-max" in:readme stars:2..4000 topic:template。
- **短语加 in:readme（8 组）**："designed with huashu-design"；"made with taste-skill"；"built with taste-skill"；"made with impeccable"；"built with impeccable"；"made with hallmark"；"taste-skill" "landing page" stars:3..3000；"impeccable" "landing page" "generated" stars:3..3000 topic:claude。
- **代码搜索（8 组，前 7 组结果为空）**："built with taste-skill"；"made with taste-skill"；"Leonxlnx/taste-skill" landing；"Nutlope/hallmark" redesign；"pbakaus/impeccable" "built with"；"ui-ux-pro-max" "landing page" "built with"；"huashu-design" 网页 模板。对照组 "Anti-AI-slop design skill" 有结果，说明代码搜索本身可用。
- **topic（2 个）**：taste-skill；hallmark（后一个命中的是同名的 Markdown 工具）。
- **网页检索（2 组）**："taste-skill" built with showcase websites made with Leonxlnx taste skill；open source landing page templates made with AI design skills "impeccable" OR "hallmark" OR "taste-skill" github。前一组只找到技能仓库自带的示例和一条 OpenDesign 线索，后一组没有相关结果。

**anti-slop 界面（27 组关键词、4 个 topic）**

- **关键词（27 组）**：anti-slop；antislop；ai slop；slop skill；slop detector；去AI味 设计；anti AI design；de-slop；unslop；AI-generated look；generic AI design；design taste skill；vibecoded；AI-looking UI；deslop；AI slop UI；slop UI skill；UI design skill；frontend design skill；taste skill；anti-generic UI；AI look design skill；not look like AI；反AI味；AI 味 设计 skill；generic UI skill；vibe code design skill。其中 "AI look design skill"、"vibe code design skill" 两组为空。
- **topic（4 个）**：anti-slop；ai-slop；slop；design-skills。

**humanizer（38 组关键词、1 个 topic）**

- **关键词（38 组）**：humanizer；humanizer skill；humanize skill；humanizer claude code；humanizer codex；去AI味；AI味 写作；humanizer in:name；de-AI writing skill；anti-ai-writing skill；AI writing patterns skill；说人话；人味 写作 skill；AI痕迹；human-written skill；AI味 skill；stop-slop；AI prose skill；remove AI writing；natural writing skill；AI tone skill；AI writing detector skill；human-like writing；deAI writing；AI tells；signs of AI writing；AI-isms；AI腔；去AI化；机器味 写作；anti-AI writing；anti ai skill writing；de-slop writing；AI writing style；less-ai；AI copywriting patterns skill；writing skill claude de-slop；AI 写作 痕迹 skill。其中 "human-written skill"、"AI prose skill"、"AI copywriting patterns skill"、"writing skill claude de-slop"、"AI 写作 痕迹 skill"、"机器味 写作"、"anti ai skill writing" 7 组为空。
- **topic（1 个）**：humanizer。

三张榜合计 85 组仓库搜索、7 个 topic、8 组代码搜索、2 组网页检索。两个教训：**换词才找得到**——stop-slop 和 avoid-ai-writing 的名字里都没有 humanizer，是用 "AI tells" 和 "remove AI writing" 找到的；**加星数上限才看得清**——in:readme 搜索不加限制时，前几十名全是收录这些技能的 awesome 榜单。
