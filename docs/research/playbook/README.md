# playbook：这次调研用到的全部代码

11–14、16、17、19–23、25、27–33 十九份文档的调研过程中，AI Agent（主笔）实际用过的命令整理在这里；16 一轮起，子代理也直接用这些脚本。原理与每一步的决策依据见 [15 文档](../15-how-the-agent-research-works.md)。

## 目录

| 文件 | 干什么 | 对应 15 文档 |
|---|---|---|
| [lib.sh](./lib.sh) | 公共函数与统一输出格式（被其他脚本加载） | §3.3、§3.5 |
| [01_github_search.sh](./01_github_search.sh) | 发现候选仓库：关键词、主题、作者三种搜法 | §3.2 |
| [02_verify_repos.sh](./02_verify_repos.sh) | 用仓库 API 精确复核：星数、fork 数、比例、归档、许可证 | §3.4、§3.7 |
| [03_read_readme.sh](./03_read_readme.sh) | 抽着读 README：大纲、开头、关键词、数条目、取全文 | §3.5 |
| [04_star_ratio.sh](./04_star_ratio.sh) | 判断星数真假：星 / fork 比；加星时间（接口目前取不到） | §3.7 |
| [05_check_urls.sh](./05_check_urls.sh) | 批量检查网站：状态码、标题、页面描述 | §3.6 |
| [06_check_docs.sh](./06_check_docs.sh) | 写完文档后的机械自检：断链、表格列数、必备章节、章节引用 | §3.9 |
| [07_list_skills.sh](./07_list_skills.sh) | 列出仓库里的全部 SKILL.md：判断是不是技能，找出合集里的子技能（20 一轮加的） | §3.5 |
| [08_code_search.sh](./08_code_search.sh) | 在代码里按短语搜：找 README 里写明"用了某个技能"的仓库（22 一轮加的） | §3.2 |
| [09_check_feeds.sh](./09_check_feeds.sh) | 批量实测订阅源：格式、条数、最近一条是几天前、主题命中多少（23 一轮写的） | §3.6 |
| [10_check_pages.sh](./10_check_pages.sh) | 看没有订阅的网页：页面声明的订阅地址、页面最新日期、带主题词的链接数（23 一轮写的） | §3.6 |
| [11_read_readme_features.sh](./11_read_readme_features.sh) | 一批仓库的 README 按关键词抽读：开头几行，加命中"创建 / 编辑 / 界面 / 评测"的几行（25 一轮写的） | §3.5 |
| [12_repo_queries.sh](./12_repo_queries.sh) | 按查询清单批量发现候选：一组查询各存一份原始 JSON，带节流和续跑；配合 `helpers/agg_queries.py` 合成候选池（27 一轮写的） | §3.2 |
| [13_web_search.sh](./13_web_search.sh) | 发现候选网页：读 Bing RSS 的搜索结果，Brave 作备选；WebSearch 工具被限流时的退路（28 一轮写的） | §3.2 |
| [14_paper_search.sh](./14_paper_search.sh) | 按查询清单批量找论文：OpenAlex（按被引数排）和 arXiv 搜索页（按提交日期排）；配合 `helpers/paper_rows.py` 拆成一行一篇（30 一轮写的） | §3.2 |
| [15_fetch_readmes.sh](./15_fetch_readmes.sh) | 按清单一次抓下各仓库的 README，带续跑；配合 `helpers/readme_digest.py` 按关键词出摘要、摘行（31 一轮写的） | §3.5 |
| [helpers/](./helpers/) | 读全文之前先看轮廓的五个 Python 小工具：README、SKILL.md、任意长文本、issue、模型文件列表（20、21 两轮用的）；另有两个配合 `12` 的：合成候选池的 `agg_queries.py`、把复核结果按组打印的 `show_verified.py`（27 一轮）；另有一个给网页出轮廓的 `page_profile.py`（28 一轮）；另有一个把入围清单对到 SKILL.md 路径的 `skill_paths.py`（29 一轮）；另有一个拆论文返回的 `paper_rows.py`，和一个把文档表格里的数字对复核结果的 `check_doc_numbers.py`（30 一轮）；另有一个给一批 README 出摘要的 `readme_digest.py`（31 一轮） | §3.5 |
| [prompts/](./prompts/) | 派给 13 个子代理的提示词，原样保存（其中 17-A 启动即被拦截、没有返回），各附返回情况与设计意图 | §5 |

## 环境准备

- macOS 或 Linux；GitHub CLI（`gh`）并用 `gh auth login` 登录；`curl`；`python3`。不需要单独装 jq。
- 脚本首行是 `#!/bin/bash`，在 zsh 终端里直接按路径运行即可。
- 所有脚本都是只读的：只调 GitHub API、只抓网页做文本提取；不 clone、不安装、不运行任何第三方仓库的代码。

## 上手：五步

