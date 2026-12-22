# 19 · 3D 打印：GitHub 仓库 Top 10

> 调研日：2026-12-19。星数、fork 数、归档状态、许可证由主笔用 GitHub 仓库 API 逐一复核；项目用途来自主笔读的 README 或仓库描述。本轮没有派子代理：题目是单一领域、英文关键词可靠，主笔直接用 playbook 脚本完成。
> 证据标注：`✔` 主笔亲自读到（GitHub API、README、仓库描述）；`○` 仅见搜索摘要；`?` 未核实或没找到。
> 相关：[3D 打印等动手学科怎么和 AI 学习结合](./06-maker-3d-printing.md)（教育场景的分析在那里）· [调研是怎么做出来的](./15-how-the-agent-research-works.md) · [调研脚本](./playbook/README.md)

## 1. 结论先行

1. **主榜被四类软件占满。** 固件（Marlin 17,707 星、Klipper 12,197 星）、切片（OrcaSlicer 16,951 星、PrusaSlicer 9,572 星、Cura 7,109 星、BambuStudio 5,488 星、SuperSlicer 4,315 星）、控制界面（OctoPrint 9,264 星）、整机设计（Voron-2 4,645 星）；剩下一名是 Klipper 的安装器 kiauh（4,630 星）✔。
2. **切片软件是一棵家族树。** Slic3r（2011 年建）是源头，PrusaSlicer 基于它，SuperSlicer 和 BambuStudio 又基于 PrusaSlicer ✔。改一版切片软件是这个圈子里最常见的二次开发方式。
3. **星数比主榜更高的只有通用建模工具和 AI。** FreeCAD 36,691 星、text-to-cad 29,025 星、腾讯 Hunyuan3D-2 15,945 星、OpenSCAD 10,936 星 ✔。它们的服务对象远不止 3D 打印，所以单列在 §4。
4. **中国厂商在榜上。** 拓竹的 BambuStudio 排第 7；围绕它一年内长出了第三方的自托管控制台 bambuddy（3,560 星）✔。
5. **AI 在 2026 年集中进入这个领域。** 设计端是 text-to-cad（4 月建，已 2.9 万星）；打印环节出现了一批 Agent Skill 和 MCP 服务器（Kiln、print3d、bambu-printer-mcp、PrintLab）；监控端是 Obico 的深度学习失败检测（1,958 星）✔。
6. **搜索会漏。** 第 10 名 SuperSlicer（4,315 星）在关键词、topic、星数门槛三路搜索里都没出现，是主笔凭印象点名去查才找到的 ✔。
7. **许可证以 GPL 和 AGPL 为主。** 主榜 10 个里 5 个是 GPL 或 LGPL，5 个是 AGPL ✔。基于后者做网络服务，按协议要开源。

## 2. 口径

| 项 | 说明 |
|---|---|
| 3D 打印本体 | 仓库的主要用途是 3D 打印本身：固件、切片软件、控制与监控界面、整机与硬件设计、打印管理工具 |
| 通用建模与 AI | FreeCAD、OpenSCAD、CadQuery、MeshLab 这类通用工具，以及 AI 生成 3D 模型、text-to-CAD 项目。它们产出可以打印的模型，但主要用途不是打印，单列在 §4 |
| 不收录 | "用 3D 打印做出来的某个东西"（打印的机械臂、打印的镜子阵）；CNC、激光、绘图机软件（LinuxCNC、cncjs、LaserGRBL，另列）；模型文件库。搜索结果里有一个以 3D 打印枪支文件为内容的仓库，内容敏感，不收录也不列链接 |
| 怎么排 | 按 GitHub 星数；同时列 fork 数。Marlin 的 fork 比星数还多（0.9），因为用户习惯 fork 出去改配置、自己编译 |
| 方法 | 主笔跑了 60 多组搜索（关键词、topic、星数门槛、按作者、按名字），复核 109 个仓库的 API 数据，读了 24 个仓库的 README |

