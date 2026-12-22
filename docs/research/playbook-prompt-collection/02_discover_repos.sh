#!/bin/bash
# 02_discover_repos.sh —— 按模型发现 GitHub 上的 prompt / 作品聚合仓库，并标出"版本可能不对"的
#
# 用法：
#   ./02_discover_repos.sh              三个模型各跑一组默认查询，各取星数最高的前几个
#   ./02_discover_repos.sh claude       只跑一个模型：claude | astra | h3
#   SEARCH_LIMIT=8 TOP=8 ./02_discover_repos.sh
#   OUT=目录 ./02_discover_repos.sh      同时把全部结果写一份 github-repos.tsv
#
# 输出：模型 | ★ | 星/fork | 仓名 | 最后推送 | 标记 | 描述
# 为什么要标版本：搜 "astra" 会混进 GPT-6 / 6.2 Astra 时代的仓库，搜 "hailuo" 会混进 Hailuo 02 / 2.3 的。
#   新模型的能力和语法变了，旧仓库的模板不能直接当成新模型的"高复用 prompt"。
#   名字和描述里写的是旧版本号的，标"旧版"。
# 原则不变：搜索只用来发现；搜索结果的星数可能滞后，入榜前用 ../playbook/02_verify_repos.sh 复核。
source "$(dirname "$0")/../playbook/lib.sh"
TOP="${TOP:-8}"
OUT="${OUT:-$(dirname "$0")/../data/prompt-collection}"
mkdir -p "$OUT"
Q_CLAUDE=("awesome-claude-code" "claude artifacts prompts" "claude code subagents" "claude code skills" "awesome claude prompts" "CLAUDE.md")
Q_ASTRA=("awesome gpt-6.3 astra" "gpt-6.3 astra" "astra prompts" "astra codex AGENTS.md")
Q_H3=("awesome minimax h3 prompts" "minimax h3 prompts" "minimax h3 skill" "hailuo prompts" "minimax h3 comfyui")
: > "$OUT/github-repos.tsv"    # 每次运行重建；discover 里按模型追加

discover() {    # $1=模型名，其余=查询；查询之间隔 2 秒（搜索 API 限速约 30 次/分钟）
  local m="$1" out="$OUT/github-repos.tsv" q got; shift
  for q in "$@"; do
    # 用 REST 搜索接口，不用 `gh search repos "几个词"`：后者会把整串当成带引号的精确短语去搜
    # （请求里是 q="minimax h3 comfyui"），结果少一大截——同一词组，短语搜最高 274★，按词搜最高 3,123★。
    # 确实要搜词组本身，就在查询两端自己加引号。
    # 描述在 jq 里按字符截断（awk 的 substr 按字节切，会切出半个汉字，下游 cut 直接报 Illegal byte sequence）。
    if got=$(gh api -X GET search/repositories -f q="$q" -f sort=stars -f per_page="${SEARCH_LIMIT:-10}" \
             --jq '.items[] | [.stargazers_count, .forks_count, .full_name, .pushed_at[0:10], ((.description // "")[:70])] | @tsv' 2>&1); then
      printf '%s\n' "$got"
    else
      echo "查询失败（限流或网络）：$q → $(printf '%s' "$got" | head -c 150)" >&2
    fi
    sleep 2
  done | sort -rn | awk -F'\t' -v m="$m" -v top="$TOP" -v out="$out" '
    !seen[$3]++ {                                   # 先按星数排好，再去重：同名的只留第一次出现（星数最高）
      key = tolower($3 " " $5); flag = "-"
      if (m == "astra" && key ~ /gpt[- ]?6/ && key !~ /6\.3/) flag = "旧版"
      if (m == "h3" && key ~ /hailuo[- ]?0?2([^0-9]|$)/ && key !~ /h3/) flag = "旧版"
      n++
      if (n <= top) printf "%s | %d | %.1f | %s | %s | %s | %s\n", m, $1, $1 / ($2 > 0 ? $2 : 1), $3, $4, flag, $5
      printf "%s\t%d\t%d\t%s\t%s\t%s\t%s\n", m, $1, $2, $3, $4, flag, $5 >> out
    }'
}

case "${1:-all}" in
  claude) discover claude "${Q_CLAUDE[@]}" ;;
  astra)  discover astra  "${Q_ASTRA[@]}" ;;
  h3)     discover h3     "${Q_H3[@]}" ;;
  all)    discover claude "${Q_CLAUDE[@]}"; discover astra "${Q_ASTRA[@]}"; discover h3 "${Q_H3[@]}" ;;
  *)      echo "用法见文件开头注释" >&2; exit 1 ;;
esac
