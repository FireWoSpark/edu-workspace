#!/usr/bin/env python3
# skill_profile.py —— 读一个 SKILL.md 的开头：front matter（name、description）、标题、提到出图模型或代码工具的行
#
# 用法（从标准输入读 SKILL.md 全文，没有参数）：
#   gh api -H "Accept: application/vnd.github.raw" "repos/OWNER/REPO/contents/路径/SKILL.md" \
#     | python3 -I helpers/skill_profile.py
#   （路径先用 07_list_skills.sh 列出来）
#
# 为什么看 front matter：仓库名、技能名、仓库描述只说明"和什么有关"，不说明给谁用——
#   20.9 万星的 brand-guidelines 其实是套用 Anthropic 自家品牌的规范，读了 description 才发现。
# 为什么 grep 那一串关键词：那是"靠出图模型（要 API key）还是用代码画"的分界词，命中与否就是初步判断。
#   关键词是为 Logo / VI 题目写的，换题目要改。
# 安全：读的是下载来的文本，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys,re
t=sys.stdin.read()
print("bytes",len(t.encode()))
parts=t.split("---",2)
if len(parts)>=3 and parts[0].strip()=="":
    fm=parts[1]; body=parts[2]
    for l in fm.strip().splitlines()[:14]:
        print("FM ",l.strip()[:330])
else: body=t
hs=[l.strip() for l in body.splitlines() if re.match(r"^#{1,3} ",l)]
print("HEADINGS(%d): "%len(hs)+" | ".join(h[:46] for h in hs[:24]))
kw=re.compile(r"nano banana|gpt-image|gemini|fal\.ai|replicate|api key|imagegen|image gen|dall|\bflux\b|seedream|即梦|通义|qwen|hunyuan|kling|midjourney|recraft|ideogram|openai|illustrator|inkscape|raster|playwright|puppeteer|remotion|after effects|html|pdf",re.I)
seen=0
for l in body.splitlines():
    if kw.search(l) and len(l.strip())>24:
        print("KW ",l.strip()[:210]); seen+=1
        if seen>=5: break