```bash
cd docs/research/playbook

# 1. 发现候选（中英文各搜一遍）
SEARCH_LIMIT=8 ./01_github_search.sh "agent skills" "八字"

# 1b. 找"README 里写明用了某个技能"的仓库：短语要带引号；先跑一组有结果的当对照，空结果才是真空
./08_code_search.sh '"Anti-AI-slop design skill"' '"built with taste-skill"'

# 1c. 查询有几十组时：写成一个清单（每行"组别<TAB>类型<TAB>查询"，类型是 repo 或 code），一次跑完再合成候选池
./12_repo_queries.sh ../data/video-making/01_queries_input.tsv /tmp/vm-data      # 约 4 分钟；中断后原样重跑会接着做
python3 -I helpers/agg_queries.py /tmp/vm-data /tmp/vm-pool.tsv 45                 # 去重后按星数排，按组打印前 45 个

# 1d. 搜网页（WebSearch 工具被限流时的退路；查海外内容先带代理，写法见下面 4b）
LIMIT=10 ./13_web_search.sh -f ../data/ai-fde/queries-web.txt                      # 默认读 Bing RSS；ENGINE=brave 换 Brave（慢，网址还要再用 05 核对）

# 1e. 找论文：产品页只说"有效"，有没有对照实验要看论文。一批三十来组要十来分钟，超过前台命令的时限，放后台跑
YEAR=2022 PER=50 ./14_paper_search.sh -f ../data/socratic-scaffold/03_paper_queries.tsv -o /tmp/soc-papers > /tmp/soc-papers.tsv
python3 -I helpers/paper_rows.py 01 学术 openalex /tmp/soc-papers/01.json                 # 也可以只拆其中一份（序号 组别 引擎 文件）

# 2. 把候选写进一个文件，精确复核
cat > /tmp/repos.txt <<'EOF'
yt-dlp/yt-dlp
Renhuai123/ziwei-doushu
EOF
RATIO_WARN=50 ./02_verify_repos.sh -f /tmp/repos.txt

# 2c. 候选多、要分组看时：分组清单里组名写成一行"# ---- 组名"，下面每行一个仓库；复核结果按组打印
./02_verify_repos.sh -f ../data/video-making/04_shortlist.tsv > /tmp/vm-verified.txt
python3 -I helpers/show_verified.py /tmp/vm-verified.txt ../data/video-making/04_shortlist.tsv

# 2b. 调研 Skill 时：合集仓库先看它有几个 SKILL.md、都在哪（0 个的不是技能，很多的是合集）
EXCLUDE='^dist/' ./07_list_skills.sh rampstackco/claude-skills

# 3. 抽着读 README，确认它到底做什么
./03_read_readme.sh head Renhuai123/ziwei-doushu 20
./03_read_readme.sh outline huggingface/agents-course 12

# 3b. 拿不准要不要读全文：先看轮廓（读的是下载来的文本，Python 一律加 -I）
./03_read_readme.sh full THU-MAIC/OpenMAIC | python3 -I helpers/readme_profile.py

# 3c. 入围上百个仓库时：一次把 README 都抓下来（目录要新建、只放下载的文件），再按自定义的关键词出摘要、摘行
./15_fetch_readmes.sh -f ../data/teacher-whiteboard-exam-tools/04_shortlist.tsv -o /tmp/wb-readmes
python3 -I helpers/readme_digest.py summary /tmp/wb-readmes --kw '出题=出题|变式|命题;组卷=组卷|试卷' oostart/ZhiTi robbinpanda/TeacherDB   # 计数只用来分档
python3 -I helpers/readme_digest.py lines /tmp/wb-readmes --pattern '导出|打印' --max 6 seven0x16/chalklee                      # 判断有没有某项功能要看命中的行

# 4. 批量检查网站
./05_check_urls.sh https://agentskills.io/ https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

# 4b. 排"信息源"时：先测订阅和接口，再看没有订阅的网页（输入文件每行"编号 网址"）
SHOW=1 JOBS=8 ./09_check_feeds.sh -f ../data/topic-feeds/feeds-candidates.txt   # SHOW=1 多打印每个源最新三条
JOBS=8 ./10_check_pages.sh -f ../data/topic-feeds/pages-candidates.txt
#     测海外的源先带代理，否则"连接失败"和"对方拒绝"分不清（端口看 scutil --proxy）：
https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780 ./09_check_feeds.sh -f /tmp/feeds-overseas.txt

# 5. 写完文档，跑一遍自检
./06_check_docs.sh ../14-music-practice-guitar-ai-creation.md
python3 -I helpers/check_doc_numbers.py ../30-socratic-scaffold-skills-open-source-top-20.md ../data/socratic-scaffold/08_verify_repos.txt   # 表格里的星数、日期、许可证逐格对复核结果
```

## 三条原则

1. **发现与复核分开。** 搜索只用来"发现"；星数、归档、许可证一律以仓库 API 为准。
2. **输出要小。** 模型只看得见工具返回的内容，返回越长越挤。所有脚本都默认截断（`cut -c`、`head`），要看全文时自己接管道。
3. **查不到就写查不到。** 比例异常只是间接证据；接口 404 就是取不到。不要用推测填空。

## 踩过的坑（都已写进脚本注释）

