#!/bin/bash
# 01_github_search.sh —— 发现候选仓库
#
# 用法：
#   ./01_github_search.sh                        跑本次调研用过的一组示例查询
#   ./01_github_search.sh "agent skills" 八字    只跑你给的查询
#   SEARCH_LIMIT=5 ./01_github_search.sh tarot   每个查询取几条（默认 12）
#   ./01_github_search.sh --topic ai-agents --topic tutorial    主题搜索
#   ./01_github_search.sh --owner datawhalechina agent          按作者搜索
#
# 输出：星数 | 仓名 | 最后推送 | 描述
# 原则：搜索只用来"发现"。搜索结果的星数可能滞后，也看不到 fork 数、归档状态、许可证——
#       入榜之前一律用 02_verify_repos.sh 走仓库 API 复核。
source "$(dirname "$0")/lib.sh"

if [ "$#" -gt 0 ]; then
  # 单个关键词，或一组 --topic / --owner 参数，都原样传给 gh_search
  case "$1" in
    --*) gh_search "$@" | cut -c1-210 ;;
    *)   for q in "$@"; do echo; echo "=== $q ==="; gh_search "$q" | cut -c1-210; sleep 2; done ;;
  esac
  exit 0
fi

echo "########## 关键词搜索（中英文都要搜：两边的结果不重叠）"
for q in "agent skills" "prompt engineering tutorial" "agents from scratch" "llm course" "八字" "万能下载" "text to music"; do
  echo; echo "=== $q ==="; gh_search "$q" | cut -c1-210
  sleep 2    # 搜索 API 限速约 30 次/分钟
done

echo; echo "########## 主题搜索"
echo "=== --topic ai-agents --topic tutorial ==="; gh_search --topic ai-agents --topic tutorial | cut -c1-210; sleep 2
echo "=== --topic personal-ai ==="; gh_search --topic personal-ai | cut -c1-210; sleep 2

echo; echo "########## 按作者搜索"
echo "=== --owner datawhalechina agent ==="; gh_search --owner datawhalechina agent | cut -c1-210
