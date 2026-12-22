=== xingkongliang/skills-manager（README 18445 字节）
  头    One app to manage AI agent skills across all your coding tools.
  头    🎬 <a href="https://www.youtube.com/watch?v=DJ9RIX8nbow">1.5-min intro (YouTube)</a>
  头    &nbsp;·&nbsp;
  命  69:- **Your agents can manage skills** — Claude Code, Codex, Grok Build and the rest can install a skill, deploy it to another agent, or report what is where, by driving 
  命  79:- **Skill preview and source inspection** — Read `SKILL.md` / `README.md`, inspect source metadata, and compare local content with the upstream version inside the app.
  命  83:- **Flexible app settings** — Configure repo path, sync mode, theme, text size, language, tray behavior, proxy, Git remote, update checks, and the order agents appear 
  命  124:The Dashboard offers a one-time setup: pick the agents that should be able to do it, and the app installs the [`manage-skills`](skills/manage-skills/SKILL.md) skill a
  命  138:- **Sign in with GitHub** (recommended): an 8-digit device-flow sign-in creates a private `skills-manager-backup` repository for you. The token is stored in the OS ke
  命  147:- **Snapshots & restore**: manual backups create snapshot versions; open the Backup page history to restore any of them. A restore first saves the current state as it
  命  170:| Desktop | Tauri 2 |
