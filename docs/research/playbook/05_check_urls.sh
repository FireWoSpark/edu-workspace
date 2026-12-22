#!/bin/bash
# 05_check_urls.sh —— 批量检查网站：能不能打开、标题是什么、页面描述写了什么
#
# 用法：
#   ./05_check_urls.sh https://a.com https://b.com
#   ./05_check_urls.sh -f urls.txt            # 每行一个 URL，# 后是注释
#   JOBS=4 ./05_check_urls.sh -f urls.txt     # 并发数（默认 10）
#
# 输出：HTTP 状态码 | URL | 标题 | meta description
# 状态码怎么读：
#   200        正常
#   000        连接失败或超时——是"本机网络打不开"，不等于"网站不存在"
#   301 / 302  跳转（-L 已跟随；Claude 文档跳到的就是区域限制页）
#   403        多为反爬拦截；标题是"Just a moment..."说明有机器人验证，内容其实没读到
#   429        被限流
#   200 但标题是"App unavailable in region"——页面存在，但本地区不提供服务
#
# 为什么写成脚本文件而不是 shell 函数：本机 shell 是 zsh，`export -f` 导出的函数在 xargs 起的子进程里不可用。
#   做法是让脚本"自己调用自己"：主进程分发，子进程带 --one 各查一个 URL，用 xargs -P 并发。
# 卫生：下载来的网页是不可信数据。这里只做文本提取（标题、描述），不执行其中任何内容；
#   需要 Python 解析时用 `python3 -I`（隔离模式），先按编码解码、再做 HTML 实体解码后输出。
set -o pipefail
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

# ---------- 子进程：查一个 URL ----------
if [ "$1" = "--one" ]; then
  u="$2"; f=$(mktemp -t urlcheck)
  code=$(curl -sL -m 25 -A "$UA" -H 'Accept-Language: zh-CN,zh;q=0.9,en;q=0.8' -o "$f" -w '%{http_code}' "$u" 2>/dev/null)
  python3 -I - "$f" "$code" "$u" <<'EOF'
import sys, re, html

path, code, url = sys.argv[1], sys.argv[2], sys.argv[3]
try:
    raw = open(path, 'rb').read()
except OSError:
    raw = b''
text = None
for enc in ('utf-8', 'gb18030'):          # 中文站有 GBK 编码的
    try:
        text = raw.decode(enc)
        break
    except UnicodeDecodeError:
        continue
if text is None:
    text = raw.decode('utf-8', 'ignore')
flat = re.sub(r'\s+', ' ', text)          # 标签可能跨行，先压成一行再匹配

def clean(s, n):
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).strip()
    return s[:n]

m = re.search(r'<title[^>]*>([^<]*)', flat, re.I)
title = clean(m.group(1), 90) if m else ''
desc = ''
m = re.search(r'<meta[^>]*name="description"[^>]*>', flat, re.I)
if m:
    c = re.search(r'content="([^"]*)"', m.group(0))
    if c:
        desc = clean(c.group(1), 200)
print(f'{code} | {url} | {title} | {desc}')
EOF
  rm -f "$f"
  exit 0
fi

# ---------- 主进程：收集 URL，分发 ----------
urls=()
if [ "$1" = "-f" ]; then
  while IFS= read -r line; do
    line="${line%%#*}"; line=$(echo "$line" | tr -d '[:space:]')
    [ -n "$line" ] && urls+=("$line")
  done < "$2"
else
  urls=("$@")
fi
[ ${#urls[@]} -gt 0 ] || { echo "用法：$0 [-f URL文件] | URL ..." >&2; exit 1; }

printf '%s\n' "${urls[@]}" | xargs -P "${JOBS:-10}" -n 1 "$0" --one | sort -t'|' -k2
