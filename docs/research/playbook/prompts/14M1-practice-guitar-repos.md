# 子代理提示词 · 14-M1 练习音乐 / 吉他弹唱仓库 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [14 文档](../../14-music-practice-guitar-ai-creation.md) §3；3 个子代理并行之一 |
| 返回 | 51 次工具调用，约 9.1 分钟，宿主统计 1,389,514 token；没用 WebSearch |
| 主笔复核 | 主榜 10 个、子榜 8 个、另列 7 个，星数与 fork 数全部一致 ✔ |
| 主笔改了什么 | 漏了同属吉他效果器的 NeuralPi（1,235 星）和 guitarix（692 星），都在提示词给的口径内——补入后原第 9、10 名顺延出榜 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题看"的 AI use case 调研，需要真实、可复核的数据。本轮题目是音乐。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要 git clone，不要安装或运行任何第三方仓库的代码。
2. 星数必须用 GitHub API 取精确整数，并同时取 fork 数：`gh api repos/OWNER/REPO --jq '[.stargazers_count,.forks_count,.full_name,.pushed_at[0:10],.created_at[0:10],.archived,(.license.spdx_id // "none"),(.description // "")]|@tsv'`。发现候选：`gh search repos '关键词' --sort stars --limit 15 --json fullName,stargazersCount,description,pushedAt --jq '.[]|[.stargazersCount,.fullName,.pushedAt[0:10],(.description // "")]|@tsv'`。搜索 API 限速约 30 次/分钟，报 rate limit 就等 60 秒（`gh api repos/X` 是核心 API，不受限制）。
3. shell 是 zsh：不要用 `export -f`；jq 表达式用单引号；多个 topic 分开写 `--topic a --topic b`。
4. 读 README：`gh api -H "Accept: application/vnd.github.raw" repos/OWNER/REPO/readme | head -60`。注意：超过 512KB 的 README 用这条命令会被截断，需要时改用 `gh api repos/OWNER/REPO/readme --jq .sha` 取 sha，再 `gh api repos/OWNER/REPO/git/blobs/<sha> --jq .content | base64 -d`。
5. 本任务以 GitHub 为主，WebSearch 最多 2 次（可能限流 429，遇到就等 30 秒再试一次，仍失败就注明）。不要调用 mcp__web_reader__webReader。
6. 证据标注：`✔` = 你亲自通过 API 读到数据或 README；`○` = 只来自搜索摘要；`?` = 未核实。不得编造星数、日期、URL。
7. 最终报告用中文，正文不超过 700 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目："练习音乐 / 学乐器 / 吉他弹唱"相关开源仓库 Top 10（按星数），外加"AI 辅助练习"子榜
口径：仓库的主要用途是帮一个人练琴、学乐理、练耳、看谱或看六线谱、调音、打拍子、把歌曲变速或分轨后跟着练，以及吉他专用工具（六线谱、和弦谱、效果器与音箱建模、调音器）。
- 排除：作曲 / 制谱 / 数字音频工作站类软件（如 MuseScore 这类制谱软件放"另列"，说明为什么不进榜）；给开发者用的音频库（如 librosa）放"另列"；纯数据集、纯论文代码放"另列"。
- 做法：至少 15 组搜索，中英文都要。例如：music practice、practice musician、metronome、ear training、tuner guitar、guitar tab、chord sheet、ChordPro、guitar learning、learn piano、sight reading、弹唱、吉他、吉他谱、六线谱、节拍器、调音器、练琴、视唱练耳、乐理、陪练、歌词 和弦。也试 topic：music、guitar、music-theory、ear-training、metronome。
- "AI 辅助练习"子榜（单独一张表，最多 8 行）：人声分离 / 分轨（方便跟练）、和弦自动识别、音高跟踪、音频转 MIDI、节拍跟踪这类仓库，搜索词例如 stem separation、vocal remover、chord recognition、audio to midi、pitch tracking、beat tracking。按星数排，每行注明它帮练琴的人做什么。
- 每个入榜仓库读 README 前 40 行，确认它做什么、是否用到 AI。

## 报告格式
1. Top 10 表格：排名｜仓库全名｜Stars｜forks｜最后推送｜子领域｜是否用 AI｜许可证｜一句话功能｜标注
2. "AI 辅助练习" Top 8 表格：同样的列，最后一列写"帮练琴的人做什么"
3. "落榜但值得知道 / 另列"（≤8 个，同样的列，并写明为什么另列）
4. "口径与排除"（3–5 条）
5. "未能核实"
```

## 复盘：这段提示词为什么这样写

- **把一个大问题拆成"主榜 + 子榜"。** 派之前主笔就知道：分轨工具（Spleeter 等）星数远高于练琴工具，混在一张榜里会把真正的练琴工具全部挤掉。所以提前规定"AI 辅助练习"单列。结果是：主榜最高 3,210 星，子榜最高 28,576 星——两张榜一对比，"练琴的开源供给弱、AI 分轨热"这个结论自己就出来了。
- **第二轮加了 fork 数。** 13 文档那轮，SoulMatrix 的星数异常是主笔复核时才发现的。这一轮提示词直接要求"同时取 fork 数"，于是 M2 主动报出了另一个异常仓库。
- **第二轮加了"README 会被截断"。** 13 文档那轮踩过的坑，直接写进了硬性规则第 4 条，并给了替代写法。
- **漏了两个仓库，原因在"举例"上。** 口径里写了"效果器与音箱建模"，示例搜索词里却没有 guitar effects、amp simulator 这类词，子代理就没往这个方向搜全。而它找到的 SmartGuitarAmp 与被漏掉的 NeuralPi 是同一个作者。主笔复核时专门查了同作者和同类关键词才补上。
- **它的另列理由写得很清楚。** MuseScore（15,618 星）为什么不进榜？它写了"服务写谱出版而非跟练"。有了理由，主笔才能判断该不该采纳。
