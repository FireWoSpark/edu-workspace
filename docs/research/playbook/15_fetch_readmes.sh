#!/bin/bash
# 15_fetch_readmes.sh —— 按清单一次抓下各仓库的 README（31 一轮写的）
#
# 用法：
#   ./15_fetch_readmes.sh -f <清单> -o <目录>
#   清单每行一个 owner/repo；空行、# 开头的行（包括 "# ---- 组名"）跳过。
# 结果：<目录>/owner_repo.md（README 原文，文件名把 / 换成 _）、<目录>/_errors.txt（取不到的仓名和原因）
# 续跑：某个文件已经存在且不是空的，就不再请求。
# 接下来：python3 -I helpers/readme_digest.py <目录> …   按关键词出摘要，再决定读哪几份的全文
# 为什么要有这一步：入围上百个仓库时，要很快判断"它是什么、有没有某项功能"，逐个跑 03 太慢；
#   先全部抓下来，再用 readme_digest.py 按自定义的关键词计数、摘行。29、30 两轮都是临时写循环做的。
# 注意：抓下来的是第三方文本，只读不执行。目录要新建、只放下载的文件；脚本放在别的目录（本目录）。
#   接口返回 404 时 gh 把报错 JSON 打到标准输出并返回非零，这里看退出码，不把报错当成 README 存下来。
set -u
qf=""; dd=""
while [ $# -gt 0 ]; do
  case "$1" in
    -f) qf="$2"; shift 2 ;;
    -o) dd="$2"; shift 2 ;;
    *) echo "用法：$0 -f <清单> -o <目录>" >&2; exit 1 ;;
  esac
done
[ -n "$qf" ] && [ -n "$dd" ] || { echo "用法：$0 -f <清单> -o <目录>" >&2; exit 1; }
mkdir -p "$dd"
n=0; ok=0; skip=0; err=0
: > "$dd/_errors.txt"
while IFS= read -r line || [ -n "${line:-}" ]; do
  repo=$(printf '%s' "$line" | tr -d '[:space:]')
  [ -z "$repo" ] && continue
  case "$repo" in '#'*) continue ;; esac
  n=$((n + 1))
  out="$dd/$(printf '%s' "$repo" | tr '/' '_').md"
  if [ -s "$out" ]; then skip=$((skip + 1)); continue; fi
  if gh api -H "Accept: application/vnd.github.raw" "repos/$repo/readme" > "$out.tmp" 2> "$dd/.err"; then
    mv "$out.tmp" "$out"; ok=$((ok + 1))
  else
    rm -f "$out.tmp"
    printf '%s\t%s\n' "$repo" "$(head -c 200 "$dd/.err" | tr '\n' ' ')" >> "$dd/_errors.txt"; err=$((err + 1))
  fi
done < "$qf"
rm -f "$dd/.err"
echo "清单 ${n} 个：新抓 ${ok}，已有跳过 ${skip}，取不到 ${err}（见 $dd/_errors.txt）"
