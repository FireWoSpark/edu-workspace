#!/bin/bash
# 04_star_ratio.sh —— 判断星数是不是"真的"
#
# 用法：
#   ./04_star_ratio.sh ratio  OWNER/REPO ...    星 / fork 比（间接证据，能用）
#   ./04_star_ratio.sh timing OWNER/REPO ...    最早一批加星的时间（想看是否"几分钟内暴涨"）
#
# 背景：算命榜第 2 名 SoulMatrix 有 4,681 星却只有 1 个 fork；同一账号的 NaSuno-SongHumanizer 是 5,926 星对 8 个 fork。
#       入榜的其他仓库大约 5–7 星对应 1 个 fork。
# 实测记录（2026-12-18）：timing 的两种写法都没取到——REST 接口（带 star+json 媒体类型）一律 404，
#       GraphQL 的 starredAt 返回空。所以"加星时间"当时只能标"未核实"，不能当结论。
#       这一步保留在脚本里，是为了说明：查不到就如实写查不到，不要用间接证据冒充直接证据。
set -o pipefail
source "$(dirname "$0")/lib.sh"

mode="$1"; shift
case "$mode" in
  ratio)
    for r in "$@"; do
      gh api "repos/$r" --jq '[.stargazers_count, .forks_count, .full_name] | @tsv' 2>/dev/null \
        | awk -F'\t' '{ printf "%7d 星  %6d fork  比例 %6.1f  %s\n", $1, $2, ($2 > 0 ? $1 / $2 : 0), $3 }'
    done ;;
  timing)
    for r in "$@"; do
      echo "### $r"
      # 写法一：REST，带自定义媒体类型才会返回 starredAt
      echo "REST：$(curl -s -m 25 -H "Authorization: Bearer $(gh auth token 2>/dev/null)" \
        -H 'Accept: application/vnd.github.star+json' \
        "https://api.github.com/repos/$r/stargazers?per_page=100&page=1" | head -c 160)"
      # 写法二：GraphQL
      q='query { repository(owner:"'"${r%%/*}"'", name:"'"${r##*/}"'") { stargazerCount stargazers(first:100, orderBy:{field:STARRED_AT, direction:ASC}) { edges { starredAt } } } }'
      echo "GraphQL：$(gh api graphql -f query="$q" --jq '.data.repository | [.stargazerCount, (.stargazers.edges[0].starredAt // "null")] | @tsv' 2>&1 | head -c 200)"
    done ;;
  *)
    echo "用法：$0 ratio|timing OWNER/REPO ..." >&2; exit 1 ;;
esac
