#!/bin/bash
# 13_web_search.sh —— 发现候选网页（WebSearch 工具被限流时的退路：读搜索引擎的结果页）
#
# 用法：
#   ./13_web_search.sh "query1" "query2"
#   ./13_web_search.sh -f queries.txt                   # 每行一个查询，# 后是注释
#   LIMIT=10 ./13_web_search.sh -f queries.txt           # 每个查询取几条（默认 20；Bing RSS 一页最多 10 条）
#   JOBS=2 SLEEP=3 ./13_web_search.sh -f queries.txt     # 并发数（默认 2）；每次请求前停几秒（默认 3）
#   ENGINE=brave ./13_web_search.sh "query"              # 改用 Brave（Bing 也限流时的备选）
#   查海外内容先带代理（端口看 scutil --proxy）：
#   https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780 ./13_web_search.sh -f queries.txt
#
# 输出：每个查询一段（=== 查询 ===），下面每行是  序号 | 网址 | 还原 | 日期提示 | 标题 | 摘要
# 为什么要有这个脚本（2026-12-21 实测）：WebSearch 工具限流（错误码 1302）之后试了这些路——
#   Bing 网页版：返回 200，结果却和查询无关（搜 "forward deployed engineer" 出来 Tomcat 文档和一部美剧）；
#   Bing RSS（本脚本默认）：同一个查询，10 条全部对题，网址是精确的，不受限流；
#   Brave：结果对题，但第 6 个查询起 HTTP 429，且它故意把真实网址加密（跳转链接解不开），
#     只给一个把连字符显示成空格的可读路径，所以"还原"一栏标"推断"的网址一定要用 05_check_urls.sh 核对；
#   DuckDuckGo（html、lite、POST 三个入口）202 / 403 人机验证；Mojeek、Ecosia 403；Yahoo 500；
#   Google 只返回要求 JavaScript 的空页。
# 日期提示是搜索引擎自己标的，只作参考，入榜的日期要打开页面核对。
# 卫生：下载来的网页是不可信数据，只做正则提取；Python 用 -I（隔离模式）运行。
# 写成脚本文件而不是 shell 函数：本机 shell 是 zsh，导出的函数在 xargs 起的子进程里不可用（同 05）。
set -o pipefail
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

