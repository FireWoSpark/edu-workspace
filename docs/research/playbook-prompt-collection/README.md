# playbook-prompt-collection：按模型收集热门作品与高复用 Prompt 的全部代码

调研 [18 文档](../18-model-hot-works-and-prompts.md) 用过的取数、合成、自检脚本都在这里。通用的动作（精确复核仓库、抽着读 README、批量查网站、写完文档自检）没有重写，直接用上一级的 [playbook/](../playbook/README.md)。

## 目录

| 文件 | 干什么 | 对应 18 文档 |
|---|---|---|
| [sources-claimed.txt](./sources-claimed.txt) | 别人给的来源清单：每行一个网址，或 `repo 所有者/仓库` | §3 |
| [01_audit_sources.sh](./01_audit_sources.sh) | 核实清单：网站能不能打开、仓库在不在，标出地区屏蔽和反爬 | §3 |
| [02_discover_repos.sh](./02_discover_repos.sh) | 按模型发现 GitHub 仓库，按星数排序去重，标出旧版本 | §5、§9 |
| [03_fetch_claude.py](./03_fetch_claude.py) | Claude：官方 Prompt Library（52 条）、Made with Claude、Simon Willison 工具集 | §5.1 |
| [04_fetch_h3.py](./04_fetch_h3.py) | MiniMax H3：官方案例与 skill、BeatAPI 词库、AtlasCloudAI 词库、MaxVideoAI 案例站 | §5.2 |
| [05_fetch_astra.py](./05_fetch_astra.py) | GPT‑6.3 Astra：官方指南节选、X 作品聚合仓库、官方资源 | §5.3 |
| [06_social_search.sh](./06_social_search.sh) | X 与 Reddit 检索式；渠道没登录时给出手动链接和替代路径 | §6 |
| [07_build_dataset.py](./07_build_dataset.py) | 合成样本，每条按"输入—输出—结构"三段归档，并认出结构骨架 | §4、§7 |
| [08_check_dataset.py](./08_check_dataset.py) | 数据自检：字段、链接、重复、名额 | — |

## 环境准备

- macOS 或 Linux；GitHub CLI（`gh`）并已登录——GitHub 一律走 `gh`；`curl`；`python3` 3.12 以上（3.13.3 实测，解压用到了 `tarfile` 的 `filter='data'`）。
- 可选：`agent-reach`。06 的 X 和 Reddit 检索要用它，而且要本人先 `agent-reach add twitter`、`agent-reach login twitter`。
- 所有脚本都是只读的：只调接口、只抓网页和仓库文件做文本解析；不 clone、不安装、不运行任何第三方仓库的代码；不代登录、不发帖。
- 结果写到 `OUT`（默认 `../data/prompt-collection/`）。下载的网页和压缩包只放临时目录 `RAW`（默认系统临时目录下的 `prompt-collection/`），大文件留在那里当缓存。

## 上手：五步

```bash
cd docs/research/playbook-prompt-collection

# 1. 核实别人给的来源清单（换成自己的清单：-f 清单.txt）
./01_audit_sources.sh

# 2. 按模型发现仓库（claude | astra | h3 | all）
SEARCH_LIMIT=10 TOP=8 ./02_discover_repos.sh

# 3. 三个模型各取一遍数
python3 -I 03_fetch_claude.py all
python3 -I 04_fetch_h3.py all         # BeatAPI 的压缩包约 7MB，首次要一两分钟，之后走缓存
python3 -I 05_fetch_astra.py all      # 聚合仓库的数据 3.8MB，同样有缓存；guide 读的是人工存档

# 4. 合成样本并自检（N=80 可改名额）
python3 -I 07_build_dataset.py
python3 -I 08_check_dataset.py

# 5. 写完文档，跑通用的文档自检
../playbook/06_check_docs.sh ../18-model-hot-works-and-prompts.md
```

社交检索单独跑：`./06_social_search.sh h3`（只跑一个模型），或不带参数跑全部。

## 五条原则

1. **先找结构化的一手源，再逛画廊和社交。** 三个模型都有官方库或官方仓库自带的数据：Claude 的官方 Prompt Library、H3 官方仓库的 `h3-prompt-writing` skill、OpenAI 的 Using GPT‑6.3 指南。字段最全，也最稳。
2. **发现与复核分开，版本要认。** 搜索只用来发现；星数、推送时间以仓库接口为准；名字和描述里写的是旧版本号的仓库，单独标出来，不当成新模型的资料。
3. **热度必须带指标名和采样日。** X 的播放与点赞、GitHub 的星数、画廊的投票不是一把尺；不同采样日的数字不互相比较。
4. **"有 prompt" 和 "有作品" 分开存。** 热门作品多数没有公开 prompt。分开存，才知道一条数据能复用的是文本还是做法。
5. **查不到就写查不到。** 地区屏蔽、反爬、连接失败各自标出来，既不当作"不存在"，也不当作"看过"。