| 现象 | 原因 | 脚本里的处理 |
|---|---|---|
| `failed to parse jq expression` | 在 `--jq` 里写了 Go 模板语法 | `lib.sh` 固定用 jq 语法 |
| 星数列全是空白 | 搜索接口字段是 `stargazersCount`，仓库接口是 `stargazers_count` | 两套字段各写一份投影 |
| `unknown flag: --topic a --topic b` | 把多个参数塞进一个字符串变量传进去 | 参数用 `"$@"` 原样透传 |
| `export -f` 导出的函数没被执行 | 本机 shell 是 zsh，不支持导出函数给 xargs 的子进程 | `05` 让脚本"自己调用自己" |
| 大 README 的条目数少了一半多 | raw 媒体类型在 512KB 处截断 | `readme_full` 大文件改走 blob 接口并校验字节数 |
| blob 接口偶尔取不全 | 网络流中断（`stream error`） | 重试三次 |
| 大文件永远判为"没取全" | `$(...)` 吞掉末尾换行，少 1 个字节 | 字节数校验放宽 1 |
| 仓名不存在时打出一行空字段 | 404 时 `gh` 把报错 JSON 原样输出，jq 不生效 | 看退出码，不看输出是否为空 |
| "比例异常"标记不见了 | 标记加在行尾，被 `cut` 截掉 | 标记放到行首 |
| 中文站的描述是一串 `&#x…;` | 页面用了 HTML 实体，或是 GBK 编码 | `python3 -I` 先按编码解码，再做实体解码 |
| 中文关键词搜出来的前几名全是无关的大仓库 | 那些仓库在描述里堆了几百个关键词 | 搜 `"关键词 in:name,description"`；改用 `--topic`；加 `stars:>N` 取一批再人工过滤 |
| 带 `--topic` 的那次搜索没有输出 | 第一个参数以 `--` 开头时，脚本把整串参数当成一次搜索，后面的关键词被混了进去 | topic 搜索单独调用，关键词搜索另起一次 |
| 一批几分钟前还取得到的仓库，突然全"取不到" | 本机到 GitHub API 网络超时；旧脚本把所有失败都写成"HTTP 404 或无权限" | `02` 现在按真实报错区分：网络超时、404、限流、其他接口错误 |
| 脚本输出里出现乱码，变量内容不见了 | macOS 自带的 bash 3.2 里，双引号字符串中夹在两个中文字符之间的 `$变量` 会被整个吞掉 | 夹在中文里的变量一律写成 `${变量}` |
| 榜单第 1 名差点排错：20.9 万星的 brand-guidelines 被当成"做品牌规范的技能" | 仓库名、技能名、仓库描述只说明"和品牌有关"，不说明它是给谁用的 | 这类判断脚本管不了：入榜前读 SKILL.md 开头的 description（做法见 20 文档） |
| 搜 "VI设计 skill" 为空，搜 "VI skill" 出来的全是视频剪辑技能 | 中文作者的项目多用英文命名；"VI" 在 GitHub 上先被理解成 video | 先列可能的叫法，再用英文全称和 `--topic` 搜，几次的结果取并集 |
| 3,155 星的 inkloom 差点被当成技能 | 它是模型仓库，描述里也带 "logo design" | `07` 用目录树数 SKILL.md，0 个的另列 |
| 检查链接时全部报 127（command not found） | 在 zsh 里给循环变量取名 `path`，它和 `PATH` 绑定，赋值后就找不到命令 | 变量别叫 `path`、`fpath`；`07` 的注释里写了这一条 |
| 搜 "pattern skill" 出来的全是代码设计模式，搜 "图案 skill" 为空 | "pattern" 在 GitHub 上被软件工程占用；中文的纹样项目多是素材库，不是技能 | 换 "纹样""国潮" 等中文词和 `--topic chinese-culture` 搜；用 `07` 数 SKILL.md，素材库另列 |
| 目录树接口的输出是空的（21 文档的 OpenMAIC），主笔一度写成"仓库太大、接口失败" | 是 jq 写错了：把 `.truncated` 和 `.tree[]` 用逗号并排后再接管道，管道也作用到了布尔值上，jq 报错；报错被 `2>/dev/null` 丢掉，输出就成了空。复核发现接口正常，返回 5,423 项 | jq 里用括号分组（写法见下）；临时命令不要丢标准错误，输出为空先看报错，别把猜测写成原因 |
| 想查模型权重文件的大小，Hugging Face 连不上 | 本机到海外站点不稳定 | 用 ModelScope 的文件列表接口：`modelscope.cn/api/v1/models/<组织>/<模型>/repo/files?Revision=master&Recursive=true`，`Size` 字段是字节数。23 文档补测时发现带上本机代理 Hugging Face 也能打开，可以先试代理 |
| 搜 "humanizer" 混进来 .NET 字符串库、音频水印工具、检测器规避程序（22 文档） | 一个英文名对应好几样东西；规避程序还带着 1.3 万星 | 用 `07` 数 SKILL.md，0 个的另列；读 README 第一段确认它是给谁用的 |
| 按 humanizer、去AI味、AI味 搜了 30 多组，漏掉 1.97 万星的 stop-slop 和 6,813 星的 avoid-ai-writing（22 文档） | 同一个品类有好几种叫法，这两个的名字里都没有 humanizer | 先列同义词和上位词（AI tells、remove AI writing、anti-ai-writing、说人话），几次结果取并集；定榜之前再用星数门槛扫一遍 |
| `in:readme` 搜出来前几十名全是 awesome 榜单（22 文档） | 收录这些技能的榜单仓库星数最高 | 加星数上限（如 `stars:2..4000`），再把榜单仓库人工剔掉 |
| 在 zsh 里用 `eval` 跑 `gh search code`，报 `bad pattern`（22 文档） | jq 里的方括号被 zsh 当成通配符 | 写成脚本文件用 bash 跑，就是 `08` |
| "made with impeccable" 这类短语搜出一批无关仓库（22 文档） | impeccable、hallmark 也是英语常用词 | 短语里带上仓库路径（如 `"Nutlope/hallmark"`），或逐个打开 README 确认 |
| 主题词粗筛把"教育AI"算成没提到 AI（23 文档） | 正则里的 `\bai\b` 依赖词边界，而汉字在 Python 里也算单词字符，"教育AI"里 A 的前面没有词边界 | `09`、`10` 改成"前后都不是英文字母" |
| 页面上找不到日期，但条目明明是新的（23 文档） | 很多政府、报社的 CMS 把日期写在网址里（`…/202612/t20261217_…`） | `10` 也从网址里取日期；日后面不能再跟数字，否则"12-8"会并上后面的数字 |
| 开 SHOW 之后整批输出是空行、编号和网址错位（23 文档） | xargs 固定 `-n 3`，而第三个字段为空时被丢掉，相邻两行被拼在一起 | 不开 SHOW 用两个字段加 `-n 2`，开了才用三个 |
| 带时区的日期和不带时区的相减报错（23 文档） | 有的源给 `2026-12-17`，有的给 `2026-12-17T08:00:00Z` | `09` 解析后统一补上 UTC |
| XML 不合规的订阅被当成网页（23 文档） | EdTech Hub 的订阅有多余字符，标准解析器直接报错 | `09` 退回按条目正则解析，格式一栏标成 rss* |
| Elsevier 期刊的订阅"最近一条"是空的（23 文档） | 订阅里根本没有日期字段 | `09` 只能标 "-"，要另看 HTTP 的 Last-Modified（`curl -sI`） |
| OpenAlex 的"最近一条"是负 285 天（23 文档） | 按出版日期倒序会排到还没出版的期号（2027 年的日期） | 查询时加日期上限；别拿它判新旧 |
| RSSHub 的路由一条都取不到（23 文档） | 这台机器连不上 RSSHub 的公共实例，5 个都试过；带代理重测，主站是 403 人机验证，其余仍然连不上 | 需要它的源改抓列表页；要长期用就自建 |
| curl 报 HTTP 000、"连不上"，但浏览器打得开（23 文档） | 系统代理开着，命令行工具却不走它：终端里没有设代理环境变量，curl 和 Python 都是直连 | 测海外源之前先带代理（写法见上面第 4b 步）。端口用 `scutil --proxy` 看。先跑只读的代理排查再动手，不改系统设置 |
| `gh search repos --json totalCount` 报 Unknown JSON field（23 文档） | `gh search` 的 JSON 里没有这个字段 | 直接调接口：`gh api -X GET search/repositories -f q='…' -f per_page=1 --jq .total_count` |
| 读本机已有的第三方仓库克隆，读到的是几个月前的旧版（23 文档补读） | 克隆的 HEAD 已是最新提交，工作区却和它对不上（`git status` 有几十处改动）；直接打开文件，看到的是旧文件 | 先用仓库 API 看远端最新提交，再 `git log -1`、`git status` 对一下；工作区有改动就读已提交的版本 `git show HEAD:路径`，不要动工作区 |
| 线上 5 MB 的数据文件只下到 58 万字节就结束，按 JSON 解析报 `Unterminated string`（23 文档补读） | 网络流中断；带重试重下，七分钟还没下完，停掉了 | 摘要写在文件开头，用 `curl -r 0-2999` 只取开头一段；要整份就读仓库里已提交的同一份文件 |
| 同一个英文词对应好几类东西：搜 `video editor`，前几名里混着 AI 工作室、技能、录屏器（27 文档） | 这些仓库的描述里都带这个词 | 按用途分组各搜各的；入榜前读 README 开头和 SKILL.md 的 description 定形态，两榜都占的注明 |
| 11.3 万星的 archify 差点排进"视频制作技能"第 1（27 文档） | 它能"导出成视频"，主业却是画架构图 | 和 20 文档的 brand-guidelines 是同一类错：读 SKILL.md 开头的 description 再定 |
| 代码搜索 `filename:SKILL.md video` 命中 43 万个文件，只拿到前 50 个（27 文档） | 接口每页最多 50 条，翻不完 | 代码搜索只当补充线索，主力是仓库搜索；把词写细（加 ffmpeg、remotion、subtitles）多跑几组 |
| 合成候选池时各组的名单是空的（27 文档） | 清单里跳过了空行和注释行，合成时却按文件行号数序号 | 运行和合成用同一套跳过规则（`agg_queries.py` 里） |
| 截断后的文件再 `cut`，报 `Illegal byte sequence`（27 文档） | macOS 的 awk `substr` 和 `cut -c` 按字节切，切在多字节字符中间 | 用 `python3 -I` 按字符截断 |
| 仓库接口的许可写 `NOASSERTION`（27 文档） | 许可证文件不是标准文本：Remotion 的公司许可、Hypit 的修改版 Apache、Cap 的双许可、FFmpeg 的 LGPL 说明 | 别当成"没有许可证"，读原文：`gh api -H "Accept: application/vnd.github.raw" repos/OWNER/REPO/license` |
| skills.sh 的搜索页用 curl 取回来没有数据（27 文档） | 页面是前端渲染的，HTML 里只有脚本 | 数字在浏览器里看，标 ○，并写明原始页面没有存下来 |
| WebSearch 6 个并发全部返回限流（错误码 1302），返回的只是搜索模型凭印象写的内容（28 文档） | 并发触发限流；限流时的"结果"不是检索结果 | 一次只发一个；限流时返回的内容一律不用，改走 `13` 和 Hacker News 的 Algolia 接口 |
| 用 curl 查 Bing：网页版返回 200，结果却和查询无关（搜 forward deployed engineer 出来 Tomcat 文档）；RSS 格式有时只按第一个词匹配，52 组里 15 组对题（28 文档） | 出口 IP 在新加坡，Bing 对脚本请求降级 | `13` 默认读 RSS 并逐组看结果对不对题；不对题的改用 Hacker News 接口，或顺着维基百科的参考文献找 |
| Brave 第 6 个查询起 HTTP 429；结果页里的真实网址是加密的，只给一个把连字符显示成空格的可读路径（28 文档） | 它故意不让脚本拿到原始网址 | `13` 把空格换回连字符并标"推断"，入榜前一律用 `05` 核对；默认 1 个并发、请求前停 8 秒 |
| DuckDuckGo（html、lite、POST 三个入口）202 或 403，Mojeek、Ecosia 403，Yahoo 500，Google 只给要求 JavaScript 的空页（28 文档） | 这些引擎不给脚本返回结果 | 不再试；找个人博客和长文用 Hacker News 的 Algolia 接口，带得分和评论数 |
| 正则写到一半才出现 `(?i)`，`re.compile` 报 `global flags not at the start of the expression`（28 文档） | Python 3.11 起全局开关只能放在模式开头 | 开关写在最前面（`page_profile.py` 的调用示例） |
| 重排章节的脚本只把第 7–12 节写回了文件，前 6 节丢了（28 文档） | 拼接时漏了没参与重排的那几节，写回前也没有备份 | 大段改写先在临时文件里拼好，核对章节数和行数再覆盖；28 文档这一处是从草稿重写补回的，事后跑了 `06` |
| 凭记忆写的 `roadmap-sh/roadmap.sh` 取不到（28 文档） | 仓库已改名或迁移，接口现在解析到 nilbuild/developer-roadmap | 以页面上的链接和接口的解析结果为准，不凭记忆写仓名 |
| `agg_queries.py` 在批量脚本还没跑完时启动，报找不到 `/tmp/…/queries.tsv`（29 文档） | 合成要等全部查询的 JSON 落盘 | 用 until 循环等 `queries.tsv` 和汇总文件都非空再合成 |
| 第一次解析候选池，命中数是 0（29 文档） | `agg_queries.py` 写出的 TSV 没有表头行，脚本却按 `NR>1` 跳过了第一行 | 读之前自己定义列名（列序写在 [data/extract-css-skills/README.md](../data/extract-css-skills/README.md)） |
| 第一轮 67 组查询漏掉了星数第二的独立仓库 Manavarya09/design-extract（29 文档） | 它叫 design-extract，不叫 extract css / style extraction | 顺着一份 awesome 清单（zhuyansen/awesome-claude-design-skills）对账，再补一轮 28 组同义词；清单对账要在定榜之前做 |
| 把 SKILL.md 路径归到仓名下时整体错了一位，20 多份取到 404（接口返回 127 字节的报错 JSON）（29 文档） | `07` 的输出是"先列路径、后写汇总行"，按汇总行去认后面的路径正好错位 | 新写 `helpers/skill_paths.py`：先攒路径，读到汇总行再认领；读回的正文先看字节数，127 就是没取到 |
| 循环变量取名 `path`，之后 `sleep`、`wc`、`cat` 全部报 command not found（29 文档） | zsh 里 `path` 和 `PATH` 是绑定的，赋值会清空命令路径 | 变量名不用 `path`（`07` 的注释里早有这条，这次又踩了一遍） |
| 分隔符写 `echo ======`，zsh 报 `===== not found`（29 文档） | zsh 把以 `=` 开头的词当命令路径展开 | 分隔符别用 `=` 开头，或加引号 |
| 章节重新编号，从大到小改名时 14→13 与原有的 13 撞号（29 文档） | 改名产生的新号与还没改的旧号相同 | 从小到大改，每次改名前断言旧标题只出现一次 |
| arXiv 官方接口 `export.arxiv.org/api/query` 一直返回 429 "Rate exceeded"，Semantic Scholar 不带 key 也是 429（30 文档） | 出口 IP 是共享的，已经被限流 | `14` 不用这两个：读 arXiv 的搜索结果页和 OpenAlex |
| OpenAlex 默认的 `search=` 排出来的高被引论文不对题（"socratic tutor" 的第一页里有《Liberalism and Empire》）（30 文档） | 它是全文任意词命中，不是只搜标题和摘要 | `14` 用 `title_and_abstract.search` 并限定年份；查询里不能写逗号 |
| 29 组论文查询在前台跑超时（30 文档） | 两个接口都要节流（OpenAlex 每次停 1 秒、arXiv 每次停 4 秒），一批要十来分钟 | 放后台跑，等它结束；`14` 会续跑，中断后原样重跑接着做 |
| 对账脚本报 33 个仓库"没有复核结果"，又报 4 个许可证不一致（30 文档） | 仓名一边按原文存、一边转了小写；复核结果里"没有许可证文件"记的是 `none`，文档里写的是"无" | 新写 `helpers/check_doc_numbers.py`：仓名不分大小写，`none` 和"无"都认；拿 29 文档回归时又发现它只认"建仓写年月""许可证不加粗"，改成两种写法都认。故意改错星数、建仓月份、许可证各试过一次，都能报出来 |
| 存档前发现 `04_paper_rows.tsv` 里 arXiv 行的年份全是 `026.`（30 文档） | `paper_rows.py` 取日期串的末尾 4 个字符，而 arXiv 的日期行以"…2026."结尾，多带了一个句号 | 改成取日期串里最后一个四位数；用同一批原始返回重新拆了一遍，除了年份列逐行一致 |
| 一组论文查询命中 0 条时，输出里什么都没有，和"解析失败"分不清（30 文档） | `paper_rows.py` 原先只在有结果时才逐行打印 | 没有命中也打一行"（0 条命中）" |
| OpenAlex 不带 key 的请求和同一出口 IP 的所有人共享每天 0.10 美元的额度（30 文档，`meta.notice` 里的说明；这次每查询约 0.001 美元，没有超） | 免费额度按 IP 计，不按人 | 一批别超过几十组；量大就去申请免费 key，`14` 的注释里写了怎么加 |
| 查编号有没有被占，写 `ls 30-*`，zsh 报 `no matches found`，这一段没执行（30 文档） | zsh 里通配符没有匹配到文件时直接报错，不像 bash 把模式原样传给命令 | 写成 `ls 30-* 2>/dev/null` 再接一个"或"的判断（`ls` 报错就打印"空闲"），或先 `setopt nonomatch` |
| 知乎文章用 curl 和 WebFetch 都是 403（30 文档） | 知乎拦脚本请求 | 用网页阅读工具读；内容当场核对，没有存副本 |
| 凭记忆写的 4 个仓名都取不到：openboardteam/openboard、marklion/drawnix、maxkueng/wbo、alvis/exam（31 文档） | 仓名和归属早改过了，实际是 OpenBoard-org/OpenBoard、plait-board/drawnix、lovasoa/whitebophir | 以搜索结果和清单里的链接为准（28 文档那一行说的是同一件事，这次又踩了一遍） |
| 读 Bing RSS 的 `13` 这次 6 组查询全部不对题，搜"开源 AI 出题"出来 WhatsApp 的问答（31 文档） | 出口 IP 所在的地区对脚本请求降级，时好时坏 | 先跑一组有结果的当对照；不对题就改用网页搜索工具（一次只发一个）和 GitHub 搜索 |
| 第一轮用宽泛的中文词（备课、教研、手写、课堂）搜，前几十名多是资源合集和面试题库（31 文档） | 这些词在中文仓库的描述里太常见 | 宽泛词只用来捞大仓库；再补一轮具体词（变式题、智能组卷、电子教鞭、一体机 教学），并按描述的正则过滤候选池 |
| 抓 README 的临时循环把 404 的报错 JSON 存成了"README"（31 文档） | 接口 404 时 gh 把报错打到标准输出，循环只看了文件里有没有内容 | `15` 看退出码，取不到的记进 `_errors.txt` |
| 按字面规则该进主榜的 PhysicsOS，README 里只有一句话提到教师的题库、组卷、画布（31 文档） | 入榜条件只数"重合几项"，没要求证据的分量 | 条件补了一句"README 对这几项有具体说明，一句话带过的不算"，落选处注明原因 |
| 29、30 两轮的数据说明把候选池的列写成了复核结果的格式，多了"星 / fork 比"和"建仓日期"（31 轮发现） | `agg_queries.py` 写出的候选池是 9 列，和 `02_verify_repos.sh` 的输出不是一套；写说明时凭印象抄了后者的列 | 两份说明已更正；写列说明之前先 `head -1` 数一遍列数 |
| 按描述的正则过滤候选池，漏掉了 7.2 万星的 MediaCrawler；1.6 万星的 twint 连候选池都没进（32 文档） | 前者的仓库描述是英文，不含"小红书"；后者的描述和 27 组查询词都对不上（推断，没有细查） | 定榜之前把候选池整份按星数排一遍，人工看前几十名；凭记忆知道的知名项目直接用 `02` 查一遍，再决定入不入榜（归档的也要列进"别再用"） |
| 复核 118 个仓库时 twscrape 一个报 EOF 取不到（32 文档） | 网络超时，一次性的 | 取不到的单独再跑一次 `02`，把补查的行追加进复核结果；`check_doc_numbers.py` 要求文档里的每个仓库都有复核结果 |
| README 的徽章写着 MIT，仓库接口却说没有许可证（Spider_XHS，32 文档） | 仓库里没有 LICENSE 文件，徽章只是一张图片 | 许可以接口为准；README 里"仅供学习、禁止商用"这类话写进许可证一格的括号 |
| 小红书的协议页用 curl 只拿到 9 KB 的空壳（32 文档） | 页面是脚本渲染的，正文不在 HTML 里 | 先在页面引用的脚本包里找数据地址（社区公约就是这样取到的 JSON）；找不到就用网页阅读工具渲染后读，相关段落当场照抄存档，并写明取法 |
| x.com 的条款页读到的是下个月才生效的新版（32 文档） | 页面默认展示最新一版，顶部一行小字写着 "Effective: January 17, 2027" | 先找生效日期；当前生效的那版在 `/tos/previous/version_N` 下面，两版都读、都记 |
| `grep -o -E` 报 `exceeds complexity limits`（32 文档） | 模式里写了 `[^"]{0,80}` 这种大范围的重复，再碰上 UTF-8 多字节，本机的 grep（ugrep）就超限 | 复杂的抽取改用 `python3 -I` 的 `re`；grep 只做简单查找 |
| 把网页转成文字的临时脚本把 `<script>` 里的内容也留在了文本里（32 文档） | 它只去掉标签，没去掉脚本块，节选里混进了页面代码 | 以人话段落为准；要干净文本先用 `helpers/page_profile.py` |
| 入围 116 个里有 29 个两轮搜索都没搜到，Top 10 的第 2、3 名（Ultralytics、Real-ESRGAN）也在其中（33 文档） | `12_repo_queries.sh` 按仓库名和描述搜，这些仓库的名字和描述里没有查询用的词（Real-ESRGAN 的描述写的是 "image/video restoration"） | 定榜之前拿入围清单对一遍候选池，把不在池里的数目写进文档的"口径"里；业内默认的选项按记忆列出后逐个用 `02` 查（32 文档那一行是同一类坑，这次数清了漏了多少） |
| 草稿表格里凭印象写的"没有 agent 接口""没有看到""偏从零生成""已归档""自写许可"，对着 README 复核时全都不对（33 文档：FilmCraft、OpenReel Video、OpenFilm、DAIN、UVR） | 写"没有"没有回查原文就下笔；关键行只摘了预定的关键词，正好漏掉 "Built for agents" 这样的标题 | 写"没有""没找到"之前先对 README `grep` 一遍同义词；定稿前把每条没有 `✔` 的描述对回 README 原文 |
| 会话摘要里"来文说了什么"只剩概括，复核引语时对不上（33 文档） | 长会话压缩后，用户贴的原文不在上下文里 | 用会话历史工具把用户原话读出来，存进数据目录再逐条核对 |
| 写文件时漏了 `file_path` 参数，调用失败；后台的复核和抓 README 又比入围清单先启动，读的是空文件（33 文档） | 同一条消息里并行发了"写清单"和"读清单"，读的那个不等待写的结果 | 有先后依赖的调用分两步发；写失败就先重发，再启动下游任务 |
| `gh api -X GET search/repositories -f q=… --jq '…' "$q"` 报 "accepts 1 arg(s), received 2"（33 文档） | `--jq` 后面多带了一个位置参数 | 查询只放在 `-f q=` 里 |
| zsh 里把一串仓名存进变量，不加引号传给 `readme_digest.py`，116 个只出了 1 段（33 文档） | zsh 不对未加引号的变量做分词，整串成了一个参数 | 写 `${=变量}`，或者改用数组 |
| 搜"演唱会"前 20 名里混着抢票软件和无关仓库，草稿写成"全是抢票软件"；"concert video"里对题的两个小仓库（VideoSync 195 星、no-strobe 8 星）第一遍没看见（33 文档） | 场景词被抢票、演出控台占用；小仓库排在结果中段 | 写"全是"之前数一遍前 20 名（从 `12` 存下的原始返回导出成 TSV 存档）；对题的小仓库单独列 |
| 仓库接口的许可写 `NOASSERTION`，草稿直接写成"自写许可"（UVR，33 文档） | 没读原文：它的许可文件正文是 MIT，只是前面加了一段"只覆盖自己的代码、模型各有各的许可"的说明 | `NOASSERTION` 一律读原文（27 文档那一行）；读过的开头存进数据目录 |
| 凭记忆写的 3 个仓名接口返回 404（33 文档：marqo-Foundation/marqo、nihui/real-esrgan-ncnn-vulkan、mifi/losslesscut） | 仓库改名、迁移或删除；LosslessCut 现在是 mifi/lossless-cut | 以接口为准（28、31 文档都记过）；重建复核文件后再跑一遍 `check_doc_numbers.py` |
| 数据说明里把"多少个仓库没搜到"凭印象写成 8 个，实际是 29 个（33 文档） | 只抽查了十几个就下了结论 | 用脚本把入围清单对一遍两个候选池，写数出来的数 |
| 以为改过名的仓库，旧链接会跳到新仓库（33 文档：`krillinai/KrillinAI`） | 旧名字已经被一个 2026-12-17 新建的 2 星仓库占用，接口把它解析到了那个仓库，不是 OpenCreator | 改名之后旧链接靠不住；文档里写现在的仓名，并用 `02` 或接口确认解析到哪里 |

