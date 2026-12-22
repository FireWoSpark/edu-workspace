#!/bin/bash
# 06_social_search.sh —— 社交平台检索：X 的过滤公式与 Reddit；渠道没登录时给出等价的手动链接
#
# 用法：
#   ./06_social_search.sh              三个模型各跑默认检索式
#   ./06_social_search.sh h3           只跑一个模型：claude | astra | h3
#   LIMIT=20 ./06_social_search.sh     每条检索式取几条
#
# 前提：agent-reach 已装，且加上了 twitter / reddit 渠道并登录（登录必须本人在浏览器里完成，脚本不代登）：
#   agent-reach add twitter && agent-reach login twitter
# 渠道没加上时只打印可点开的检索链接和"不登录的替代路径"，不去抓。
# 为什么要有替代路径：X 的站内检索和 min_faves 过滤都要登录。聚合仓库把 X 帖子连同互动数、采样时间存了下来
#   （Astra：flowith-ai/awesome-gpt-6.3-astra；H3：BeatAPI/awesome-minimax-h3-prompts 的 source 字段），按仓库取数不依赖登录。
# 只读：只搜索、只读帖；不发帖、不点赞、不私信。
# 节流：X 渠道同一时间最多两条查询，两条之间至少隔 10 秒；遇到 NEED_LOGIN / RATE_LIMITED / PLATFORM_BLOCKED / BUSY
#   就停下告诉本人，不换账号、不换后端反复试。
set -o pipefail
LIMIT="${LIMIT:-20}"
only="${1:-all}"
X_Q=(
  "claude|\"claude artifact\" (built OR prompt) min_faves:200"
  "astra|\"GPT-6.3 Astra\" (built OR prompt) min_faves:200"
  "h3|\"MiniMax H3\" OR \"Hailuo 3\" (prompt OR workflow) min_faves:100"
)
R_Q=(
  "claude|claude artifact prompt"
  "astra|GPT-6.3 Astra"
  "h3|MiniMax H3 prompt"
)

enc() { python3 -I -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1]))' "$1"; }

state() {     # 渠道状态：not_added / unverified / …；没装 agent-reach 时返回"未安装"
  command -v agent-reach >/dev/null 2>&1 || { echo 未安装; return; }
  agent-reach doctor --text 2>/dev/null | awk -v c="$1" '$2 == c { print $1; exit }'
}

show_links() {   # $1=模型 $2=X 检索式 $3=Reddit 检索式
  echo "  X（需登录后手动搜）：https://x.com/search?q=$(enc "$2")&f=live"
  echo "  Reddit：               https://www.reddit.com/search/?q=$(enc "$3")"
}

run() {          # $1=渠道 $2=检索式
  local out
  out=$(agent-reach "$1" search "$2" --limit "$LIMIT" 2>&1)
  if printf '%s' "$out" | jq -e '.ok' >/dev/null 2>&1; then
    printf '%s' "$out" | jq -r '.items[] | [.author // "-", (.published_at // "-")[0:10], .url, ((.title // .text // "") | gsub("\\s+"; " "))[0:90]] | @tsv'
  else
    printf '%s' "$out" | jq -r '"  停下：\(.error.code)——\(.error.message)"' 2>/dev/null || printf '  停下：%s\n' "$(printf '%s' "$out" | head -c 200)"
    return 1
  fi
}

TW="$(state twitter)"; RD="$(state reddit)"
for entry in "${X_Q[@]}"; do
  IFS='|' read -r m q <<< "$entry"
  [ "$only" = all ] || [ "$only" = "$m" ] || continue
  echo "== $m =="
  if [ "$TW" = not_added ] || [ "$TW" = 未安装 ]; then
    echo "  X 渠道没配上（${TW}）：要抓的话先 agent-reach add twitter && agent-reach login twitter"   # 变量后紧跟中文全角括号时要加花括号：macOS 自带的 bash 3.2 会吞掉多字节字符的首字节
    show_links "$m" "$q" "$(printf '%s\n' "${R_Q[@]}" | awk -F'|' -v m="$m" '$1 == m { print $2 }')"
  else
    run twitter "$q" || exit 1
    sleep 10
  fi
done
for entry in "${R_Q[@]}"; do
  IFS='|' read -r m q <<< "$entry"
  [ "$only" = all ] || [ "$only" = "$m" ] || continue
  if [ "$RD" = not_added ] || [ "$RD" = 未安装 ]; then
    echo "== ${m} · Reddit 渠道没配上（${RD}），跳过 =="
  else
    echo "== $m · Reddit =="
    run reddit "$q" || exit 1
  fi
done
echo
echo "不登录的替代路径：X 上的帖子已被聚合仓库收录并带互动数 →"
echo "  Astra：python3 -I 05_fetch_astra.py x-cases     （2,896 条，全部带 X 原帖与成片）"
echo "  H3：   python3 -I 04_fetch_h3.py beatapi         （551 条，每条带 X 原帖与提示词出处）"