## 3. 3D 打印本体 Top 10（按星数）

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 类别 | 做什么 |
|---|---|---|---|---|---|---|---|---|
| 1 | Marlin | [MarlinFirmware/Marlin](https://github.com/MarlinFirmware/Marlin) | 17,707 | 19,740 | 2026-12-18 | GPL-3.0 | 固件 | 面向 RepRap 系 3D 打印机的固件，兼容大量 32 位 ARM 主板 ✔ |
| 2 | OrcaSlicer | [OrcaSlicer/OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer) | 16,951 | 3,724 | 2026-12-18 | AGPL-3.0 | 切片 | 开源切片软件，描述称支持 Bambu、Prusa、Voron、RatRig、Creality 等 ✔ |
| 3 | Klipper | [Klipper3d/klipper](https://github.com/Klipper3d/klipper) | 12,197 | 6,002 | 2026-12-14 | GPL-3.0 | 固件 | 把通用计算机和一个或多个单片机的算力结合起来控制打印机 ✔ |
| 4 | PrusaSlicer | [prusa3d/PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) | 9,572 | 2,425 | 2026-12-16 | AGPL-3.0 | 切片 | 把 3D 模型转成打印指令并发送给打印机，同时支持 FDM 和光固化 ✔ |
| 5 | OctoPrint | [OctoPrint/OctoPrint](https://github.com/OctoPrint/OctoPrint) | 9,264 | 1,734 | 2026-12-16 | AGPL-3.0 | 控制界面 | 给消费级 3D 打印机用的网页控制界面 ✔ |
| 6 | Ultimaker Cura | [Ultimaker/Cura](https://github.com/Ultimaker/Cura) | 7,109 | 2,178 | 2026-12-17 | LGPL-3.0 | 切片 | 基于 Uranium 框架的切片图形界面 ✔ |
| 7 | Bambu Studio | [bambulab/BambuStudio](https://github.com/bambulab/BambuStudio) | 5,488 | 1,251 | 2026-12-16 | AGPL-3.0 | 切片 | 拓竹的切片软件，基于 PrusaSlicer ✔ |
| 8 | Voron 2 | [VoronDesign/Voron-2](https://github.com/VoronDesign/Voron-2) | 4,645 | 1,098 | 2026-10-22 | GPL-3.0 | 整机设计 | Voron 2 CoreXY 打印机的设计文件，当前版本 2.4 ✔ |
| 9 | KIAUH | [dw-0/kiauh](https://github.com/dw-0/kiauh) | 4,630 | 641 | 2026-11-10 | GPL-3.0 | 安装工具 | 一键安装和更新 Klipper 及周边的脚本 ✔ |
| 10 | SuperSlicer | [supermerill/SuperSlicer](https://github.com/supermerill/SuperSlicer) | 4,315 | 538 | 2026-12-15 | AGPL-3.0 | 切片 | PrusaSlicer 的分支，README 自述"A PrusaSlicer fork (which is a slic3r fork)" ✔ |

**几点说明**

- **切片软件的家族树**（均出自 README）：Slic3r 是源头，读入 STL、OBJ、AMF、3MF 模型，转成 G-code；PrusaSlicer "originally based on Slic3r"；Bambu Studio "is based on PrusaSlicer, which is from Slic3r"；SuperSlicer 是 PrusaSlicer 的分支。OrcaSlicer 的 README 把 Slic3r 列为开源切片传统的起点，并说明它的拓竹网络插件基于拓竹的非自由库、是可选的 ✔。
- **两类固件、两类控制界面。** 固件是 Marlin 对 Klipper；控制界面是 OctoPrint 一家，对 Klipper 阵营的 Mainsail 和 Fluidd。KIAUH、Klipper、Mainsail、Fluidd、Moonraker 是一套。
- **家族树的根已经停更。** Slic3r 最后推送是 2024-06-18；它的后代 PrusaSlicer、SuperSlicer、Bambu Studio 都在活跃更新 ✔。

**落榜但值得知道（按类别）**

| 类别 | 仓库（Stars / forks / 最后推送） |
|---|---|
| 切片 | [Slic3r](https://github.com/slic3r/Slic3r) 3,688 / 1,314 / 2024-06-18；[CuraEngine](https://github.com/Ultimaker/CuraEngine) 1,859 / 935 / 2026-12-17；[UVtools](https://github.com/sn4k3/UVtools) 1,674 / 147 / 2026-12-13（光固化文件分析、校准、修复）；[Lumina-Layers](https://github.com/lumina-layer-studio/Lumina-Layers) 1,314 / 174 / 2026-12-18（全彩色平面 FDM）；[Open5x](https://github.com/FreddieHong19/Open5x) 1,210 / 182 / 2024-04-02（五轴打印）；[PancakeSlicer](https://github.com/ZimengXiong/PancakeSlicer) 1,182 / 87 / 2026-12-17（网页端切片，OrcaSlicer 引擎）；[Strecs3D](https://github.com/tomohiron907/Strecs3D) 1,110 / 47 / 2026-10-30（有限元填充优化）；[grid-apps](https://github.com/GridSpace/grid-apps) 958 / 234 / 2026-12-09（浏览器里的切片器 Kiri:Moto） |
| 固件 | [Ender3V2S1](https://github.com/mriscoc/Ender3V2S1) 3,210 / 446 / 2026-09-22（Ender 3 V2/S1 的优化固件）；[Prusa-Firmware](https://github.com/prusa3d/Prusa-Firmware) 2,123 / 1,093 / 2025-08-19；[ESP3D](https://github.com/luc-github/ESP3D) 2,019 / 505 / 2026-12-14；[Prusa-Firmware-Buddy](https://github.com/prusa3d/Prusa-Firmware-Buddy) 1,655 / 431 / 2026-12-18；[X1Plus](https://github.com/X1Plus/X1Plus) 1,066 / 84 / 2026-12-09（拓竹 X1 的第三方固件）；[RepRapFirmware](https://github.com/Duet3D/RepRapFirmware) 1,063 / 591 / 2026-12-18（Duet 主板）；[Kalico](https://github.com/KalicoCrew/kalico) 760 / 325 / 2026-12-04（"Klipper, but Limitless"） |
| 控制与生态 | [bambuddy](https://github.com/maziggy/bambuddy) 3,560 / 584 / 2026-12-18（拓竹打印机的自托管控制台，2025-11 建）；[OctoPi](https://github.com/guysoft/OctoPi) 2,679 / 382 / 2026-12-18；[Printrun](https://github.com/kliment/Printrun) 2,651 / 1,018 / 2026-11-05；[Mainsail](https://github.com/mainsail-crew/mainsail) 2,262 / 640 / 2026-12-16；[KAMP](https://github.com/kyleisah/Klipper-Adaptive-Meshing-Purging) 2,234 / 208 / 2026-09-14（自适应调平）；[Obico](https://github.com/TheSpaghettiDetective/obico-server) 1,958 / 364 / 2026-12-17（AI 失败检测）；[Fluidd](https://github.com/fluidd-core/fluidd) 1,866 / 635 / 2026-12-18；[octo4a](https://github.com/feelfreelinux/octo4a) 1,805 / 184 / 2025-08-28；[Moonraker](https://github.com/Arksine/moonraker) 1,484 / 554 / 2026-12-02；[KlipperScreen](https://github.com/KlipperScreen/KlipperScreen) 1,405 / 514 / 2026-12-17；[klipper_z_calibration](https://github.com/protoloft/klipper_z_calibration) 1,277 / 169 / 2026-10-05；[klippain](https://github.com/Frix-x/klippain) 1,213 / 275 / 2026-12-05；[klipper_tmc_autotune](https://github.com/andrewmcgr/klipper_tmc_autotune) 1,078 / 226 / 2026-12-09；[OctoDash](https://github.com/UnchartedBull/OctoDash) 1,068 / 230 / 2026-10-06 |
| 整机与硬件 | [VoronUsers](https://github.com/VoronDesign/VoronUsers) 3,355 / 1,823 / 2025-12-30（Voron 社区改装）；[EnragedRabbitProject](https://github.com/EtteGit/EnragedRabbitProject) 2,584 / 324 / 2024-01-17；[SKR-mini-E3](https://github.com/bigtreetech/BIGTREETECH-SKR-mini-E3) 2,290 / 1,980 / 2026-11-19（主板，无许可证文件）；[PositronV3](https://github.com/KRALYN/PositronV3) 2,091 / 221 / 2024-05-02；[Ender-3](https://github.com/Creality3DPrinting/Ender-3) 1,964 / 669 / 2022-02-19；[Original-Prusa-i3](https://github.com/prusa3d/Original-Prusa-i3) 1,731 / 838 / 2024-03-10；[Voron-0](https://github.com/VoronDesign/Voron-0) 1,691 / 407 / 2026-11-08；[Voron-Stealthburner](https://github.com/VoronDesign/Voron-Stealthburner) 1,318 / 299 / 2026-11-11；[VzBoT-Vz330](https://github.com/VzBoT3D/VzBoT-Vz330) 1,316 / 175 / 2025-10-08；[BoxTurtle](https://github.com/ArmoredTurtle/BoxTurtle) 1,225 / 90 / 2026-11-07；[StealthChanger](https://github.com/DraftShift/StealthChanger) 1,224 / 132 / 2026-12-12；[Voron-Trident](https://github.com/VoronDesign/Voron-Trident) 1,178 / 247 / 2026-10-22；[HevORT](https://github.com/MirageC79/HevORT) 749 / 113 / 2024-09-18 |
| 管理与资料 | [Spoolman](https://github.com/Donkie/Spoolman) 3,198 / 347 / 2026-12-17（耗材库存）；[ha-bambulab](https://github.com/greghesp/ha-bambulab) 2,545 / 317 / 2026-12-18（Home Assistant 集成）；[manyfold](https://github.com/manyfold3d/manyfold) 2,293 / 163 / 2026-12-18（3D 打印文件管理）；[awesome-3d-printing](https://github.com/ad-si/awesome-3d-printing) 2,215 / 286 / 2026-11-25（资源清单）；[Polyformer](https://github.com/Reiten966/Polyformer) 1,175 / 148 / 2025-11-13（把废塑料做成耗材）；[OpenScan](https://github.com/OpenScanEu/OpenScan) 843 / 63 / 2026-03-04（开源 3D 扫描仪） |
| 相邻领域（另列） | [cncjs](https://github.com/cncjs/cncjs) 2,676 / 643 / 2026-12-14；[LinuxCNC](https://github.com/LinuxCNC/linuxcnc) 2,571 / 1,361 / 2026-12-14；[Universal-G-Code-Sender](https://github.com/winder/Universal-G-Code-Sender) 2,298 / 829 / 2026-12-16；[LaserGRBL](https://github.com/arkypita/LaserGRBL) 1,686 / 636 / 2025-05-29 |

上表的星数和 fork 数都经 API 复核 ✔；"做什么"一栏来自仓库描述，除了个别标注 README 的。

## 4. 通用建模与 AI：星数更高，但不是专为打印（单列）

| # | 项目 | 仓库 | Stars | forks | 最后推送 | 许可证 | 是什么 |
|---|---|---|---|---|---|---|---|
| 1 | FreeCAD | [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | 36,691 | 6,621 | 2026-12-18 | LGPL-2.1 | 参数化 3D 建模软件，仓库打了 3d-printing 的 topic ✔ |
| 2 | text-to-cad | [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) | 29,025 | 2,783 | 2026-12-18 | MIT | "Design physical products with AI"，2026-04 建 ✔ |
| 3 | Hunyuan3D-2 | [Tencent-Hunyuan/Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) | 15,945 | 1,676 | 2025-10-28 | API 标 NOASSERTION | 腾讯的 3D 资产生成扩散模型，有中文 README ✔ |
| 4 | OpenSCAD | [openscad/openscad](https://github.com/openscad/openscad) | 10,936 | 1,798 | 2026-12-18 | API 标 NOASSERTION | "程序员的 Solid 3D CAD 建模器"，用代码写模型 ✔ |
| 5 | stable-dreamfusion | [ashawkey/stable-dreamfusion](https://github.com/ashawkey/stable-dreamfusion) | 8,889 | 765 | 2023-12-10 | Apache-2.0 | 文本和图片转 3D 的研究代码，2023 年后停更 ✔ |
| 6 | CadQuery | [CadQuery/cadquery](https://github.com/CadQuery/cadquery) | 6,335 | 595 | 2026-12-13 | API 标 NOASSERTION | Python 参数化 CAD 脚本框架 ✔ |
| 7 | MeshLab | [cnr-isti-vclab/meshlab](https://github.com/cnr-isti-vclab/meshlab) | 5,978 | 924 | 2026-11-02 | GPL-3.0 | 开源网格处理系统 ✔ |
| 8 | CADAM | [Adam-CAD/CADAM](https://github.com/Adam-CAD/CADAM) | 5,524 | 683 | 2026-12-16 | GPL-3.0 | 开源的 text-to-CAD 网页应用，自然语言和图片转 3D 模型 ✔ |
| 9 | Hunyuan3D-2.1 | [Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 4,786 | 699 | 2025-10-17 | API 标 NOASSERTION | 同一项目的后续版本 ✔ |
| 10 | Dust3D | [huxingyi/dust3d](https://github.com/huxingyi/dust3d) | 3,775 | 289 | 2026-12-08 | MIT | 低多边形建模软件，描述里写的是给游戏用 ✔ |

这一组放在主榜之外的理由：它们的用途是通用建模或 3D 资产生成，3D 打印只是下游之一。Dust3D 的描述直接写"for video games"。再往下的同类还有 Hunyuan3D-1（3,511 星）、OpenJSCAD（3,293 星，JavaScript 参数化 CAD）、OpenSCAD 的标准库 BOSL2（2,513 星）、Gridfinity 收纳盒的 OpenSCAD 重建（2,334 星）✔。

## 5. AI × 3D 打印：2026 年出现的一批新项目

| 仓库 | Stars | forks | 建于 | 做什么（README 原话或概括） |
|---|---|---|---|---|
| [TheSpaghettiDetective/obico-server](https://github.com/TheSpaghettiDetective/obico-server) | 1,958 | 364 | 2019-01 | 自托管的 AI 失败检测与远程监控：深度学习模型检查摄像头快照，看到"面条"、零件脱落会报警或暂停打印；配合 OctoPrint 和 Klipper ✔ |
| [Shpigford/nurb](https://github.com/Shpigford/nurb) | 724 | 81 | 2026-07 | "Agentic CAD for 3D printing"：用大白话描述零件，AI 建模，每一版都对照打印物理约束检查；Mac 应用 ✔ |
| [AFangTeam/PrintLab](https://github.com/AFangTeam/PrintLab) | 715 | 121 | 2026-11 | 3D 打印工作台，面向 Mac 和 Windows 上的 Codex 加拓竹打印机；有中文 README ✔ |
| [mfranzon/print3d](https://github.com/mfranzon/print3d) | 604 | 60 | 2026-09 | Hermes Agent 的插件：把一个想法、一张照片或一个商品链接变成切片好的打印工程 ✔ |
| [DMontgomery40/bambu-printer-mcp](https://github.com/DMontgomery40/bambu-printer-mcp) | 509 | 87 | 2026-03 | 拓竹打印机的 MCP 服务器：操作 STL、管理 3MF 打印流程；README 给了绕开拓竹软件和云的局域网方案 ✔ |
| [oliverbravery/PrintGuard](https://github.com/oliverbravery/PrintGuard) | 446 | 45 | 2025-05 | 本地运行的失败检测：轻量视觉模型看摄像头，发现面条、零件脱落、层裂就暂停并推送快照；不联网、不订阅 ✔ |
| [nberktumer/ha-bambu-lab-p1-spaghetti-detection](https://github.com/nberktumer/ha-bambu-lab-p1-spaghetti-detection) | 331 | 33 | 2024-01 | Home Assistant 的"面条检测"集成 |
| [heyixuan2/bambu-studio-ai](https://github.com/heyixuan2/bambu-studio-ai) | 330 | 23 | 2026-03 | 拓竹 3D 打印的 Agent Skill ✔（仅读描述） |
| [codeofaxel/Kiln](https://github.com/codeofaxel/Kiln) | 311 | 34 | 2026-02 | "3D 打印的开源 MCP 服务器"：AI 智能体设计、检查可打印性，然后在你自己的打印机上打印，或下单寄给你 ✔ |

设计端的 text-to-cad 和 CADAM 见 §4。这一组除了 Obico 都不到 800 星，多数是 2026 年建的；主笔只读了 README，没有安装验证。从 README 看，它们走的是同一条路：让 coding agent 接管"想法、建模、切片、发送打印"整条链，差别在接哪个 agent、哪家的打印机。

## 6. 和 06 号文档的关系（判断）

这一节是主笔的判断，不是事实。[06 号文档](./06-maker-3d-printing.md)的结论是：3D 打印与 AI 的最佳结合点是"AI 写参数化代码、孩子改参数"，不是文生 3D 模型。对应到仓库：

- **"AI 写代码"的那一端现在有现成工具。** 06 文档设想的流程需要 OpenSCAD 或 CadQuery 这类代码建模工具（§4 第 4、6 名）；2026 年出现的 text-to-cad、nurb、Kiln、print3d 把"从一句话到可打印文件"这一段接上了（§4、§5）。
- **"孩子改参数"的那一端没变。** 仍然是 OpenSCAD 一类的参数化模型最合适；BOSL2 和 Gridfinity 那种"改几个数就出另一个盒子"的项目是现成教材。
- **打印安全那一端也有了新东西。** Obico 和 PrintGuard 的失败检测，正好对应 06 文档担心的"打印排队打断迭代"和无人值守问题。效果如何，主笔没有验证。

## 7. 难点与现实差异

1. **星数集中在底层软件。** 主榜全是固件、切片、控制界面、整机设计；没有一个"应用"。用 3D 打印做出来的东西星数再高（一个 3D 打印的桌面机械臂 3,582 星、一个 3D 打印的镜子阵 2,547 星）也不在这个方向的基础设施里 ✔。
2. **搜索会漏掉熟面孔。** SuperSlicer 的描述里有 "3d printers"，但在"3d printer stars:>300"的结果里没有它 ✔。原因主笔没有查明。对策是凭记忆点名核查——这一步找回了主榜第 10 名和另列的 RepRapFirmware、Kalico、HevORT。
3. **AGPL 的影响要想清楚。** 切片软件除 Cura 外全是 AGPL，OctoPrint 也是。做在线切片或托管控制台，按协议要把改过的代码开源。
4. **生态是分裂的。** 固件分 Marlin 和 Klipper 两派；拓竹打印机的用户分成用官方云和用第三方方案（X1Plus、bambuddy、bambu-printer-mcp）两派，后者的 README 里明写"想跳过拓竹的软件和云" ✔。
5. **AI 项目都新、都小、没有验证。** §5 里除 Obico 外全是近一年建的，星数几百。README 写得都很满，实际效果要自己试。
6. **"Top 10"的边界取决于口径。** 把通用建模算进来，FreeCAD 和 text-to-cad 会排第 1、第 2，主榜 10 个里有 4 个会被挤出。本篇把边界画在"专为 3D 打印"，并在 §4 完整列出被画出去的。

## 8. 中国特殊情况

- **厂商开源的不少。** 拓竹 BambuStudio（主榜第 7）、创想三维的 Ender-3 硬件文件（1,964 星，GPL-3.0，描述自称"fully Open Source"）和切片软件 CrealityPrint（614 星）、爱乐酷的 ElegooSlicer（212 星）、创想 K1 系列的 Klipper 配置（270 星）；创想 Ender 3 的第三方优化固件有 3,210 星 ✔。以上只是星数较高的几个，没有逐家排查。
- **AI 生成 3D 模型这一端有国内项目。** 腾讯混元 Hunyuan3D-2 有 15,945 星，带中文 README ✔。
- **国内硬件在供应链上。** BIGTREETECH 的 SKR-mini-E3 主板仓库有 2,290 星、1,980 个 fork，但仓库没有许可证文件 ✔。
- **访问没有障碍。** 这一批都是代码和设计文件仓库，本机用 `gh` 全部取到数据。

## 9. 未能核实的部分

1. 各软件当前版本号、安装方式、系统支持：没有安装，也没有打开发布页。
2. text-to-cad、nurb、Kiln、print3d、PrintLab 的实际效果：只读了 README。
3. OrcaSlicer 与 Bambu Studio 的派生关系：OrcaSlicer 的 README 只把 Slic3r 列为源头，没有在前几行说明它是否直接派生自 Bambu Studio。
4. SuperSlicer 为什么搜不到：原因未查明。
5. 是否还有漏网：4,000 星以上主笔有把握没有遗漏（判断）；1,000 到 4,000 星之间靠点名核查补了十来个，仍可能有。
6. 星 / fork 比异常的小仓库：Strecs3D 23.6、FusedFilamentDesign 29.1、OpenSpool 17.9，比例高但星数少，没有查原因。
