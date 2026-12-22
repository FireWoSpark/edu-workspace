#!/bin/bash
# 10_check_pages.sh —— 看网页：它自己声明的订阅地址、页面上最新的日期、带主题词的链接有多少
#
# 用法：
#   ./10_check_pages.sh -f pages.txt            # 每行"编号 URL"，# 后是注释
#   JOBS=8 ./10_check_pages.sh -f pages.txt      # 并发数（默认 6）
#   ./10_check_pages.sh --one 编号 URL            # 子进程用
#
# 输出：编号 | HTTP 状态码 | 页面最新日期 | AI×教育链接数 | 仅教育链接数 | 页面声明的订阅地址 | 标题
# 什么时候用：09 查过是 html（不是订阅源）的那些站点。要回答三个问题：
#   1. 这个站有没有自己声明订阅地址（<link rel="alternate" type="…rss/atom+xml">），有就交给 09 去测；
#   2. 页面最新一条是什么时候的——判断"直接抓这个列表页"能不能当订阅用；
#   3. 首页或列表页上，带主题词的链接占多少——粗看它关不关心这个主题。
# 怎么读：
#   日期一列是页面上出现的所有日期里最新的一个（支持 2026-12-20、2026/12/20、2026年12月20日）。
#     取到很久以前的日期，说明这是静态介绍页；是 "-" 多半是内容靠脚本加载（36氪这类），脚本抓不到。
#   订阅地址一列最多列两个，没有写 "-"。
#   主题词表和 09 相同，只用来粗筛。
# 卫生：下载来的网页是不可信数据，只做文本提取；Python 用 -I（隔离模式）；单个文件最多 8 MB。
set -o pipefail
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

if [ "$1" = "--one" ]; then
  pid_="$2"; url="$3"; dir=$(mktemp -d -t pagecheck); f="${dir}/page"
  code=$(curl -sL -m 30 --max-filesize 8000000 -A "$UA" -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8' -o "$f" -w '%{http_code}' "$url" 2>/dev/null)
  python3 -I - "$f" "$code" "$pid_" "$url" <<'EOF'
import sys, re, html
path, code, pid_, url = sys.argv[1:5]
try:
    raw = open(path, 'rb').read()
except OSError:
    raw = b''
try:
    text = raw.decode('utf-8')
except UnicodeDecodeError:
    text = raw.decode('gb18030', 'ignore')

AI_RE = re.compile(r'(?i)((?<![A-Za-z])ai(?![A-Za-z])|人工智能|智能体|大模型|生成式|(?<![A-Za-z])llms?(?![A-Za-z])|(?<![A-Za-z])gpt|(?<![A-Za-z])agent|machine learning|机器学习|generative|chatbot|chatgpt|claude|gemini|ed-?tech)')   # 前后不是英文字母才算：汉字也是正则里的"单词字符"，写 \bai\b 会漏掉"教育AI"
EDU_RE = re.compile(r'(?i)(教育|学校|课堂|课程|培训|学生|教师|老师|家长|少儿|k-?12|tutor|school|student|teach|classroom|learn|educat|universit|college|campus|pedagog|mooc|homework|exam|assessment|literacy|curriculum)')

def clean(s, n=70):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()[:n]

# 分隔符前后要一致，日后面不能再跟数字（否则 "2026-12-8" 后面紧跟的数字会被并进日里）
dates = []
for m in re.finditer(r'(20\d{2})([-/.])(\d{1,2})\2(\d{1,2})(?!\d)', text):
    mo, dy = int(m.group(3)), int(m.group(4))
    if 1 <= mo <= 12 and 1 <= dy <= 31:
        dates.append('%04d-%02d-%02d' % (int(m.group(1)), mo, dy))
# 很多政府、报社、学校的 CMS 把日期写在网址里（/202612/t20261214_2111553512.html），页面上反而没有日期
for m in re.finditer(r'(?<!\d)(20\d{2})(\d{2})(\d{2})_\d{5,}', text):
    mo, dy = int(m.group(2)), int(m.group(3))
    if 1 <= mo <= 12 and 1 <= dy <= 31:
        dates.append('%04d-%02d-%02d' % (int(m.group(1)), mo, dy))
for m in re.finditer(r'(20\d{2})年(\d{1,2})月(\d{1,2})日', text):
    mo, dy = int(m.group(2)), int(m.group(3))
    if 1 <= mo <= 12 and 1 <= dy <= 31:
        dates.append('%04d-%02d-%02d' % (int(m.group(1)), mo, dy))
newest = max(dates) if dates else '-'

feeds = []
for m in re.finditer(r'<link[^>]+rel=["\']alternate["\'][^>]*>', text[:300000], re.I):
    tag = m.group(0)
    if re.search(r'rss|atom|json\+xml', tag, re.I):
        h = re.search(r'href=["\']([^"\']+)', tag)
        if h:
            feeds.append(h.group(1))
feeds = list(dict.fromkeys(feeds))[:2]

both = edu_only = 0
for m in re.finditer(r'<a\b[^>]*>(.*?)</a>', text, re.I | re.S):
    t = clean(m.group(1), 200)
    if not t:
        continue
    t2 = re.sub(r'(?i)(机器学习|深度学习|强化学习)', ' ML ', t)
    a, e = bool(AI_RE.search(t2)), bool(EDU_RE.search(t2))
    if a and e:
        both += 1
    elif e:
        edu_only += 1

m = re.search(r'<title[^>]*>([^<]*)', text[:60000], re.I)
print(f'{pid_} | {code} | {newest} | {both} | {edu_only} | {", ".join(feeds) or "-"} | {clean(m.group(1), 50) if m else ""}')
EOF
  rm -rf "$dir"
  exit 0
fi

[ "$1" = "-f" ] && [ -n "$2" ] || { echo "用法：$0 -f 页面文件（每行'编号 URL'）" >&2; exit 1; }
grep -vE '^\s*(#|$)' "$2" | awk '{print $1 "\t" $2}' \
  | xargs -P "${JOBS:-6}" -n 2 "$0" --one | sort -t'|' -k1,1
