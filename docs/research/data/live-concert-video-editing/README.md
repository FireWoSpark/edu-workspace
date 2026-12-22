# data/live-concert-video-editing：33 号文档的原始数据

调研日 2026-12-22。所有文件都是只读采集的原始结果，对应 [33 号文档](../../33-live-concert-video-editing-plan-video-editor-and-top-10.md)。脚本在 [playbook](../../playbook/README.md)。没有克隆、安装或运行任何第三方仓库，全部通过 GitHub 接口读文件。`11_video-editor-source/` 里存着 `oil-oil/video-editor` 的源文件副本，只为核对它的 SKILL.md 和脚本写了什么，不要运行。

## 怎么来的

| 步骤 | 用的工具 | 结果文件 |
|---|---|---|
| 来文原文 | 用户贴来的文字，加了三行说明后原样存档 | `00_laiwen_source_text.txt`（三段回答加用户的请求；33 文档 §4、§5 引用的说法以它为准） |
| GitHub 搜索第一轮 70 组（剪辑器 15、音频 6、听写与字幕 9、找画面 9、画面 12、节拍与同步 6、中文与场景 4、只搜 README 6、文件名限定的代码搜索 3） | `12_repo_queries.sh` | `01_queries_input.tsv`（查询原文，三列：组别、类型、查询）、`02_queries_summary.tsv`（每组命中总数和本页条数） |
| GitHub 搜索第二轮补查 8 组 | 同上 | `01b_queries_round2.tsv`、`02b_queries_summary_round2.tsv` |
| 合成候选池 | `helpers/agg_queries.py` | `03_search_raw.tsv`（1,240 行）、`03b_search_raw_round2.tsv`（132 行）。**都没有表头**，9 列依次是：仓库、星数、fork 数、最后推送、是否归档、许可证、命中的查询组、仓库描述（截到 110 字）、代码搜索命中的路径 |
| 入围清单 | 手工挑选，按组写 | `04_shortlist.tsv`（116 个仓库；`# ----` 开头是组名，共 11 组） |
| 仓库复核 | `02_verify_repos.sh -f`；另补核 4 个 | `05_verify_repos.txt`（120 行，全部取到）。每行：星数、fork 数、比例、仓名、最后推送、建仓日期、归档标记、许可证、描述 |
| 抓 README | `15_fetch_readmes.sh` | 入围 116 个的 README 全部取到（取不到的清单是空的，没有存） |
| 读 README 开头并按关键词计数 | `helpers/readme_digest.py summary` | `06_readme_digest.txt`（116 段） |
| 摘关键行 | `helpers/readme_digest.py lines` | `07_key_lines.txt`（116 段，1,420 行；是 33 文档各表里"它怎么做""要注意"几栏的依据） |
| 许可原文 | `gh api repos/<仓库>/license`，取解码后的前 40 行 | `08_license_notes/`（9 个文件：接口识别成 `NOASSERTION` 的仓库，加 madmom 和 OpenShot） |
| 法律条文 | `curl` 中国政府网，临时脚本按条号截 | `09_legal/zhuzuofa_excerpt.txt`（《著作权法》第三十九、五十二、五十三条的原文） |
| 关键项目的 README 原文 | 从抓下来的 README 里挑 | `10_readmes_key/`（44 份：Top 10、备选里引了原文的、来文点名的、另列的几个，加补核的 VideoSync 和 no-strobe） |
| `video-editor` 的源文件 | `gh api` 读文件和文件树 | `11_video-editor-source/`（SKILL.md、README.md、`scripts/` 下 7 个 `.py`、`_file_tree.txt`） |
| 四组查询的前 20 名 | 临时脚本从搜索的原始返回里导出 | `12_query_top20/`（4 个 TSV：`剪辑 skill`、`concert video`、`live concert`、`演唱会`；前两行是 `#` 开头的说明） |

## 读的时候要知道的

