# 子代理提示词 · 14-M3 音乐类网站 Top 10

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [14 文档](../../14-music-practice-guitar-ai-creation.md) §5；3 个子代理并行之一 |
| 返回 | 34 次工具调用，约 4.4 分钟，宿主统计 333,076 token——8 个里最快、最便宜的一个 |
| 主笔复核 | 24 个站点本机复测：18 个返回 200 并抓到标题和描述，与子代理报告一致 ✔；3 个超时，3 个被拦截 ✔ |
| 主笔改了什么 | 它写"海绵音乐页面未标注运营方"，主笔从 meta description 里读到"抖音旗下"，已更正；riffusion.com 现在落到 Google Flow Music，已合并 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做一份"按问题看"的 AI use case 调研，需要真实、可复核的数据。用户在中国，调研要兼顾全球和中国的网站。本轮题目是音乐。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要安装或运行任何第三方代码。
2. 每个入榜网站必须亲自确认 URL 可达并读出它做什么。优先 WebFetch；WebFetch 超时或返回空的，用 `curl -sL -m 25 -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0 Safari/537.36' URL` 取页面，再从 HTML 里找 `<title>` 和 meta description（`grep -o -i '<meta[^>]*description[^>]*>'`）。批量检查时把函数写成脚本文件再用 xargs 调用（shell 是 zsh，`export -f` 不可用）。
3. WebSearch 最多 4 次，很可能限流（429）：遇到就等 30 秒再试一次，仍失败就靠已知候选逐个验证 URL，并注明未能搜索。不要调用 mcp__web_reader__webReader。
4. 不要凭记忆写功能：网站"做什么"必须来自你打开的页面（title、meta description 或正文）；页面读不到就标 `?`。付费 / 免费只写页面上写的。
5. 可达性只写验证到的：返回 "App unavailable in region" 之类就写"国内直连被区域限制"；403 写"拒绝脚本访问"；超时写"本机访问超时"；只有标题没有正文的写"仅读到标题"。
6. 证据标注：`✔` = 你亲自打开页面读到内容；`○` = 只来自搜索摘要；`?` = 未核实。不得编造 URL、价格、数字。
7. 最终报告用中文，正文不超过 700 字（表格不计），只给结论和表格。

## 题目：做"练习音乐 / 学吉他 / 吉他弹唱 / AI 音乐创作"的网站 Top 10（全球 + 中国）
三类都要覆盖，每类至少 3 个：
- 练习音乐：乐理、练耳、节拍器、陪练、跟练
- 吉他弹唱：吉他谱 / 和弦谱、六线谱播放、调音、分轨跟练、弹唱教学
- AI 音乐创作：文本生成歌曲 / 音乐、AI 写歌词、AI 伴奏、AI 翻唱
候选方向（不要凭记忆下结论，逐个打开验证；也可以补充你找到的）：musictheory.net、teoria.com、musicca.com、justinguitar.com、yousician.com、songsterr.com、ultimate-guitar.com、moises.ai、chordify.net、tonegym.com、everyonepiano.com、tan8.com、gangqinpu.com、bilibili.com；suno.com、udio.com、haimian.com、mureka.ai、y.qq.com、stableaudio.com、aiva.ai、soundraw.io、boomy.com、riffusion.com、mubert.com。中国站请再用搜索或你的知识补充（例如学乐器 App、弹唱 App、AI 音乐产品的官网），以验证结果为准。
排序依据写明（没有流量数据就如实说是判断，建议：大众日常使用频次 × 该细分类目的代表性，一个细分类目最多 1 个）。

## 报告格式
1. Top 10 网站表：排名｜网站名 + URL｜类别（练习音乐 / 吉他弹唱 / AI 音乐创作）｜做什么（来自页面）｜免费 / 付费（页面写的）｜国内可达性｜标注
2. "落榜但值得知道"（≤10 个，同样的列）
3. "排序依据与口径"
4. "未能核实"（包括哪些候选站没读到内容）
```

## 复盘：这段提示词为什么这样写

- **和 13-C2 是同一个模板，只换了题目。** 对比两份提示词的"硬性规则"，只有第 2 条多了半句：WebFetch 返回空的，再去 HTML 里找 meta description。这是上一轮的经验——有些站是前端渲染的，抓下来的 HTML 里只有标题和描述，那就把描述用上。
- **"每类至少 3 个"是防止偏科。** 音乐这个题目下 AI 音乐创作站最多、最容易找；不设下限的话，子代理可能交回来 7 个 AI 音乐站、3 个别的。设了下限，三类才是 4 / 3 / 3。
- **它比上一轮便宜一个量级。** 33 万 token、4.4 分钟，对比 13-C2 的 89 万 token、12.9 分钟。一个可能的原因是候选来源：这份提示词给了 25 个具体域名，子代理直接逐个打开就行；上一轮要求它自己想候选，又被搜索限流拖住了。这是主笔的推断，没有做对照验证。
- **它漏掉的，是 meta description 里写着的东西。** 海绵音乐的运营方，页面的 meta description 第一句就是"抖音旗下的免费 AI 写歌平台"。子代理大概只读了标题和正文，没读描述。主笔复核时用的是带描述提取的脚本，所以看到了。