=== refly-ai/refly（README 16793 字节）
  头  # Refly — Agent Skills Builder Powered by Vibe Workflow
  头  [APIs for Lovable](#use-case-1-api-integration) · [Webhooks for Lark/Feishu](#use-case-2-webhook-for-lark-feishu) · [Skills for Claude Code](#use-case-3-skills-for-claude
  头  Skills are not prompts. They are durable infrastructure.
  命  5:# Refly — Agent Skills Builder Powered by Vibe Workflow
  命  69:- 📘 **[Self-Deployment Guide](https://docs.refly.ai/community-version/self-deploy/)**  
  命  70:  *(Recommended for Developers)* Step-by-step guide to deploying Refly on your own server using Docker.
  命  72:- 🔌 **[API Reference](https://github.com/refly-ai/refly/tree/main/docs/en/guide/api)**  
  命  84:| 🔧 **Build my first workflow** | [Create a Workflow](#create-your-first-workflow) | 5 mins |
  命  104:### 🎯 Construct with Vibe (Copilot-led Builder)
  命  137:Refly is designed to be the universal bridge between your existing enterprise toolchain and the next generation of agentic runtimes.
=== qufei1993/skills-hub（README 3042 字节）
  头  # Skills Hub
  头  **Install once, sync everywhere.**
  头  One place for your AI Agent Skills. Install them once, then sync them to the coding tools and projects you use.
  命  22:- **Manage through AI**: Ask your coding agent to install, update, and organize Skills using the same library as the desktop app.
  命  31:## Preview
  命  47:For AI management, open **Settings → AI Management → Enable in one click**. No Node.js or npm is required. See the [setup guide](https://aiskillshub.link/docs/ai-manag
  命  51:- [User guide](https://aiskillshub.link/docs) · [Troubleshooting](https://aiskillshub.link/docs/settings)
=== Dimillian/CodexSkillManager（README 1016 字节）
  头  # Codex Skill Manager
  头  Codex Skill Manager is a macOS SwiftUI app built with SwiftPM (no Xcode project). It manages local skills for Codex and Claude Code, renders each `SKILL.md`, and lets you
  头  ## Features
  命  5:Codex Skill Manager is a macOS SwiftUI app built with SwiftPM (no Xcode project). It manages local skills for Codex and Claude Code, renders each `SKILL.md`, and lets y
  命  9:- Render `SKILL.md` with Markdown, plus inline reference previews
=== jiweiyeah/Skills-Manager（README 10813 字节）
  头  # Skills Manager
  头  > **A unified desktop application for managing AI coding assistant skills.**
  头  > Seamlessly organize, sync, and share skills for **Claude Code, Codex, Opencode** and other AI tools.
  命  3:> **A unified desktop application for managing AI coding assistant skills.**
  命  20:**Skills Manager** is a modern desktop application designed to solve the fragmentation of AI assistant skills configurations. Instead of managing skills and prompts se
  命  33:- **⚡ High Performance**: Built with **Rust** and **Tauri 2.0** for a lightweight, blazing-fast experience.
  命  37:- **🎨 Modern UI**: Beautiful Raycast-style interface built with React 19, Tailwind CSS v4, and Radix UI.
  命  85:2. **Setup**: On first launch, the app will guide you to select your skills storage directory.
  命  90:A companion command-line tool ships with every release for terminal-first workflows: SSH/headless machines, dotfiles setup scripts, and quick status checks. It reads a
  命  95:skm init                          # first-run setup without the GUI (writes config, detects tools)
=== luongnv89/asm（README 77813 字节）
  头  # CLI to install and manage agent skills
  头  **agent-skill-manager** (`asm`) is a scriptable CLI built for AI agents and automation — install, search, audit, and organize skills across Claude Code, Codex, Cursor, an
  头  [**Get Started**](#getting-started) · [**Browse 6,000+ skills**](https://luongnv.com/asm/#/skills) · [**Full docs**](#documentation)
  命  32:| Risky manual installs     | Clone repos, copy folders, hope `SKILL.md` is valid                                                                     | `asm install` v
  命  42:| **Agent-ready CLI** | `--json`, `--yes`, `--machine` on list, search, install, audit, eval           |
  命  54:    E --> F[Validate SKILL.md]
  命  84:| Authoring pipeline       | `asm init`, `asm link`, `asm eval`, `asm publish`                    |
  命  115:Catalog rows carry `score`, `grade`, `tokenCount` and `verified` (`token_count` under `--machine`). Equally relevant matches rank by eval score, then token count, the
  命  134:| Scaffold a new skill          | `asm init my-skill -p claude`                    |
  命  183:    skill-creator     ~151 tokens  (claude, global)
=== enulus/OpenPackage（README 12477 字节）
  头    Follow <a href="https://x.com/hyericlee">@hyericlee on X</a> for updates · Join the <a href="https://discord.gg/W5H54HZ8Fm">OpenPackage Discord</a> for help and questio
  头  # OpenPackage
  头  OpenPackage enables simple, modular management of coding agent configs, providing unified installation, management, and packaging of rules, commands, agents, skills, and 
  命  43:- **Community driven** - Compose packages together to create powerful workflows that continuously evolve
  命  187:└── <other>               # Customizable via `platforms.jsonc` overrides/extensions
  命  274:Feel free to create [PRs](https://github.com/enulus/OpenPackage/pulls) and [Github issues](https://github.com/enulus/OpenPackage/issues) for:
  命  286:- [Creator X (Twitter)](https://x.com/hyericlee)
=== tripleyak/SkillForge（README 5291 字节）
  头  # SkillForge v6
  头  **A skill creator that proves its skills work.**
  头  SkillForge routes any skill-related request (use, improve, create, compose), creates new skills through an evidence-driven pipeline, and maintains the health of your whol
  命  3:**A skill creator that proves its skills work.**
  命  5:SkillForge routes any skill-related request (use, improve, create, compose), creates new skills through an evidence-driven pipeline, and maintains the health of your wh
  命  14:| Self-scored "timelessness >= 7" approval | Falsifiable checks moved to lint (`validate_skill.py`); one adversarial reviewer refutes what lint can't catch |
  命  19:| Hand-rolled YAML parser that failed SkillForge's own SKILL.md | One shared typed parser (`scripts/frontmatter.py`), 100+ unit tests, and a regression test that Skill
  命  25:Phase 0  TRIAGE      index + word-boundary matching -> USE | IMPROVE | CREATE | COMPOSE | CLARIFY
  命  29:Phase 3  GENERATE    fresh-context subagent receives ONLY the spec + baseline failures
  命  31:Phase 5  REVIEW      lint (validate_skill.py) + ONE adversarial reviewer charged to refute
=== alirezarezvani/claude-code-skill-factory（README 16851 字节）
  头  # Claude Code Skills & Agents Factory
  头  A comprehensive toolkit for generating production-ready Claude Skills and Claude Code Agents at scale. This repository provides templates, examples, and powerful prompt e
  头  ## 🚀 Quick Start (3 Shortcuts)
  命  3:A comprehensive toolkit for generating production-ready Claude Skills and Claude Code Agents at scale. This repository provides templates, examples, and powerful prompt
  命  7:### Shortcut 1: Interactive Builder (Fastest)
  命  11:The **factory-guide** agent asks what you need and delegates to specialist guides.
  命  15:/build skill              # Interactive skill builder
  命  16:/build agent              # Interactive agent builder
  命  17:/build prompt             # Interactive prompt builder
  命  18:/build hook               # Interactive hook builder
=== YangYuHou/github-skill-forge（README 3924 字节）
  头  # 🛠️ GitHub Skill Forge：让你的 AI 助手秒变“全能王”
  头  你在 GitHub 上看到一个超级好玩的开源项目，想让 AI 帮你改改代码或者跑起来，结果发现：代码太多 AI 读不过来？配置太乱 AI 搞不定？手动复制粘贴累到手抽筋？
  头  **GitHub Skill Forge** 就是为了解决这些麻烦事而诞生的。它像一个“技能转换器”，能把任何 GitHub 上的仓库，一键转成 AI 助手（比如 Trae）能直接理解、直接调用的“技能包”。你不需要手动下载代码，不需要配置复杂的本地环境，只需要提供一个链接，它就能帮你搞定一切。