- 两个候选池都没有表头行，是 9 列；星数和 fork 数是搜索当天的近似值，文档里引用的数字一律以 `05_verify_repos.txt` 为准。
- **入围的 116 个里有 29 个不在候选池里**（拿清单逐个对过两个池）：来文点名的 3 个（opencut-classic、OpenCut-AI、reelterminal）、video-editor 同作者的 2 个，和 24 个业内熟知的仓库（Ultralytics、Real-ESRGAN、Demucs、librosa、FFmpeg、LosslessCut、SAM 2、RIFE 实用版、CLIP 和 open_clip、Qwen 两个 VL 仓库等）。这 29 个是主笔按记忆或按来文写进入围清单、再用接口复核的；Top 10 的第 2、3 名（Ultralytics、Real-ESRGAN）就是这样补进来的。原因是 `12_repo_queries.sh` 按仓库名和描述搜，而这些仓库的名字和描述里没有查询用的那些词（比如 Ultralytics 的描述里没有"tracking"，Real-ESRGAN 的描述写的是"image/video restoration"）。**按问题搜工具时，搜索结果不能当成全集，要把业内默认的选项逐个查一遍。**
- 从 1,372 个候选里挑入围清单这一步，用的是会话里的临时脚本 `poolpick.py`（按查询组分组、用仓名正则去掉抢票和凑数的、每组按星数打印前 N），没有整理成脚本。
- 入围清单里有 3 个仓名是错的（接口返回 404）：marqo-Foundation/marqo、nihui/real-esrgan-ncnn-vulkan、mifi/losslesscut，前两个删掉，第三个改成 mifi/lossless-cut。QwenLM/Qwen2.5-VL 和 QwenLM/Qwen3-VL 两个名字被接口解析到同一个仓库，所以复核文件里只有一行，清单里却是两个名字。
- `05_verify_repos.txt` 的最后 4 行是定稿前补核的，不在入围清单里：baowenbo/DAIN（草稿里写"已归档"，查了是没有）、allisonnicoledeal/VideoSync、redoskance/no-strobe、metavida/concert-split（这三个是第一轮 `concert video` 和第二轮 `live concert` 搜出来的演唱会专用小仓库）。
- 许可证一栏是接口的识别结果：`NOASSERTION` 是没识别出来，不等于没有许可证。这次逐个读了原文（`08_license_notes/`）：UVR 的许可文件正文是 MIT，前面加了一段"只覆盖 UVR 自己的代码、模型各有各的许可"的说明；vid.stab 是 LGPL-2.1 或更新；FFmpeg 的多数文件是 LGPL-2.1 或更新；CodeFormer 和 ProPainter 是 S-Lab License 1.0，只许非商业使用；Waifu2x-Extension-GUI 只许个人使用，商用要买它的高级版；GFPGAN 是 Apache-2.0 加第三方组件的例外；madmom 的源代码是 BSD 一类，模型文件另有许可；OpenShot 是 GPL-3.0。`none` 是仓库里没有许可证文件。
- `06_readme_digest.txt` 里的计数只用来分档："转写 0"不等于没有这个功能，可能写在别的文档里。判断一个项目有没有某项功能，要看 `07_key_lines.txt` 或 `10_readmes_key/` 里的原文，最好再抓一次 README 用 `grep` 核对。
- `08_license_notes/` 每个文件的前三行是主笔加的说明（仓名、文件名、接口识别结果、来源链接），其余是许可文件的前 40 行原文。GFPGAN 那份前三行后面的第 8 行是它自己的总说明，列在后面的第三方组件没有截全。
- `11_video-editor-source/` 是第三方源码。主笔只把它当文本读，没有执行；`_file_tree.txt` 是接口返回的文件清单（49 个文件）。
- `12_query_top20/` 里的星数是搜索当时的值，和 `05_verify_repos.txt` 可能差几个。`03_search_raw.tsv` 每个仓库只保留第一次命中的查询组，查不出"某个查询具体返回了哪 20 个"，所以把这四组单独导出。
- 定稿前的复核改掉了一批草稿里的错误，都是写草稿时凭印象写的：FilmCraft 被写成"没有 agent 接口"（README 里有"Built for agents"一节，650 多个引擎命令，能按 MCP 调用）；OpenReel Video 被写成"没有看到"（README 里有接入指南和 MCP 的链接）；OpenFilm 被写成"偏从零生成"（README 写着也能用自己的素材库）；Orcah Studio 被写成"YOLO、DeepFace、Whisper 一起上"（README 里没有 YOLO 和 DeepFace）；DAIN 被写成"已归档"；UVR 被写成"自写许可"；pyVideoTrans 被写成"翻译要配大模型的 key"（README 里也有 Google、微软这类传统机器翻译）；"搜'演唱会'出来的全是抢票软件"（前 20 个里是 6 个）。
- 网页搜索用了 1 次（找《著作权法》里表演者权的条文），搜索结果没有存档；条文原文是随后从中国政府网取回、存在 `09_legal/` 的。

## 没有存下来的

- 搜索的原始返回（两轮各 70 份和 8 份 JSON）读完已删，只导出了 `12_query_top20/` 的四组；要看别的查询，用 `01` 里的原文重跑 `12_repo_queries.sh`。
- 抓下来的 README 共 117 份，只存了 `10_readmes_key/` 里的 44 份；其余的要用 `04_shortlist.tsv` 重跑 `15_fetch_readmes.sh`。
- `oil-oil/video-editor` 只存了 SKILL.md、README 和 7 个 Python 脚本，没有存启动脚本、测试和凭据小网页；作者的介绍文章在 `outputs/oiloil-clone/articles/open-source-video-editor-skill/`，没有复制到这里。
- 《著作权法》网页的 HTML 没有存，只存了三条的节选。
- 会话里的临时脚本：挑入围清单的 `poolpick.py`、给草稿打补丁的 `fix33.py` 到 `fix33d.py`、导出前 20 名和截法条的两段一次性代码，都没有整理进 playbook。

## 重跑

```bash
cd docs/research/playbook
export https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780
./12_repo_queries.sh ../data/live-concert-video-editing/01_queries_input.tsv /tmp/lv-again   # 第一轮 70 组，几分钟；第二轮换成 01b_queries_round2.tsv
python3 -I helpers/agg_queries.py /tmp/lv-again /tmp/lv-pool.tsv 0          # 合成候选池；最后的 0 是不往屏幕上打印
./02_verify_repos.sh -f ../data/live-concert-video-editing/04_shortlist.tsv > /tmp/lv-verified.txt
./15_fetch_readmes.sh -f ../data/live-concert-video-editing/04_shortlist.tsv -o /tmp/lv-readmes   # 组名行和空行自己会跳过
python3 -I helpers/check_doc_numbers.py ../33-live-concert-video-editing-plan-video-editor-and-top-10.md ../data/live-concert-video-editing/05_verify_repos.txt
```

`15` 的输出目录要给一个新的空目录（里面已有同名文件就不再请求）。`02_verify_repos.sh` 直接跟仓名可以单个复核（例如 `./02_verify_repos.sh baowenbo/DAIN`）。
