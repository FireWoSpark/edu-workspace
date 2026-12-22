#!/bin/bash
# 01_audit_sources.sh —— 核实"别人给的来源清单"：网站能不能打开、仓库在不在
#
# 用法：
#   ./01_audit_sources.sh                 核实 sources-claimed.txt（本次拿到的清单）
#   ./01_audit_sources.sh -f 清单.txt      每行一个 URL，或 "repo 所有者/仓库名"；# 后是注释
#   JOBS=6 ./01_audit_sources.sh          网站检查的并发数（默认 10）
#
# 输出：类型 | 结论 | 来源 | 标题或描述
# 结论怎么读：
#   ✓ 存在      HTTP 200，或仓库接口有返回
#   ✗ 不存在    404
#   ⚠ 地区屏蔽  标题带 "not available"——页面在，但本地区打不开，内容未核实
#   ⚠ 反爬      403 / 429 或标题 "Just a moment"——内容未核实
#   ⚠ 连不上    000——本机网络问题，不等于不存在
# 这一步只能判"在不在"，判不了"清单对它的描述是否属实"——那要打开页面抽着读（../playbook/03_read_readme.sh 或人工）。
# 仓库检查要看退出码：仓名不存在时 gh 把报错 JSON 原样打到标准输出，只看输出是否为空会误判成"存在"。
set -o pipefail
PB="$(cd "$(dirname "$0")/../playbook" && pwd)"
if [ "$1" = "-f" ]; then LIST="$2"; else LIST="$(dirname "$0")/sources-claimed.txt"; fi
[ -f "$LIST" ] || { echo "用法：$0 [-f 清单.txt]" >&2; exit 1; }
TMP=$(mktemp -d -t source-audit)
: > "$TMP/urls.txt"; : > "$TMP/repos.txt"
grep -vE '^[[:space:]]*(#|$)' "$LIST" | while IFS= read -r line; do
  case "$line" in
    repo\ *) printf '%s\n' "${line#repo }" >> "$TMP/repos.txt" ;;
    http*)   printf '%s\n' "$line" >> "$TMP/urls.txt" ;;
    *)       echo "跳过看不懂的行：$line" >&2 ;;
  esac
done

if [ -s "$TMP/urls.txt" ]; then
  "$PB/05_check_urls.sh" -f "$TMP/urls.txt" | awk -F ' \\| ' '{
    code = $1; t = $3; v = "⚠ 未知"
    if (t ~ /[Nn]ot available/) v = "⚠ 地区屏蔽"            # evolink.ai 返回的就是这种：页面在，本地区不给看
    else if (code == "200") v = "✓ 存在"
    else if (code == "404") v = "✗ 不存在"
    else if (code == "000") v = "⚠ 连不上"
    else if (code == "403" || code == "429" || t ~ /Just a moment/) v = "⚠ 反爬"
    printf "网站 | %s | %s | %s\n", v, $2, substr(t, 1, 64)
  }'
fi

if [ -s "$TMP/repos.txt" ]; then
  while IFS= read -r r; do
    out=$(gh api "repos/$r" --jq '[.stargazers_count, .pushed_at[0:10], (.description // "")] | @tsv' 2>/dev/null); rc=$?
    if [ "$rc" -eq 0 ] && [ -n "$out" ]; then
      printf '仓库 | ✓ 存在 | %s | ★ %s · 推送 %s · %s\n' "$r" "$(printf '%s' "$out" | cut -f1)" "$(printf '%s' "$out" | cut -f2)" "$(printf '%s' "$out" | cut -f3 | cut -c1-56)"
    else
      printf '仓库 | ✗ 不存在 | %s | 404、已改名或私有\n' "$r"
    fi
  done < "$TMP/repos.txt"
fi
rm -rf "$TMP"
