##### dembrandt/dembrandt
# Dembrandt.
Extract any website's design system in one command. Enforce it in CI.
Logo, colors, typography, spacing, borders, shadows, motion, components. W3C design tokens in seconds.
## Install
```bash
npm install -g dembrandt
dembrandt dembrandt.com
##### GalaxyXieyu/Design-Learn
# Design-Learn
> Extract reference-site design language into reusable rules for AI coding tools.
[Case study](https://aigalaxy.top/blog/design-learn-ui-rules) · [AgentsGalaxy](https://aigalaxy.top/) · [Chrome + MCP workflow](https://github.com/GalaxyXieyu/Design-Learn)
Design-Learn helps you stop describing great UI with vague adjectives.
It captures the visual language of a reference website, turns that into structured design rules, and makes those rules queryable from AI coding environments through an optional local service and MCP layer.
## Why Design-Learn
- extract a real site's tokens, patterns, and component cues once
##### memvid/design-memory
# design-memory
Extract and interpret design systems from websites using deterministic analysis and LLM interpretation.
| Real | Design Memory Output |
|------|---------------------|
| ![Real](real.png) | ![Design](design.png) |
## Installation
```bash
##### Dragoon0x/stackmd
# stackmd
Extract full product DNA from any live URL into a single STACK.md file.
```
npx stackmd https://example.com
```
stackmd crawls any URL and extracts the full product DNA: brand voice, UX patterns, content strategy, visual design, information architecture, component behavior, SEO structure, performance signals, and technol
> **This project is for educational and experimental purposes only.** It reads publicly visible computed styles, content, and structure from rendered web pages. No ownership of any product identity is claimed. 
##### jomvick/design-oracle
# Design Oracle
Analyze any website and extract its complete design system — colors, typography, spacing, components, UX patterns — then export it as Tailwind config, React components, design tokens, or a full `DESIGN.md` repo
Works standalone or as an [MCP server](AGENT_PROMPT.md) for AI agents (Cursor, Claude Code, opencode, etc.).
## Features
- **Full-page capture** with Playwright (Chromium)
- **Design DNA** — style classification, visual score, heuristics
- **Component detection** — hero, pricing, nav, FAQ, etc. with bounding boxes
##### byadityaraj/designmd
# DesignMD
### Production-grade design context for AI coding workflows.
Extract a real design system from any production URL — colors, typography, spacing, breakpoints, motion, interaction states — as a portable `DESIGN.md` (human-readable) or an agent-ready `SKILL.md`. Use it from
[**Web**](https://designmd.cc) · [**SKILL.md**](https://designmd.cc/skill) · [**CLI**](https://designmd.cc/cli) · [**MCP**](https://designmd.cc/mcp) · [**Benchmarks**](https://designmd.cc/benchmarks) · [**Examp
---
## Quick start
```bash
##### hasi98/designpull
# Designpull
> Generate Google Stitch compatible `DESIGN.md` files from any website - bring your own Gemini, OpenAI, Claude, or Ollama key.
---
## What is this?
**designpull** is an open source Chrome extension that visits any website, extracts its full design system, and generates a `DESIGN.md` file using AI vision — not just CSS token dumps.
Most existing tools do rule-based CSS extraction. designpull sends a full-page screenshot + extracted tokens to your AI of choice, so the output includes real design intent: layout patterns, photography style, 
The output format follows the **Google Stitch DESIGN.md open specification** (Apache 2.0), making it compatible with Claude Code, Cursor, GitHub Copilot, Windsurf, Google Stitch, and any other AI coding agent t
##### deepelementlab/openstyle
# OpenStyle
---
## Overview
OpenStyle is a Python CLI tool that parses CSS stylesheets and DOM structures from HTML website templates, automatically identifies design tokens (colors, typography, spacing, border-radius, shadows), and outpu
| Output File | Description |
|-------------|-------------|
| `DESIGN.md` | Nine-section design specification (visual theme, color palette, typography, components, layout, elevation, best practices, responsive behavior, AI prompt guide) |
##### woai3c/imprint
    Extract colors, typography, spacing, radii, shadows, and component styles, then reuse the same visual language
    across multiple pages. Desktop defaults to one self-contained DESIGN.md and also exports CSS Variables
    and Tailwind v4 @theme.
    The design-imprint npm package provides standalone CLI and local MCP automation entry points without installing the
    Desktop application or cloning this repository.
    ·
    ·
##### leigest519/ScreenCoder
# ScreenCoder: Advancing Visual-to-Code Generation for Front-End Automation via Modular Multimodal Agents
      alt="Accepted at EMNLP 2026 Main Conference"
    />
        alt="Huggingface Demo"
    />
## Introduction
**ScreenCoder** is an intelligent UI-to-code generation system that transforms any screenshot or design mockup into clean, production-ready HTML/CSS code. Built with a modular multi-agent architecture, it combi
##### mostafasadeghi97/design2code
# Design2Code
Welcome to Design2Code, the ultimate web design to HTML/CSS/JS converter! 🚀✨
## Overview
Design2Code is an open-source project that converts various web design formats, including sketches, wireframes, Figma, XD, etc., into clean and responsive HTML/CSS/JS code. Just upload your design image, and De
## Demo Video
Check out the magic in action! Watch our demo video
https://github.com/mostafasadeghi97/design2code/assets/41698808/d04b95bb-d4cc-46dc-818a-3f251d8ca0f6
##### AyushPandey218/ScreenWeave
  Upload a PNG or JPEG of an interface, refine the layers it finds, and leave with HTML/CSS or a React project.
  &nbsp;·&nbsp;
  &nbsp;·&nbsp;
  &nbsp;·&nbsp;
> Experimental reconstruction, not a pixel-perfect clone. ScreenWeave uses pretrained RapidOCR and computer-vision heuristics, and keeps you in the editing loop. **No paid inference API is needed**, and the bac
---
## ✨ Highlights
##### UnfairerVorteil/Website-Blueprint
##### bergside/design-md-chrome
# TypeUI DESIGN.md Extractor (Chrome Extension)
This Chrome extension extract styles and information from any given site and generates a `DESIGN.md` or `SKILL.md` file that you can use with tools such as Google Stitch, Claude Code, Codex, and others to build
## Getting started
Load the extension in Chrome:
1. Open `chrome://extensions`
2. Enable **Developer mode**
3. Click **Load unpacked**
