#!/bin/bash
# 09_check_feeds.sh —— 批量实测订阅源：能不能取到、是哪种格式、有多少条、最近一条是几天前、主题命中多少
#
# 用法：
#   ./09_check_feeds.sh -f feeds.txt            # 每行"编号 URL"，# 后是注释
#   JOBS=8 ./09_check_feeds.sh -f feeds.txt      # 并发数（默认 6）
#   SHOW=1 ./09_check_feeds.sh -f feeds.txt      # 每个源多打印最新三条，用来人工看内容对不对题
#   ./09_check_feeds.sh --one 编号 URL            # 子进程用，一般不直接调
#
# 输出：编号 | HTTP 状态码 | 格式 | 条数 | 最近一条距今天数 | AI×教育命中 | 仅教育命中 | 标题
# 怎么读：
#   格式一列：rss（RSS 2.0 / 1.0）、atom、json（JSON Feed）、api（检索类接口的 JSON）、
#             rss*（XML 不合规，按条目正则解析出来的）、html（是网页不是订阅源）、api?（是 JSON 但不认识结构）
#   最近一条距今天数：取不到日期时是 "-"；数字超过 60 的，说明这个源已经不更新。
#     有两种 "-" 不是解析失败：Elsevier 期刊的订阅里本来就没有日期字段，要另看 HTTP 的 Last-Modified
#     （`curl -sI 地址`）；OpenAlex 按出版日期倒序会排到还没出版的期号，算出来是负数，查询时要加日期上限
#   主题命中：在标题加摘要里数。"AI×教育"是同时出现 AI 词和教育词的条数，"仅教育"是只有教育词的条数。
#     词表是下面 Python 里的两行正则（AI_RE、EDU_RE），换主题就改这两行。它只用来粗筛，不等于人工判定的相关度；
#     英文标题里没有教育词的（比如只写"my new course"）会被漏数，所以低分不一定是跑题，要用 SHOW=1 看一眼
#     （"机器学习""深度学习"里的"学习"不算教育词，匹配前先替换掉了）
# 为什么要有这一步：排"信息源 Top 10"不能凭印象。一个源再权威，取不到、三个月不更新、或者十条里十条都不沾主题，
#   对一个主题订阅流就没有用。这三件事只有实际抓一次才知道。
# 卫生：下载来的订阅是不可信数据。只做文本解析，不执行其中任何内容；Python 用 -I（隔离模式）运行，
#   单个文件最多取 8 MB，解析放在临时目录，读完即删。
set -o pipefail
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

# ---------- 子进程：查一个源 ----------
if [ "$1" = "--one" ]; then
  fid="$2"; url="$3"; show="${4:-}"; dir=$(mktemp -d -t feedcheck); f="${dir}/feed"
  code=$(curl -sL -m 30 --max-filesize 8000000 -A "$UA" \
          -H 'Accept: application/rss+xml, application/atom+xml, application/json, application/xml;q=0.9, */*;q=0.8' \
          -o "$f" -w '%{http_code}' "$url" 2>/dev/null)
  python3 -I - "$f" "$code" "$fid" "$show" <<'EOF'
import sys, re, json, html
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import xml.etree.ElementTree as ET

path, code, fid, show = sys.argv[1:5]
try:
    raw = open(path, 'rb').read()
except OSError:
    raw = b''
try:
    text = raw.decode('utf-8-sig')
except UnicodeDecodeError:
    text = raw.decode('gb18030', 'ignore')
text = text.lstrip('\ufeff \t\r\n')

# 主题词表：换主题就改这两行。
# AI 一项不能写成 \bai\b：汉字在正则里也算"单词字符"，"教育AI"里 A 的前面没有词边界，会漏掉。要写成"前后都不是英文字母"。
AI_RE = re.compile(r'(?i)(?<![A-Za-z])ai(?![A-Za-z])|(人工智能|智能体|大模型|生成式|(?<![A-Za-z])llms?(?![A-Za-z])|(?<![A-Za-z])gpt|(?<![A-Za-z])agent|machine learning|机器学习|generative|chatbot|chatgpt|claude|gemini|ed-?tech)')
EDU_RE = re.compile(r'(?i)(教育|学校|课堂|课程|培训|学生|教师|老师|家长|少儿|k-?12|tutor|school|student|teach|classroom|learn|educat|universit|college|campus|pedagog|mooc|homework|exam|assessment|literacy|curriculum)')

def clean(s, n=300):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()[:n]

def parse_date(s):
    s = (s or '').strip()
    if not s:
        return None
    try:
        return parsedate_to_datetime(s)
    except Exception:
        pass
    try:
        return datetime.fromisoformat(re.sub(r'(\+|-)(\d{2})(\d{2})$', r'\1\2:\3', s.replace('Z', '+00:00')))
    except Exception:
        return None

def topic(txt):
    t = re.sub(r'(?i)(机器学习|深度学习|强化学习|machine learning|deep learning|reinforcement learning)', ' ML ', txt)
    return bool(AI_RE.search(t)), bool(EDU_RE.search(t))

