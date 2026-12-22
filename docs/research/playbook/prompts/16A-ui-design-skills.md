# 子代理提示词 · 16-A UI 设计类 Agent Skill Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [16 文档](../../16-ui-design-skills-and-style-resources.md) §3–§5；2 个子代理并行之一 |
| 返回 | 64 次工具调用，约 10.7 分钟，宿主统计 3,594,995 token——10 个里最贵的一个 |
| 主笔复核 | 它报的 30 个仓库用 `02` 脚本逐一取数，星数、fork、推送日期、许可证都对得上（同日相差 2–7 星）；读了 8 个技能的 SKILL.md 或 README；另跑 20 组搜索补漏 |
| 主笔改了什么 | 它漏了 awesome-design-md（142,289 星）等仓库，已补进风格参考榜；stitch-skills 实有 16 个 SKILL.md（它写 11 个）；删去只来自搜索摘要的"社区公认四强"；huashu-design 的所有者拼写更正为 alchaincyf。详见 16 文档 §8 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做 AI use case 调研，本轮题目是 UI 设计。用户想两件事：(1) 做 UI 设计用的 Agent Skill 排 Top 10；(2) 他不了解设计风格，想知道哪些 Skill 里自带风格清单或参考图。你负责第 (1) 件和第 (2) 件里"仓库"的部分；网站由另一个子代理负责。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方仓库的代码。工作区里 docs/research/playbook/ 下的脚本是主笔写的只读调研脚本，可以运行，用法见该目录的 README.md。
2. 星数必须用 GitHub API 取精确整数，并同时取 fork 数。可以直接用现成脚本：
   `docs/research/playbook/02_verify_repos.sh OWNER/REPO ...`（给出星数、fork、星/fork 比、归档、许可证、描述；加 `RATIO_WARN=50` 会标出比例异常）
   `docs/research/playbook/01_github_search.sh "关键词"`（发现候选）
   `docs/research/playbook/03_read_readme.sh head|outline|grep|full OWNER/REPO`
   GitHub 搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒。
3. shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`。
4. 读 SKILL.md：先 `gh api repos/OWNER/REPO/contents --jq '.[].name'` 看目录，找到 SKILL.md 后用 `gh api -H "Accept: application/vnd.github.raw" repos/OWNER/REPO/contents/路径/SKILL.md | head -120`。超过 512KB 的文件会被截断，需要时改走 blob 接口（见 playbook/lib.sh 的 readme_full）。README 同理。
5. WebSearch 最多 3 次（可能限流 429，遇到就等 30 秒再试一次，仍失败就注明）。不要调用 mcp__web_reader__webReader。
6. 证据标注：`✔` = 你亲自通过 API 读到数据或文件内容；`○` = 只来自搜索摘要；`?` = 未核实。不得编造星数、日期、URL、文件内容。
7. 最终报告用中文，正文不超过 800 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目 A：UI 设计类 Agent Skill Top 10（按星数）
口径：仓库的核心是一个或一组 SKILL.md 形式的技能，用途是 UI / UX / 视觉 / 前端界面设计——界面生成、审美判断、设计评审、配色 / 字体 / 间距 / 设计 token、组件生成、Figma 对接、设计风格参考。
- 排除并"另列"：纯组件库（shadcn/ui、daisyUI 这类）、纯设计系统、通用前端开发技能（例如只讲 React 最佳实践的）、MCP 服务器和工具（不是 Skill 的）。
- 大仓库里的子技能怎么算：如果某仓库是一组技能的合集（如 anthropics/skills、vercel-labs/agent-skills、addyosmani/agent-skills），把其中与 UI 设计直接相关的单个技能列出来（技能名 + 所在仓库 + 仓库星数），并在表里注明"合集中的子技能"；合集本身的星数只算一次，不重复占位。主笔需要你明确：榜单每一行到底对应"独立仓库"还是"合集里的一个子技能"。
- 做法：至少 15 组搜索，中英文都要。例如：ui skill、design skill、ui ux skill、frontend design skill、web design skill、design review skill、figma skill、design tokens skill、shadcn skill、aesthetic skill、taste skill、设计 技能、UI 设计 skill、Claude Code 设计。也试 topic：agent-skills、claude-skills、ui-ux、design-system，以及 topic 组合（如 `--topic agent-skills --topic design`）。
- 值得逐个核对的线索（不要凭记忆下结论，用 API 确认是否存在、星数多少）：Leonxlnx/taste-skill、pbakaus/impeccable、anthropics/skills（看 frontend-design、canvas-design、theme-factory、brand-guidelines 这几个子技能）、vercel-labs/agent-skills、addyosmani/agent-skills、nextlevelbuilder/ui-ux-pro-max-skill、bergside/awesome-design-skills、google-labs-code 下的 stitch 相关技能仓库、shadcn-ui/ui 里是否有 skill、21st.dev 的 magic 相关仓库、GLips/Figma-Context-MCP（属 MCP，应另列）、onlook-dev/onlook（不是 Skill，应另列）。你也可以补充别的。
- 对 Top 10 的每一行，读它的 SKILL.md（或 README）前 120 行，回答三件事：(a) 它具体做什么；(b) 里面有没有内置的风格清单、风格说明或参考图——如果有，把风格名称原样摘出来（这一项对用户最重要，务必忠于原文）；(c) 支持哪些 agent、是否有可运行的检查（例如在浏览器里截图核对）。

## 题目 B："风格参考"类仓库子榜（≤8 行）
口径：仓库的主要价值是给出设计风格的目录、样例或可调参数——风格图库、设计 token 主题集、面向 agent 的设计风格库、设计系统样例集。按星数排。

## 报告格式
1. 题目 A，Top 10 表格：排名｜技能名 + 仓库全名（写明"独立仓库"或"合集中的子技能"）｜Stars｜forks｜最后推送｜许可证｜它做什么｜是否内置风格清单 / 参考图（有则摘风格名）｜支持哪些 agent 与检查方式｜标注
2. 题目 B 子榜表格：排名｜仓库全名｜Stars｜forks｜最后推送｜许可证｜有什么风格或样例｜标注
3. "落榜但值得知道 / 另列"（≤8 个，写明为什么另列）
4. "口径与排除"（3–5 条）
5. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **第一次让子代理直接用 playbook 脚本。** 前两轮的提示词里，规则写的是"用 `gh api` 取精确整数"和一堆 zsh、jq 的注意事项。这一轮改成"可以直接用现成脚本"，并把脚本路径和输出含义写进规则 2。结果：它报的 30 个仓库的数字与主笔复核对得上。脚本把之前靠人记的坑固定下来了。
- **"合集中的子技能怎么算"是事先约定的口径。** Anthropic、Vercel、Addy Osmani 的仓库都是几十个技能的合集，不给口径的话，同一个仓库可能占好几行，或者子代理自己挑一个代表、不说明是哪个。所以要求它在表里写明每一行是"独立仓库"还是"合集里的子技能"。
- **它漏掉大仓库，原因在提示词，不在执行。** 142,289 星的 awesome-design-md 没进它的子榜。主笔的推断（没有做对照验证）：提示词里的搜索词和候选线索全部围绕 "skill" 一词，而这类仓库叫 DESIGN.md，是另一个词。下一轮的写法应该是：先让子代理"列出这个题目下可能用的几种叫法"，再分头搜。
- **"社区公认四强"这种话是提示词招来的。** 提示词没有要求它做行业判断，但它用了 3 次 WebSearch 做交叉验证，带回一条只有搜索摘要支撑的说法。规则 6 的证据标注起了作用：它自己标了 `○`，主笔直接删掉。
- **它为什么最贵。** 64 次调用、约 359 万 token。主笔的推断：它读了多个大仓库的目录树和 SKILL.md（impeccable 的根目录就有 40 多个条目），又做了 27 组搜索；每读一个文件，之前读过的内容都会再进一次上下文。这和 15 文档 §2.4 讲的"输出要小"是同一件事——提示词里只限制了它读"前 120 行"，没有限制它读多少个文件。