上面"目录树"一行的正确写法（括号不能省；表里放不下含竖线的代码，写在这里）：

```bash
gh api "repos/OWNER/REPO/git/trees/main?recursive=1" \
  --jq '(.truncated|tostring), (.tree[] | select(.type=="blob") | .path)'
```

## helpers：先看轮廓，再决定读哪一段

五个 Python 小工具都从标准输入读，只打印摘要。完整命令写在各文件开头的注释里。

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `readme_profile.py` | README 全文 | 字节数、前 9 行、安装与依赖的行、标题 |
| `skill_profile.py` | 一个 SKILL.md | front matter、标题、提到出图模型或代码工具的行 |
| `text_head.py` | 任意长文本 | 字节数、行数、标题、去掉 HTML 的前 N 行 |
| `issue_digest.py` | GraphQL 返回的一个 issue | 状态、日期、评论数、正文开头、前几条评论 |
| `model_file_sizes.py` | ModelScope 的文件列表 | 大于 50 MB 的文件及大小 |

读的是下载来的文本，所以一律用 `python3 -I` 运行：解释器默认会从脚本所在目录和当前目录加载模块，`-I` 把这两处都关掉。脚本放在这个目录里，下载的文本放临时目录，两边不混。

27 一轮另加两个，参数是文件路径，不从标准输入读：

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `agg_queries.py` | `12_repo_queries.sh` 的数据目录 | 合成后的候选池写成 TSV；屏幕上按组列出前 N 个 |
| `show_verified.py` | `02_verify_repos.sh` 的输出、分组清单 | 每组按星数排的表；复核结果里对不上的仓库名单独列出 |