# 统一成 (标题, 摘要, 日期字符串) 三元组
raw_items, title, kind = [], '', ''
DATE_KEYS = ('date_published', 'pubDate', 'date_ms', 'publication_date', 'created_at', 'updated', 'published_at', 'date')
if text[:1] in '{[':
    try:
        data = json.loads(text)
    except Exception:
        data = None
    if isinstance(data, dict):
        seq = next((data[k] for k in ('items', 'hits', 'results', 'entries', 'data') if isinstance(data.get(k), list)), None)
        kind = 'api' if seq is not None else 'api?'
        title = clean(str(data.get('title') or data.get('name') or ''), 60)
        for it in seq or []:
            if isinstance(it, dict):
                t = clean(str(it.get('title') or it.get('story_title') or it.get('display_name') or it.get('value') or it.get('question') or ''))
                d = clean(str(it.get('description') or it.get('content_text') or it.get('summary') or it.get('abstract') or it.get('story_text') or it.get('comment_text') or ''), 300)
                ds = next((str(it[k]) for k in DATE_KEYS if it.get(k)), '')
                ms = it.get('date_ms') or it.get('created_at_i')
                if isinstance(ms, (int, float)) and ms > 1e8:
                    ds = datetime.fromtimestamp(ms / 1000 if ms > 1e11 else ms, timezone.utc).isoformat()
                raw_items.append((t, d, ds))
else:
    m = re.search(r'<title[^>]*>([^<]*)', text[:20000], re.I)
    title = clean(m.group(1), 60) if m else ''
    try:
        root = ET.fromstring(raw)
        r = root.tag.rsplit('}', 1)[-1].lower()
        def first(el, names):
            for nm in names:
                x = el.find(nm)
                if x is not None and x.text:
                    return x.text
            return ''
        if r == 'rss':
            kind, items = 'rss', root.findall('.//item')
            ch = root.find('channel')
            if ch is not None and ch.find('title') is not None:
                title = clean(ch.find('title').text, 60)
            for it in items:
                raw_items.append((clean(first(it, ['title'])), clean(first(it, ['description', '{*}summary'])), first(it, ['pubDate', '{http://purl.org/dc/elements/1.1/}date'])))
        elif r == 'feed':
            kind, items = 'atom', root.findall('{*}entry')
            if root.find('{*}title') is not None:
                title = clean(root.find('{*}title').text, 60)
            for it in items:
                raw_items.append((clean(first(it, ['{*}title'])), clean(first(it, ['{*}summary', '{*}content'])), first(it, ['{*}published', '{*}updated'])))
        elif r == 'rdf':
            kind = 'rss'
            for it in root.findall('{*}item'):
                raw_items.append((clean(first(it, ['{*}title'])), clean(first(it, ['{*}description'])), first(it, ['{http://purl.org/dc/elements/1.1/}date'])))
        else:
            kind = 'html'
    except ET.ParseError:
        blocks = re.findall(r'<item\b[^>]*>(.*?)</item>', text, re.S)
        if blocks:                          # XML 不合规（多余字符、未定义实体），退回按条目正则解析
            kind = 'rss*'
            for b in blocks:
                def g(tag):
                    mm = re.search(r'<%s\b[^>]*>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</%s>' % (tag, tag), b, re.S | re.I)
                    return clean(mm.group(1)) if mm else ''
                raw_items.append((g('title')[:300], g('description'), g('pubDate')))
        else:
            kind = 'html'

rows, both, edu_only = [], 0, 0
for t, d, ds in raw_items:
    a, e = topic(t + ' ' + d)
    if a and e:
        both += 1
    elif e:
        edu_only += 1
    dt = parse_date(ds)
    if dt is not None and dt.tzinfo is None:      # 没带时区的日期按 UTC 算，否则和'现在'相减会报错
        dt = dt.replace(tzinfo=timezone.utc)
    rows.append((dt, t))

newest = max((r[0] for r in rows if r[0]), default=None)
days = str((datetime.now(timezone.utc) - newest).days) if newest else '-'
print(f'{fid} | {code} | {kind} | {len(raw_items)} | {days} | {both} | {edu_only} | {title}')
if show and rows:
    for dt, t in sorted((r for r in rows if r[0]), key=lambda r: r[0], reverse=True)[:3] or [rows[0]]:
        print(f'      [{fid}] {(dt or "-")!s:.10}  {t[:110]}')   # 样例前带上编号：多个源并发输出时会交错
EOF
  rm -rf "$dir"
  exit 0
fi

# ---------- 主进程：收集"编号 URL"，分发给子进程 ----------
[ "$1" = "-f" ] && [ -n "$2" ] || { echo "用法：$0 -f 源文件（每行'编号 URL'）" >&2; exit 1; }
# 开 SHOW 时每个源多带一个字段 "show" 交给 xargs；不带时必须是两个字段——
# 如果固定用 -n 3 而第三个字段是空的，xargs 会把相邻两行的"编号 URL"错位拼在一起（23 文档那轮出过）
if [ "${SHOW:-0}" = "1" ]; then
  grep -vE '^\s*(#|$)' "$2" | awk '{print $1 "\t" $2 "\tshow"}' \
    | xargs -P "${JOBS:-6}" -n 3 "$0" --one | sort -t'|' -k1,1
else
  grep -vE '^\s*(#|$)' "$2" | awk '{print $1 "\t" $2}' \
    | xargs -P "${JOBS:-6}" -n 2 "$0" --one | sort -t'|' -k1,1
fi
