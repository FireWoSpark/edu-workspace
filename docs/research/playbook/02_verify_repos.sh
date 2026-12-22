#!/bin/bash
# 02_verify_repos.sh —— 用仓库 API 精确复核
#
# 用法：
#   ./02_verify_repos.sh yt-dlp/yt-dlp GopeedLab/gopeed     直接给仓名
#   ./02_verify_repos.sh -f repos.txt                       从文件读（每行一个 OWNER/REPO，# 后是注释）
#   RATIO_WARN=20 ./02_verify_repos.sh -f repos.txt         星/fork 比达到 20 的行标"比例异常"
#
# 为什么要有这一步：搜索页给的是"发现时"的数字；fork 数、是否归档、许可证、建仓日期都只有仓库 API 才有。
# 星/fork 比怎么用：正常的流行仓库大约 5–15 星对应 1 个 fork。比值极高（例如 4,681 星对 1 个 fork）
#   是"星数可能不是真的"的间接证据——星可以买，fork 很难买。它只是间接证据，要配合 04_star_ratio.sh 并如实标注。
set -o pipefail
source "$(dirname "$0")/lib.sh"

repos=()
if [ "$1" = "-f" ]; then
  while IFS= read -r line; do
    line="${line%%#*}"; line=$(echo "$line" | tr -d '[:space:]')
    [ -n "$line" ] && repos+=("$line")
  done < "$2"
else
  repos=("$@")
fi
[ ${#repos[@]} -gt 0 ] || { echo "用法：$0 [-f 仓名文件] | OWNER/REPO ..." >&2; exit 1; }

errfile=$(mktemp); trap 'rm -f "$errfile"' EXIT
for r in "${repos[@]}"; do
  row=$(gh api "repos/$r" --jq "$REPO_JQ" 2>"$errfile"); rc=$?
  # 看退出码而不是看输出是否为空：404 时 gh 会把报错 JSON 原样输出，输出并不空。
  # 失败原因的分类（网络超时、404、限流、其他接口错误）写在 lib.sh 的 gh_why 里，07 脚本也用它
  if [ "$rc" -ne 0 ] || [ -z "$row" ]; then
    why=$(gh_why "$errfile" "$rc")
    echo "       -      -     -  ${r}  <-- 取不到：${why}"
    continue
  fi
  # 标记放在行首：描述可能很长，放在行尾会被 cut 截掉
  printf '%s\n' "$row" \
    | awk -F'\t' -v warn="${RATIO_WARN:-0}" '{
        ratio = ($2 > 0) ? $1 / $2 : 0;
        flag  = (warn > 0 && ratio >= warn) ? "比例异常" : "       ";
        printf "%s %7d %6d %6.1f  %-46s push %s  created %s  %-8s %-11s %s\n", flag, $1, $2, ratio, $3, $4, $5, $6, $7, $8 }' \
    | cut -c1-236
done
