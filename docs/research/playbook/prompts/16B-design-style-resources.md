# 子代理提示词 · 16-B 设计风格参考资源（网站）

| 项 | 记录 |
|---|---|
| 派出 | 2026-12-18，为 [16 文档](../../16-ui-design-skills-and-style-resources.md) §6；2 个子代理并行之一 |
| 返回 | 45 次工具调用，约 8.5 分钟，宿主统计 1,108,818 token |
| 主笔复核 | 75 个网址用 `05` 脚本在本机复测；Land-book、Lapa Ninja、Laws of UX 改用另一条抓取通道复读；CARI 用它的公开接口数了条目；读了 10 个页面的标题和描述 |
| 主笔改了什么 | 优设"114 篇"改为首屏 62 篇文章链接；BentoGrids"300 多组"改为 286 条；CARI"1970 年代至今"改为 90 个类别、年代到 2010 年代；补了 4 个它没查的站；Web Design Museum 的内容主笔两条通道都没读到，保持 ○。详见 16 文档 §8 |

## 提示词（原样）

```text
你是调研子代理。今天是 2026-12-18。背景：主笔在做 AI use case 调研，本轮题目是 UI 设计。用户说"不了解很多设计风格和理念"，想找：(1) 讲解各种设计风格的内容；(2) 能看到不同风格实际长什么样的展示站；(3) 可以直接用的模板或可调样例；(4) 设计理念、原则类的参考。用户在中国，资源要兼顾全球和中国。你负责网站部分；GitHub 仓库由另一个子代理负责。

## 硬性规则
1. 只读不写：不要在 /Users/patrick/innate/products/edu-workspace 下创建或修改任何文件；临时文件只放你自己新建的 /tmp 目录，结束前删除。不要安装或运行任何第三方代码。工作区里 docs/research/playbook/05_check_urls.sh 是主笔写的只读脚本，可以运行：`docs/research/playbook/05_check_urls.sh URL1 URL2 ...` 或 `-f urls文件`，输出"状态码 | URL | 标题 | 页面描述"（已处理超时、反爬、HTML 实体）。用法与状态码含义见该目录 README.md。
2. 每个入榜资源必须亲自确认 URL 可达并读出它有什么：先跑 05 脚本拿到标题和描述；描述不够说明内容的，再用 WebFetch 打开读正文（动态渲染的页面 WebFetch 可能返回空，那就如实写"仅读到标题和描述"）。
3. WebSearch 最多 8 次，很可能限流（429）：遇到就等 30 秒再试一次，仍失败就靠下面的候选逐个验证，并注明未能搜索。
4. 不要凭记忆写功能：资源"有什么"必须来自你打开的页面；页面读不到就标 `?`。免费 / 付费只写页面上写的。
5. 可达性只写验证到的：超时写"本机访问超时"；403 或验证页写"拒绝脚本访问"；返回 200 但标题是区域限制页的照实写。
6. 证据标注：`✔` = 你亲自打开页面读到内容；`○` = 只来自搜索摘要；`?` = 未核实。不得编造 URL、价格、风格名称。
7. 最终报告用中文，正文不超过 800 字（表格不计），只给结论和表格，不要贴原始输出。

## 题目：设计风格的"说明、展示、模板、理念"四类参考资源
- (1) 风格说明：解释各种设计风格是什么、长什么样，最好配示例。风格例如：极简、瑞士风格、编辑 / 杂志风、新粗野主义、玻璃拟态、新拟态、黏土拟态、Bento 网格、Y2K、蒸汽波、赛博朋克、酸性设计、Frutiger Aero、孟菲斯、包豪斯、拟物化、扁平化、终端 / 命令行风、复古未来主义。
- (2) 风格展示：能按风格或类别浏览大量真实作品——网站截图、App 截图、落地页、组件样例。
- (3) 模板与可调样例：能直接套用的模板、主题库、样式生成器；最好"切一下就能看到不同风格的同一套界面"。
- (4) 设计理念：设计原则合集、大厂设计体系指南、经典设计法则、免费的设计书或系统课程。

候选（不要凭记忆下结论，逐个验证；也欢迎补充你找到的，尤其是中文资源）：
- 风格说明类：cari.institute、aesthetics.fandom.com、webdesignmuseum.org
- 展示类：mobbin.com、saasframe.io、land-book.com、lapa.ninja、godly.website、awwwards.com、dribbble.com、behance.net、httpster.net、siteinspire.com、bestwebsite.gallery、minimal.gallery、curated.design、dark.design、components.gallery、designsystems.surf、designsystemsrepo.com、adele.uxpin.com
- 模板与样例类：neobrutalism.dev、bentogrids.com、tweakcn.com、daisyui.com、ui.shadcn.com/themes、happyhues.co、realtimecolors.com、typewolf.com、neumorphism.io、ui.glass、cssgradient.io
- 理念类：lawsofux.com、principles.design、designbetter.co、m3.material.io、developer.apple.com/design/human-interface-guidelines、carbondesignsystem.com、fluent2.microsoft.design、ant.design、arco.design、semi.design、tdesign.tencent.com、nngroup.com/articles、interaction-design.org、refactoringui.com
- 中文：uisdc.com、hao.uisdc.com、zcool.com.cn、ui.cn、huaban.com、woshipm.com；请再用搜索找一找中文的"设计风格大全 / 设计风格介绍"类内容（例如优设上的风格专题、知乎或公众号的系统梳理），以验证结果为准。

## 报告格式
1. Top 10 参考资源表（四类合计排 10 个，写明排序依据）：排名｜名称 + URL｜类别（1 / 2 / 3 / 4）｜有什么（来自页面）｜免费 / 付费（页面写的）｜国内可达性｜标注
2. 分类清单（每类最多 6 个，同样的列；与 Top 10 重复的不用再列，写"见 Top 10 第 N 名"即可）
3. "风格名词表"：把你打开的页面里能确认的设计风格名称列出来（中英文对照，注明出处 URL）。用户最需要这个表，务必只写页面上确实出现的，不要自己补充
4. "排序依据与口径"
5. "未能核实"（包括哪些候选没读到内容）
```