## 增量更新

- 官方源变化慢，每月重取 `03 library`、`04 official skills`、`05 guide`。
- 聚合仓库和案例站更新快，每周重取 `05 x-cases`、`04 beatapi maxvideoai`；`NO_CACHE=1` 可以跳过缓存。
- 重取后跑 `08`，再比较新旧 JSONL 的条数和 `id`，就知道新增了什么。

## 踩过的坑（都已写进脚本注释）

| 现象 | 原因 | 脚本里的处理 |
|---|---|---|
| `gh search repos "几个词"` 的结果又少又偏 | gh 把整串当成带引号的精确短语去搜（请求里是 `q="minimax h3 comfyui"`）；同一词组，短语搜最高 274★，按词搜最高 3,123★ | 02 改走接口按词搜；确实要搜词组，就在查询两端自己加引号 |
| 官方 Prompt Library 只抓到"六大模式" | 52 条 prompt 内嵌在页面组件的数据里，而且所有双引号都被转义成 `\"` | 03 先还原转义，再解析那段 JS 字面量 |
| OpenAI 开发者文档抓不到 | 站点对 curl 返回 403，`.md` 版本也是 | 05 读 `data/prompt-collection/sources/` 下的人工存档；页面更新后重新存档 |
| MaxVideoAI 的 25 条全部解析失败 | 拼接后的文本里有多余空格；正文是从标签中间切起的，带上了标签尾巴 | 04 先压掉多余空白，从 `<h2` 起切 |
| 终端里中文后面出现乱码 | macOS 自带的 bash 3.2 在变量后紧跟多字节字符时会吞掉首字节（`$TW）`） | 06 改成 `${TW}`；变量后面跟中文时一律加花括号 |
| `cut` 报 Illegal byte sequence | awk 的 substr 按字节切，切出了半个汉字 | 02 改在 jq 里按字符截断描述 |
| 网页读取工具返回了另一个站的内容 | 对 evolink 的请求返回了 MaxVideoAI 的页面 | 核对返回内容里的 canonical 地址；01 用状态码和页面标题单独核对 |
| 解压第三方仓库的压缩包 | 可能含越界路径或链接 | 04 用 `tarfile` 的 `filter='data'` 解到临时目录，只读其中的 JSON |
| BeatAPI 的 `prompts/` 读不进来 | 里面不只有 JSON，还有 README 和子目录；551 个里有 1 个缺 source | 04 先过滤 `.json`，再跳过缺 prompt 或 source 的 |
| Astra 指南解析出一条乱码标题 | 存档开头的说明里也有 `###` 和代码块 | 05 从正标题 `## Prompting best practices` 之后开始解析 |
| 明明复制了缓存，还是重新下载了 3.8MB | 手工复制时沿用了源文件名，和脚本期望的文件名不一致 | 缓存路径固定写在脚本里；`NO_CACHE=1` 才强制重取 |
| 样本自检报 100 个问题 | 08 用取数脚本那套"平的字段"去查样本，而样本的来源、链接、成片在 `input` / `output` 两段里 | 08 按文件名区分两套字段位置 |

## 没测到的部分

- 06 的"已登录"分支：本机 X 和 Reddit 渠道都没添加，只跑了"未添加"分支。
- developers.openai.com 的自动抓取（403），以及 EvoLink（地区屏蔽）。
- MaxVideoAI 有 2 条版式不同，04 没解析出来。
- `N` 不是 50 时的名额缩放：逻辑写了，没有逐个数字试过。

## 与会话原始命令的差异

- 会话里先手工摸清了每个数据源的结构，这里的脚本是把摸清的解析方式整理后的版本；输出路径、字段名做了统一。
- OpenAI 指南的 5 段节选，来自会话里网页读取工具取到的正文，原样存档在 `data/prompt-collection/sources/`，不是脚本自己抓的。
- 样本选哪几条是写死的 id 列表，和会话里第一版按"等距抽样"的选法不同；两种都保留在 07 里（官方源按 id，其余等距）。