28 一轮再加一个从标准输入读的（读的是网页 HTML）：

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `page_profile.py` | 一个网页的 HTML（第一个参数是正文输出几段，第二个可选是主题词的正则） | 字节数、正文取自哪一层、段落数、字数、主题词次数、标题、描述、站点、作者线索、日期范围、各级标题、正文前 N 段 |

29 一轮再加一个，参数是文件路径：

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `skill_paths.py` | 入围清单、手动指定的子技能路径（可写 `-` 省略）、`07_list_skills.sh` 的一份或多份输出 | 每行"仓库 + SKILL.md 路径"，顺序跟入围清单一致；只有 1 个 SKILL.md 的仓库自动取那一个，多技能仓库要手动指定；手动路径不在目录树里时在屏幕上报告 |

30 一轮再加两个，参数是文件路径：

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `paper_rows.py` | `14_paper_search.sh` 的一份原始返回（参数依次是序号、组别、引擎、文件；由 `14` 调用，也可以单独用） | 一行一篇：序号、组别、引擎、命中总数、被引数、年份、标题、来源、机构、标识、开放获取；读不了的返回打一行 ERR，没有命中打一行"（0 条命中）"，都不中断整批 |
| `check_doc_numbers.py` | 一份文档、一份或多份 `02_verify_repos.sh` 的输出 | 对上的仓库数；不一致的格子（仓名、列名、文档里写的、复核结果里的）；文档里有、复核结果里没有的仓库。有不一致时退出码为 1 |

