#!/usr/bin/env python3
# readme_profile.py —— 读 README 全文之前先看"轮廓"：字节数、开头几行、安装与依赖的行、标题
#
# 用法（从标准输入读 README 全文，没有参数）：
#   ./03_read_readme.sh full OWNER/REPO | python3 -I helpers/readme_profile.py
#
# 输出固定四段：前 9 行正文、最多 6 行"安装 / 支持哪些 Agent"、最多 7 行"依赖 / 要什么"、前 26 个标题。
#
# 为什么要先看轮廓：20 文档那轮要判断 27 个 Logo / VI 技能"是代码画 SVG 还是靠出图模型、要不要平台账号"，
#   答案散在 README 的安装段和依赖段里。先看这几类行，多数仓库不用读全文就能定性；拿不准的再读全文。
# 安全：读的是下载来的文本，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys,re
t=sys.stdin.read()
lines=[l.rstrip() for l in t.splitlines()]
print("bytes",len(t.encode()))
body=[l for l in lines if l.strip() and not re.match(r"^\s*(</?(div|p|img|a |h[1-6]|picture|source|br|!--)|\[!\[|\[!\[)",l,re.I)]
for l in body[:9]: print("L  ",re.sub(r"\s+"," ",l.strip())[:210])
ins=[l for l in lines if re.search(r"npx skills add|npx skills-find|skill add|install|安装|codex|gemini|cursor|opencode|windsurf|cline|openclaw|antigravity|trae|hermes|lovart|copilot|kiro",l,re.I)]
print("INSTALL/AGENT lines: %d"%len(ins))
for l in ins[:6]: print("I  ",re.sub(r"\s+"," ",l.strip())[:210])
req=[l for l in lines if re.search(r"api.?key|\.env|gpt.?image|nano banana|gemini|seedream|seedance|即梦|豆包|通义|qwen|image model|出图|图像模型|python ?3|node ?[0-9]|requires?|需要|依赖|依赖| cairosvg|inkscape|chrome|lovart",l,re.I)]
print("REQUIREMENT lines: %d"%len(req))
for l in req[:7]: print("R  ",re.sub(r"\s+"," ",l.strip())[:210])
hs=[l.strip() for l in lines if re.match(r"^#{1,3} ",l)]
print("HEADINGS(%d): "%len(hs)+" | ".join(h[:40] for h in hs[:26]))
