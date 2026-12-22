#!/usr/bin/env python3
# page_profile.py —— 网页的"轮廓"：字节数、标题、描述、作者线索、各级标题、正文前 N 行、正文字数、主题词次数
#
# 用法（从标准输入读 HTML；第一个参数是正文输出几行；第二个参数可选，是主题词的正则，默认数 FDE）：
#   curl -s URL | python3 -I helpers/page_profile.py 30
#   curl -s URL | python3 -I helpers/page_profile.py 30 '前沿部署|前置部署|前线部署|(?i)forward.?deployed'
#
# 什么时候用：排"网站榜"时要同时看几十个页面，先知道"这页多长、讲什么、谁写的、新不新、有没有专门讲主题"，
#   再决定读哪几篇的全文（28 文档那轮写的）。
# 怎么读：
#   words 是正文的大致字数（中文按字计）；fde 是正文里主题词出现的次数——很高说明整篇都在讲，很低说明只是顺带提到。
#   author 取 <meta name="author"> 或 article:author；很多站不写，这时要看 headings 和正文开头的人称。
#   date 是页面上出现的 2025/2026 年日期里最新的一个，只在 <time>、日期样式类名或日期写法附近找，仅供参考。
# 安全：读的是下载来的网页，必须用 python3 -I 运行；只做正则和字符串处理，不解析、不执行其中任何内容。
import sys, re, html

n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
topic = re.compile(sys.argv[2] if len(sys.argv) > 2 else r'(?i)forward.?deployed|\bFDEs?\b')

t = sys.stdin.read()

def meta(names):
    for nm in names:
        m = re.search(r'<meta[^>]+(?:name|property)=["\']' + nm + r'["\'][^>]*>', t, re.I)
        if m:
            c = re.search(r'content=["\']([^"]*)', m.group(0))
            if c and c.group(1).strip():
                return html.unescape(c.group(1).strip())
    return ''

def clean(s):
    s = re.sub(r'<!--.*?-->', '', s or '', flags=re.S)
    s = re.sub(r'<(script|style|noscript|svg|template)\b.*?</\1>', '', s, flags=re.S | re.I)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()

title = clean((re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I) or re.search(r'(())', ''))[1])
desc = meta(['description', 'og:description', 'twitter:description'])
author = meta(['author', 'article:author', 'parsely-author'])
site = meta(['og:site_name', 'application-name'])
published = meta(['article:published_time', 'datePublished', 'date', 'parsely-pub-date', 'sailthru.date'])

# 正文：<article> 或 <main>，都没有就用 <body>
body = ''
for tag in ('article', 'main'):
    m = re.search(r'<%s\b[^>]*>(.*?)</%s>' % (tag, tag), t, re.S | re.I)
    if m and len(clean(m.group(1))) > 1500:
        body = m.group(1)
        used = tag
        break
if not body:
    m = re.search(r'<body\b[^>]*>(.*?)</body>', t, re.S | re.I)
    body = m.group(1) if m else t
    used = 'body'
body = re.sub(r'<(script|style|noscript|svg|nav|header|footer|aside|form)\b.*?</\1>', '', body, flags=re.S | re.I)

# 各级标题
heads = []
for lvl in ('h1', 'h2', 'h3'):
    for m in re.finditer(r'<%s\b[^>]*>(.*?)</%s>' % (lvl, lvl), body, re.S | re.I):
        s = clean(m.group(1))
        if s:
            heads.append((lvl, s))

# 正文段落：块级标签之间换行，再去掉过短的行（菜单、按钮）
paras = []
for m in re.finditer(r'<(p|li|blockquote|td|pre|div)\b[^>]*>(.*?)</\1>', body, re.S | re.I):
    s = clean(m.group(2))
    if len(s) >= 40:
        paras.append(s)
flat = ' '.join(paras)
cjk = len(re.findall(r'[\u4e00-\u9fff]', flat))
words = len(re.findall(r'[A-Za-z0-9][A-Za-z0-9\'\-]*', flat)) + cjk
hits = len(topic.findall(flat))

# 页面里的日期（只认 2025、2026 年，支持 2026-12-20、2026/12/20、Dec 20, 2026、December 20, 2026、2026年12月20日）
dates = []
for m in re.finditer(r'\b(202[56])([-/.])(\d{1,2})\2(\d{1,2})(?!\d)', t):
    mo, dy = int(m.group(3)), int(m.group(4))
    if 1 <= mo <= 12 and 1 <= dy <= 31:
        dates.append('%s-%02d-%02d' % (m.group(1), mo, dy))
MON = {mn: i + 1 for i, mn in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
for m in re.finditer(r'\b(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+(\d{1,2}),?\s+(202[56])', t):
    dates.append('%s-%02d-%02d' % (m.group(3), MON[m.group(1)[:3].lower()], int(m.group(2))))
for m in re.finditer(r'(202[56])年(\d{1,2})月(\d{1,2})日', t):
    dates.append('%s-%02d-%02d' % (m.group(1), int(m.group(2)), int(m.group(3))))
newest = max(dates) if dates else '-'
oldest = min(dates) if dates else '-'

print('bytes', len(t.encode()), '| 正文取自', used, '| 段落', len(paras), '| 字数约', words, '| 主题词', hits)
print('标题:', title[:120])
print('描述:', desc[:200])
print('站点:', site[:60], '| 作者线索:', author[:80] or '-', '| 发布时间字段:', published[:40] or '-')
print('日期(最早~最新):', oldest, '~', newest)
print('标题层级(%d):' % len(heads), ' | '.join('%s:%s' % (l, s[:38]) for l, s in heads[:28]))
c = 0
for s in paras:
    print('  ', s[:230])
    c += 1
    if c >= n:
        break
