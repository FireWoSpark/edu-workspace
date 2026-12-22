# 网页搜索给的线索，以及逐条的核对结果

调研日 2026-12-21 至 12-22。网页搜索工具一共用了 5 次（一次只发一个），下面记每次给出的仓库和主笔随后的处理。星数见 `05_verify_repos.txt`。

| 搜索词 | 给出的线索 | 处理 |
|---|---|---|
| WeduBoard 教师白板 开源 AI 出题 wy51ai | 官网 weduboard.com、GitCode 镜像、kgabc.com 介绍页、hotrepo.ai 项目页、defapi.org 的部署教程 | 官网和 kgabc 介绍页读了原文，用来核对外围说法（31 文档 §10）；hotrepo.ai 抓取失败；defapi 的教程没有读 |
| 开源 AI 出题 组卷 白板 GitHub 项目 推荐 教师 2026 类似 WeduBoard | youufis/SmartKBS、BBkjdayup/BCTK、Exam Generator 多智能体（介绍文章）、Exameow、EtherealMingo/university-teacher-skills、Tuning-Luna/question-bank-management-system、moyetian/kaoyan_chain、Whiteboard AI Tutor、qdriven/goqa-feeds | SmartKBS、BCTK、Exameow、university-teacher-skills 入围；Tuning-Luna 的题库管理系统（1 星，课程设计）和 kaoyan_chain（4 星）核对后不入围；"Whiteboard AI Tutor"在第四次搜索里找到仓名；Exam Generator 没有找到仓库；goqa-feeds 没有核对 |
| open source AI whiteboard teacher generate questions from handwriting … | jeevan10017/GnexFlow、Drawva、Whiteboard AI Tutor（约 580 星）、OpenMAIC、excalidraw-with-AI、excalidraw_ai | GnexFlow（8 星，协作白板加形状识别）和两个 excalidraw 的 AI 分支（2 星、0 星）核对后不入围；Drawva 没有找到仓库；OpenMAIC 见 21 文档 |
| "Whiteboard AI Tutor" github … | molly554/whiteboard-ai-tutor 及演示页、Hugging Face Space | 入围，见 31 文档 §7 |
| GitHub 开源项目 AI 智能出题 自动组卷 … star 最多 | heshengtao/exameow、JacksonHe04/QuAIz、SakurakoujiHakuya/online-exam-ai-platform、youufis/SmartKBS、cyberdaddyleo/workstation-teacher、five-plus-one/AI-Marker-Suite、MathCyclus、OCRAutoScore | Exameow、SmartKBS、workstation-teacher 入围主榜；AI-Marker-Suite 进"备课、讲评与批改"一节；MathCyclus 第一轮搜索已经找到；QuAIz（2 星）和 online-exam-ai-platform（5 星）核对后不入围；OCRAutoScore 没有找到仓库 |

另外两件事：

- 读 Bing RSS 的搜索脚本（playbook 的 `13`）这次跑了 6 组查询，返回的全部不相干（搜"开源 AI 出题 教师 GitHub"出来 WhatsApp 的问答），一组都没用，结果没有存。
- 对账用的清单是 awesome-iwb/awesome-iwb（中小学一体机软件清单）。它的"屏幕批注与白板软件"一节节选在 `09_weduboard_source/awesome-iwb-whiteboard-section.txt`，主笔顺着它补进了 gInk、ppInk、ICC-CE 等 8 个搜索漏掉的工具。