31 一轮再加一个，参数是文件路径：

| 文件 | 输入 | 打印什么 |
|---|---|---|
| `readme_digest.py` | `15_fetch_readmes.sh` 抓下的一批 README，加一份要看的仓名；`summary` 模式可以带几组"名称=正则"的关键词，`lines` 模式带一个正则 | `summary`：每个仓库的字节数、标题、正文前几行、各组关键词的计数、各级标题；`lines`：命中正则的行，每个仓库最多若干行。没有 README 的单独标出 |

## 与会话原始命令的差异

会话里的命令是临时写的，散落在各处，并且为了适配当时的情况各有细节差异。这里的脚本是整理后的版本，做过这些改动：

- 临时文件从 `/tmp/psa_scripts/` 挪进了这个目录；下载的网页仍然只放临时目录，读完即删。
- 上面"踩过的坑"表里"blob 重试、字节数校验、404 判断、实体解码"这四行是整理时补的——会话里是靠人工看输出发现的，现在交给了脚本。
- `07_list_skills.sh` 是 20 文档那轮之后整理的：会话里是用临时命令数的 SKILL.md。失败原因的分类也从 `02` 挪进了 [lib.sh](./lib.sh)（`gh_why`），两个脚本共用。
- `helpers/` 里的五个小工具是 20、21 两轮会话里临时写的（当时放在 `/tmp`），正文原样挪进来，只在开头补了用法和理由，五个都按注释重跑过。其中 `issue_digest.py` 的用法注释第一版漏了"展开评论列表"这一步，重跑时打出的评论数是 1 而不是 18，已补上并写进注释。
- `08_code_search.sh` 是 22 文档那轮之后整理的：会话里是放在 `/tmp` 的临时脚本，查询用 `eval` 拼接；整理后改成脚本文件，补了用法、空结果怎么判断和对照查询的做法，按注释重跑过。
- `09_check_feeds.sh` 和 `10_check_pages.sh` 是 23 文档那轮新写的，会话里边用边改了六处（主题词正则、网址里的日期、xargs 分组、时区、XML 容错、接口字段）。定稿后对 151 个网址整体重跑了一遍，输入和结果存在 [data/topic-feeds/](../data/topic-feeds/README.md)。
- 23 文档的补读（Edu AI Builders 目录怎么采集）没有新脚本：读本机已有的克隆，命令是 `git show HEAD:路径`，数登记表的数字用 `python3 -I` 加一段临时脚本，脚本从标准输入读数据、路径当参数传进去；没有运行那个仓库的任何脚本。
- 13 份子代理提示词是原样保存的，没有润色；其中一处笔误（`13-C1` 里多出的反引号）也保留着，并在该文件的复盘里说明了。
- `13_web_search.sh` 和 `helpers/page_profile.py` 是 28 文档那轮会话里写的。`13` 先按 Brave 写，被限流后改成默认读 Bing RSS，定稿后对 52 组查询整体重跑过一遍（结果在 [data/ai-fde/](../data/ai-fde/README.md)）。那一轮还有三类临时命令没有整理成脚本：调 Hacker News 的 Algolia 接口（`hn.algolia.com/api/v1/search?query=…&hitsPerPage=100`）、从维基百科页面里抽参考文献（按 `cite_note` 取 `<li>`）、从页面里抽署名和发布日期（找 `datePublished`、`article:published_time`、`"author"`）。
- `helpers/skill_paths.py` 是 29 文档那轮写的：会话里先用一段临时脚本对路径，错了一位，发现后改成"先攒后认领"并加了手动路径的核对，按注释对同一份目录树重跑过，79 行结果与当时的清单逐行一致。那一轮还有三类临时命令没有整理成脚本：把候选池里星数高却没入围的仓库列出来、按仓库描述的正则粗筛长尾数量、交叉核对文档表格里的数字与 `05` 的复核结果（后两类都要自己定义 TSV 的列名；对账这一步在 30 一轮整理成了 `check_doc_numbers.py`）。
- `14_paper_search.sh` 和 `helpers/paper_rows.py` 是 30 文档那轮会话里写的：先试 Semantic Scholar 和 arXiv 官方接口（都是 429），再试 OpenAlex 默认的 `search`（不对题），最后定稿为 OpenAlex 的 `title_and_abstract.search` 加 arXiv 搜索页。定稿后对 29 组查询整体重跑过一遍（结果在 [data/socratic-scaffold/](../data/socratic-scaffold/README.md)）。另有 4 组补查（Tutor CoPilot、CodeHelp、Khanmigo、study mode）是从临时清单跑的，当时只看了屏幕输出；存档前用 `paper_rows.py` 对同一批原始返回重新拆了一遍，存成 `04b`。
- `helpers/check_doc_numbers.py` 是把 29、30 两轮的临时对账命令整理成的，正文原样新写，按注释对 29、30 两份文档各跑过一遍（各对上 76、55 个仓库，0 格不一致）。30 那轮还有几类临时命令没有整理成脚本：把候选池里星数高却没入围的仓库列出来、按仓库描述的正则粗筛长尾数量、给 80 份 SKILL.md 的开头出摘要（`11_skill_heads.txt` 就是它的输出）、抓 arXiv 摘要页取摘要块（存成 `12_key_abstracts.txt`）、顺着知乎文章和清单把大仓库补进入围清单。
- `15_fetch_readmes.sh` 和 `helpers/readme_digest.py` 是把 29、30、31 三轮的临时命令整理成的：抓 README 的循环、给 README 开头出摘要并按关键词计数的脚本、按正则摘行的脚本。定稿后用它们对入围的 129 个仓库重新生成了一遍摘要，对 28 个关键项目重新摘了关键行（结果在 [data/teacher-whiteboard-exam-tools/](../data/teacher-whiteboard-exam-tools/README.md)）。31 那轮还有几类临时命令没有整理成脚本：按描述的正则过滤候选池、把 awesome-iwb 清单的一节抽成文本、查 WeduBoard 的提交数和发布数。
- 32 文档那轮用的全是现成脚本（`12`、`02`、`15`、`readme_digest.py`、`check_doc_numbers.py`、`06`），没有新脚本；有三类临时命令没有整理：按仓名和描述的正则过滤候选池、把网页转成文字、按关键词从页面文字里截节选（结果在 [data/xhs-twitter-fetch-tools/](../data/xhs-twitter-fetch-tools/README.md)）。不带登录的四项检查是手写的 `curl`，记在那一轮数据的 `09_live_check/live_check.txt` 里。
- 33 文档那轮用的也全是现成脚本（`12` 跑了两轮、`02`、`15`、`readme_digest.py`、`check_doc_numbers.py`、`06`），没有新脚本；有五类临时命令没有整理：按查询组挑入围清单的 `poolpick.py`、给草稿打补丁的 `fix33.py` 到 `fix33e.py`（每处替换都断言恰好命中一次，五轮共 66 处）、从搜索的原始返回里导出四组查询的前 20 名、从中国政府网的网页文字里按条号截法条、用 `gh api repos/…/license` 取许可文件的开头（结果在 [data/live-concert-video-editing/](../data/live-concert-video-editing/README.md)）。`oil-oil/video-editor` 的 SKILL.md 和脚本是接口读的，存了一份副本只为核对它写了什么，没有运行。
- 脚本里的示例查询只是当时几十组查询里的一小部分，用来演示三种搜法。
