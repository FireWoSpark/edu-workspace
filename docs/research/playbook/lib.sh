#!/bin/bash
# lib.sh —— 公共函数与统一格式（被同目录其他脚本 source）
#
# 依赖：GitHub CLI（gh，已用 `gh auth login` 登录）、curl、python3。不需要单独装 jq，gh 自带 --jq。
# 安全：全部是只读操作——只调 GitHub API、只抓网页做文本提取；不 clone、不安装、不运行任何第三方仓库的代码。

UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'

# 搜索接口（gh search repos）返回的字段是驼峰命名：stargazersCount、fullName、pushedAt
SEARCH_JQ='.[] | [(.stargazersCount|tostring), .fullName, (.pushedAt[0:10]), (.description // "")] | join("  |  ")'

# 仓库接口（gh api repos/X）返回的字段是下划线命名：stargazers_count、full_name、pushed_at
# 两套字段名不一样——本次调研第一版把它们混用，星数列全是空白。
# 仓名不存在时（HTTP 404），gh 会把接口的报错 JSON 原样打到标准输出，jq 根本不生效——
# 所以调用方要看退出码，不能只看输出是不是空。
REPO_JQ='if .full_name then [.stargazers_count, .forks_count, .full_name, (.pushed_at[0:10]), (.created_at[0:10]), (if .archived then "ARCHIVED" else "-" end), (.license.spdx_id // "none"), (.description // "")] | @tsv else empty end'

# 把 gh 的一次失败归成几类原因，返回一句中文说明。
# 为什么需要：gh 对 404、限流、网络超时、接口 5xx 都返回退出码 1，光看退出码分不清，
#   把"网络超时"写成"仓名写错"会让人去改一个本来没错的仓名（19 文档那轮出过）。
# 参数：$1 是 gh 写到标准错误的第一行；$2 可选，是退出码，只在没有任何输出时附上。
#   用法：errfile=$(mktemp); gh api ... 2>"$errfile"; rc=$?; why=$(gh_fail_reason "$(head -1 "$errfile")" "$rc")
# 注意：变量一律写成 ${why}。macOS 自带的 bash 3.2 里，夹在两个中文字符之间的 $why 会被整个吞掉。
gh_fail_reason() {
  local why="${1:-}" rc="${2:-}"
  case "$why" in
    *timeout*|*"dial tcp"*|*"connection refused"*|*"no such host"*|*"connection reset"*|*"EOF"*)
      echo "网络不通或超时，稍后重试（${why}）" ;;
    *"HTTP 404"*)  echo "HTTP 404：仓名写错，或仓库已改名 / 删除 / 私有" ;;
    *"HTTP 403"*|*"rate limit"*) echo "HTTP 403：可能被限流，等一分钟再试" ;;
    "HTTP "*|*"HTTP "*) echo "GitHub 接口报错（${why}）" ;;
    "")            echo "没有任何输出（退出码 ${rc}）" ;;
    *)             echo "其他错误（${why}）" ;;
  esac
}

# 取 gh 的标准错误第一行，交给 gh_fail_reason。参数是存放标准错误的临时文件和退出码。
#   用法：why=$(gh_why "$errfile" "$rc")
gh_why() {
  gh_fail_reason "$(head -1 "$1" | tr -d '\r' | cut -c1-110)" "$2"
}

# 发现候选仓库。参数原样传给 `gh search repos`，所以关键词、--topic、--owner 都能用：
#   gh_search "agent skills"
#   gh_search --topic ai-agents --topic tutorial      # 多个 topic 要分开写，不能塞进一个字符串
#   gh_search --owner datawhalechina agent
# 搜索 API 限速约 30 次/分钟，循环里要留间隔。
gh_search() {
  gh search repos --sort stars --limit "${SEARCH_LIMIT:-12}" \
    --json fullName,stargazersCount,description,pushedAt --jq "$SEARCH_JQ" "$@"
}

# 用仓库 API 精确复核一批仓库：星数、fork 数、星/fork 比、最后推送、建仓日期、是否归档、许可证、描述
#   verify_repos yt-dlp/yt-dlp GopeedLab/gopeed
verify_repos() {
  local r
  for r in "$@"; do
    gh api "repos/$r" --jq "$REPO_JQ" 2>/dev/null \
      | awk -F'\t' '{ ratio = ($2 > 0) ? $1 / $2 : 0; printf "%7d %6d %6.1f  %-46s push %s  created %s  %-8s %-11s %s\n", $1, $2, ratio, $3, $4, $5, $6, $7, $8 }' \
      | cut -c1-215
  done
}

# 读 README 全文。
# 坑一：超过 512KB 的 README 用 raw 媒体类型会被截断。本次在 awesome-mcp-servers 上踩到——
#   1.8MB 的文件只读到 512KB，条目数从 5,083 数成了 1,397，差点据此错改子代理的正确结果。
# 坑二：`$(...)` 会吞掉末尾的换行，取回的内容比原文件少 1 个字节，按"字节数相等"校验永远不过。
# 所以大的改走 blob 接口，按"字节数不少于原文件减 1"校验，失败重试三次。
#   readme_full OWNER/REPO
readme_full() {
  local r="$1" size sha out n i
  size=$(gh api "repos/$r/readme" --jq .size 2>/dev/null)
  [ -n "$size" ] || { echo "ERROR: 取不到 $r 的 README（仓名写错或已改名？）" >&2; return 1; }
  if [ "$size" -le 512000 ]; then
    gh api -H "Accept: application/vnd.github.raw" "repos/$r/readme"
  else
    sha=$(gh api "repos/$r/readme" --jq .sha)
    for i in 1 2 3; do
      out=$(gh api "repos/$r/git/blobs/$sha" --jq .content 2>/dev/null | tr -d '\n' | base64 -d 2>/dev/null)
      n=$(printf '%s' "$out" | wc -c | tr -d ' ')
      if [ "$n" -ge $((size - 1)) ]; then printf '%s\n' "$out"; return 0; fi
      sleep 3
    done
    echo "ERROR: $r 的 README（$size 字节）经 blob 接口三次都没取全" >&2
    return 1
  fi
}
