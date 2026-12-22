=== NanmiCoder/cc-haha（README 19315 字节）
  头  # cc-haha
  头  **简体中文** · [English](README.en.md)
  头  cc-haha 是一个**桌面端 Claude Code 工作台**：多会话与全局搜索、分支 / Worktree 启动、Diff 审阅、内置浏览器预览、图形化权限审批、模型自选（Claude / ChatGPT / Grok / 预设 / 本地端点）、图片生成、MCP 与 SubAgent 可视化管理、Agent Teams 协作工作台
  命  197:- **模型自选**：Claude / ChatGPT / Grok 官方账号可直接登录；DeepSeek、Kimi、智谱 GLM 等第三方 API 有现成预设；LM Studio、Ollama 的本地模型也接得上。
  命  234:| 桌面 APP | Electron |
  命  247:- [Electron](https://github.com/electron/electron)：跨端桌面应用能力与工程实践。
=== davila7/claude-code-templates（README 13351 字节）
  头    &nbsp;&nbsp;&nbsp;
  头    &nbsp;&nbsp;&nbsp;
  头    &nbsp;&nbsp;&nbsp;
  命  100:Claude Code is configured through small files: skills, subagents, slash commands, hooks, MCP servers and settings. Claude Code Templates collects more than 1,980 of t
  命  102:Every pull request is checked by Claude Code's plugin validator and scanned by [NVIDIA SkillSpector](https://github.com/NVIDIA/skillspector).
  命  113:npx claude-code-templates@latest --skill creative-design/frontend-design
  命  118:  --command testing/generate-tests \
  命  128:npx claude-code-templates@latest --skill creative-design/frontend-design
  命  147:| **Commands** | 288 | Custom slash commands | `/generate-tests`, `/optimize-bundle-size`, `/security-audit` |
  命  157:Live counts: [`dashboard/public/counts.json`](dashboard/public/counts.json).
=== OpenCoworkAI/open-cowork（README 17546 字节）
  头    • Open Source Claude Cowork • One-Click Install 
  头  ---
  头  Open Cowork is a free, open-source AI agent desktop application for Windows and macOS. It wraps Claude Code, OpenAI, Gemini, DeepSeek, and other AI models into a user-fri
  命  30:Open Cowork is a free, open-source AI agent desktop application for Windows and macOS. It wraps Claude Code, OpenAI, Gemini, DeepSeek, and other AI models into a user-
  命  38:It provides a sandboxed workspace where AI can manage files, generate professional outputs (PPTX, DOCX, XLSX, etc.) through our built-in **Skills** system, and **conne
  命  49:|               | MCP & Skills | Remote Control | GUI Operation |
  命  58:- **GUI Operation**: Control and interact with various desktop GUI applications on your computer. **Recommended model: Gemini-3-Pro** for optimal GUI understanding and
  命  60:- **Skills System**: Built-in workflows for PPTX, DOCX, PDF, XLSX generation and processing. **Supports custom skill creation and deletion.**
  命  78:### 2. Generate PPT from Files 📊
  命  82:### 3. Generate XLSX Spreadsheets 📉
=== antongulin/opencode-skill-creator（README 7399 字节）
  头  # OpenCode Skill Creator
  头  Create, evaluate, and improve OpenCode skills with a bundled workflow skill and TypeScript plugin.
  头  [Website](https://skillcreator.page/) · [Documentation](https://skillcreator.page/docs/) · [Examples](examples/docker-compose-helper/) · [npm](https://www.npmjs.com/packa
  命  1:# OpenCode Skill Creator
  命  3:[![OpenCode Skill Creator — Build better skills. Create. Evaluate. Improve.](docs/assets/readme-hero.png)](https://skillcreator.page/)
  命  5:Create, evaluate, and improve OpenCode skills with a bundled workflow skill and TypeScript plugin.
  命  11:[Website](https://skillcreator.page/) · [Documentation](https://skillcreator.page/docs/) · [Examples](examples/docker-compose-helper/) · [npm](https://www.npmjs.com/pa
  命  18:npx opencode-skill-creator install --project
  命  23:> Use opencode-skill-creator to create a skill that reviews Docker Compose files.
  命  25:The project flag scopes **plugin configuration** to that project. At startup, the plugin still installs its bundled skill in the user-level OpenCode skills directory: 
=== liuxingqitd/skills-hub（README 5092 字节）
  头    One place to view, sync, install, and organize skills for all your AI coding agents.
  头    •
  头  ---
  命  44:Skills Hub scans the skills installed by your local AI coding agents and presents everything in a unified dashboard.
  命  46:- **Unified Dashboard** — Card grid or list view showing every skill's installation status per agent
  命  49:- **Global Rules Editor** — Edit each agent's instruction/rule files from one UI with live preview
  命  72:### Users: Install the Desktop App
  命  114:**Next.js 15** + **React 19** + **TypeScript** + **Tailwind CSS v4** + **Tauri 2**. Desktop client reads the local filesystem directly — zero external dependencies.
  命  136:- [x] Desktop client (Tauri)
  命  138:- [x] Global rules editor
=== tddworks/SkillsManager（README 8480 字节）
  头  # Skills Manager
  头  A macOS application for discovering, browsing, installing, and tagging skills for AI coding assistants. Manage skills for Claude Code and Codex from GitHub repositories o
  头  ## Features
  命  25:- **Global Custom Tags** - Create tags to organize skills across all catalogs
  命  28:- **Split-Pane Editor** - Edit local skills with live markdown preview
  命  38:| Codex | `~/.codex/skills/public` | OpenAI's code generation tool |
  命  77:2. In the Tags section, click "+ add" to create a new tag
  命  78:3. Tags are global labels - once created, they appear in the filter bar across all views
  命  96:### Xcode (with SwiftUI Previews)
  命  98:The project uses [Tuist](https://tuist.io) to generate Xcode projects with SwiftUI preview support.
=== MichengAI/dsh-skills-manager（README 22444 字节）
  头  # DSH Skills Manager
  头    **统一管理本机与项目技能，从 GitHub 安装、预览更新并备份回退**
  头    [简体中文](README.zh-CN.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](READM
  命  43:![全局技能管理界面](assets/screenshots/skills-manager-v2-preview.webp)
=== shenysun/skills-manager（README 16362 字节）
  头  # Skills Manager
  头  **English** | [简体中文](README.zh-CN.md)
  头  Manage your agent skills **from the conversation**: one `npx` command installs the manager skill, and from then on you just ask your agent — install, import, distribute, 
  命  14:> **CLI-first, conversation-driven.** This is `skills-manager-cli` — a terminal/npm tool with an optional local web dashboard. It is not a desktop app; if you were loo
  命  27:## Why this instead of `gh skill` / `npx skills` / the desktop app?
  命  31:| Primary UI | **Agent conversation** (manager skill) + CLI | GitHub CLI | CLI | Desktop GUI |
  命  39:| Install | `npx skills-manager-cli` | `gh extension` | `npx skills` | Desktop download |
  命  75:That is the whole setup. Bootstrap creates the skill hub (`~/.skills-manager`), installs the **manager skill** into it from the bundled copy, and mounts it (symlink) i
  命  85:Content moves into the hub, originals become symlinks (backed up first). Prefer to preview it yourself first? `skills-manager init --dry-run`.
  命  94:skills-manager init --dry-run          # preview importing existing runtime skills
=== skilltoAI/skillto-ai-studio（README 29770 字节）
  头  ## 安装 Skillto.ai Studio
  头  - **Apple Silicon Mac 测试版** · macOS 14+，从 [Mac 构建记录](https://github.com/skilltoAI/skillto-ai-studio/actions/workflows/mac-arm64.yml) 中选择成功的运行，登录后下载 Artifacts 内的 Studio-ma
  头  - **Windows x64 本机工作台** · 从 [v0.4.65 预发行](https://github.com/skilltoAI/skillto-ai-studio/releases/tag/v0.4.65) 下载并运行 Minimal 或 Full 的 **Setup.exe**。安装完成后，从开始菜单打开 **Skillt
  命  21:## 安装 Skillto.ai Studio
  命  23:- **Apple Silicon Mac 测试版** · macOS 14+，从 [Mac 构建记录](https://github.com/skilltoAI/skillto-ai-studio/actions/workflows/mac-arm64.yml) 中选择成功的运行，登录后下载 Artifacts 内的 Studio
  命  25:- **Windows x64 本机工作台** · 从 [v0.4.65 预发行](https://github.com/skilltoAI/skillto-ai-studio/releases/tag/v0.4.65) 下载并运行 Minimal 或 Full 的 **Setup.exe**。安装完成后，从开始菜单打开 **Ski
  命  32:使用本分支配套工作台、[官网 CLI 技能](skills/skillto-ai-studio-cli/references/cli.md#普通用户商品与资产)、Node.js 22+ 和 Python 3.11+。Windows 安装版可用当前用户环境变量 `STUDIO_CONSUMER_CLI` 指向已安装 CLI 技能内的 
  命  39:请从 https://github.com/skilltoAI/skillto-ai-studio 为当前 Windows 用户安装并打开工作台和当前客户端的 Skills。先按 README 核对系统架构、已有实例和 GitHub Release 中 Setup.exe 的 SHA-256，再运行适用的安装器。安装后核验工作台健康
  命  47:请从 https://github.com/skilltoAI/skillto-ai-studio 为当前客户端安装技能。首次安装先问“本机或局域网直连，还是通过长连接访问远程 Studio PC？”已有连接选择则复用。远程模式收集 PC 可达的中继地址。再读取当前版本 apps/stass/work_catalog.json，询问
  命  50:Claude Code 上传分镜成片时，确认已安装 `skillto-ai-studio-ip-storyboard`，在受信任的项目中运行 `claude mcp list` 核对 STASS 连接。工具列表应包含 `studio_media_action` 和 `rewrite_action`。按[成片浮窗操作](skills/
=== vercel-labs/skills（README 6311 字节）
  头  # skills
  头  CLI for the open agent skills ecosystem. Discover reusable agent instructions at [skills.sh](https://skills.sh).
  头  Supports **OpenCode**, **Claude Code**, **Codex**, **Cursor**, and [74 more](docs/agents.md).
  命  26:npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code
  命  32:npx skills use vercel-labs/agent-skills@web-design-guidelines --agent claude-code
  命  40:# Scaffold a new SKILL.md
  命  57:| [`npx skills init [name]`](docs/commands.md#skills-init) | Create a `SKILL.md` template |
  命  58:| [`npx skills config`](docs/commands.md#skills-config) | View, edit, and validate YAML config |
  命  93:- [Creating skills](docs/creating-skills.md): `SKILL.md` frontmatter, discovery paths, and plugin manifests