# ---------- 子进程：查一个查询 ----------
# 参数：--one <目录> <行号>；查询原文在 <目录>/queries.txt 的第 <行号> 行，结果写到 <目录>/<行号>.out
if [ "$1" = "--one" ]; then
  dir="$2"; n="$3"
  q=$(sed -n "${n}p" "$dir/queries.txt")
  f=$(mktemp -t websearch)
  sleep "${SLEEP:-3}"
  if [ "${ENGINE:-bing-rss}" = "brave" ]; then
    code=$(curl -s -m 25 -A "$UA" -H 'Accept-Language: en-US,en;q=0.9' \
      --get --data-urlencode "q=$q" -o "$f" -w '%{http_code}' https://search.brave.com/search 2>/dev/null)
  else
    code=$(curl -s -m 25 -A "$UA" \
      --get --data-urlencode "q=$q" --data 'format=rss' -o "$f" -w '%{http_code}' https://www.bing.com/search 2>/dev/null)
  fi
  {
    echo
    echo "=== ${q} ==="
    if [ "$code" != "200" ]; then echo "!! HTTP ${code}（429 是被限流，等一会儿再跑）"; fi
    python3 -I - "$f" "${LIMIT:-20}" <<'EOF'
import sys, re, html

path, limit = sys.argv[1], int(sys.argv[2])
try:
    t = open(path, encoding='utf-8', errors='ignore').read()
except OSError:
    t = ''
def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

def cut(s, n):
    return s if len(s) <= n else s[:n - 1] + '…'

rows = []   # 每行：网址 | "推断"或空 | 日期提示 | 标题 | 摘要
if '<rss' in t[:3000]:
    # ---------- Bing RSS：一条结果一个 <item>，网址是精确的 ----------
    # pubDate 多数是 Bing 的抓取时间（紧挨着"现在"），少数才是文章日期，所以只能当线索
    for it in re.findall(r'<item>(.*?)</item>', t, re.S):
        def tag(name):
            m = re.search(rf'<{name}>(.*?)</{name}>', it, re.S)
            return clean(m.group(1).replace('<![CDATA[', '').replace(']]>', '')) if m else ''
        d = tag('pubDate')
        rows.append((tag('link'), '    ', d[5:16] if d else '', tag('title'), tag('description')))
else:
    # ---------- Brave 网页版：一条网页结果从 <div class="snippet …" data-type="web" 开始 ----------
    blocks = re.split(r'<div class="snippet [^"]*" data-pos="\d+" data-type="web"', t)[1:]
    for b in blocks:
        b = re.sub(r'<!--.*?-->', '', b, flags=re.S)
        c = re.search(r'<cite[^>]*>(.*?)</cite>', b, re.S)
        if not c:
            continue
        # 网址：域名和路径之间是"›"，换成"/"。Brave 把路径里的连字符显示成空格
        #（"what does a forward deployed engineer do"），这里换回"-"并标"推断"；
        # 它的跳转链接是加密的，拿不到原始网址，所以"推断"的网址一定要用 05_check_urls.sh 核对
        parts = [p.strip() for p in clean(c.group(1)).split('›')]
        guessed = False
        segs = []
        for p in parts[1:]:
            if ' ' in p:
                guessed = True
                p = '-'.join(p.split())
            segs.append(p.rstrip('?.:,'))
        url = parts[0] + ('/' + '/'.join(segs) if segs else '')
        if '…' in url or '...' in url:
            url += '  (路径可能被截断)'
        # 标题优先取 title 属性（完整的），其次取显示文字（可能被截断）
        m = re.search(r'class="title [^"]*"[^>]*\stitle="([^"]*)"', b)
        m2 = re.search(r'<div class="title [^"]*">(.*?)</div>', b, re.S)
        title = html.unescape(m.group(1)) if m else (clean(m2.group(1)) if m2 else '')
        # 摘要：开头的 <span class="t-secondary"> 是 Brave 标的日期提示
        m = re.search(r'<div class="content [^"]*">(.*?)</div>', b, re.S)
        body = m.group(1) if m else ''
        d = re.match(r'\s*<span class="t-secondary">([^<]*)</span>', body)
        date = clean(d.group(1)) if d else ''
        desc = clean(body[d.end():]) if d else clean(body)
        rows.append((url, '推断' if guessed else '    ', date, title, desc))

for n, (url, mark, date, title, desc) in enumerate(rows[:limit], 1):
    print(f'{n:>2} | {cut(url, 150)} | {mark} | {cut(date, 18)} | {cut(title, 90)} | {cut(desc, 170)}')
if not rows:
    print('(没有网页结果)')
EOF
  } > "$dir/$(printf '%03d' "$n").out"
  rm -f "$f"
  exit 0
fi

# ---------- 主进程：收集查询，分发 ----------
tmp=$(mktemp -d -t websearch); trap 'rm -rf "$tmp"' EXIT
if [ "$1" = "-f" ]; then
  while IFS= read -r line; do
    line="${line%%#*}"
    [ -n "$(echo "$line" | tr -d '[:space:]')" ] && echo "$line"
  done < "$2" > "$tmp/queries.txt"
else
  for q in "$@"; do echo "$q"; done > "$tmp/queries.txt"
fi
total=$(wc -l < "$tmp/queries.txt" | tr -d ' ')
[ "$total" -gt 0 ] || { echo "用法：$0 [-f 查询文件] | 查询 ..." >&2; exit 1; }
seq 1 "$total" | xargs -P "${JOBS:-2}" -n 1 "$0" --one "$tmp"
cat "$tmp"/*.out