## 复盘：这段提示词为什么这样写

- **和 14-M3 是同一个模板，只换了题目。** 对比两份的"硬性规则"，差别只有一处：规则 1 从"自己用 curl 抓"改成"直接跑 `05` 脚本"。候选域名给了约 60 个，所以它没怎么靠搜索也出了结果（WebSearch 只用了 4 次）。
- **"风格名词表"是这份提示词特意要的。** 用户原话是"不知道很多设计风格和理念"，所以除了资源表，还要求它把页面上确实出现的风格名称列出来，并且写明"只写页面上确实出现的，不要自己补充"。回来 20 多个名字，每个带出处。
- **"数数"类数字走样了两处。** 优设"114 篇"（主笔首屏数到 62）、BentoGrids"300 多组"（主笔数到 286）。主笔的推断：页面是前端渲染的，它用另一条通道读到的可能是多页合并后的数字。对策写进了主笔自己的流程：凡是"多少篇 / 多少个"的数字，主笔自己数一遍；数不了的就写"子代理报的数，未能复核"。
- **两条抓取通道的结论不能混着写。** 它对本机脚本被拦的站（Land-book、Lapa Ninja、Web Design Museum）改用另一条通道读到了内容，于是在"国内可达性"一栏写"换通道可读全文"。这句话对用户没有意义——用户用的是浏览器，不是这两条通道里的任何一条。所以主笔在文档里把可达性拆成三列的意思：本机脚本状态码、另一通道是否读到、浏览器能否打开（后者没有验证，就写没有验证）。
- **它比 16-A 便宜一个量级。** 约 111 万 token，对比 16-A 的约 359 万。候选是现成的域名，打开、读描述就够了，不需要在大仓库里翻目录。
