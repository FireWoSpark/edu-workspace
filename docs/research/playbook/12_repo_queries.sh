#!/bin/bash
# 12_repo_queries.sh —— 按查询清单批量发现候选（27 一轮写的）
#
# 用法：
#   ./12_repo_queries.sh <查询清单.tsv> <数据目录>
#   清单每行：组别<TAB>类型<TAB>查询。类型写 repo（仓库搜索，按星数取前 20）或 code（代码搜索，取前 50）；
#   空行和 # 开头的行跳过。
# 结果：<数据目录>/01.json、02.json…（按清单里有效行的顺序编号，每个是一条查询的原始返回），
#       <数据目录>/queries.tsv（清单的原样拷贝）、<数据目录>/summary.tsv（序号、组别、类型、命中总数、本页条数、查询）
# 接下来：
#   python3 -I helpers/agg_queries.py <数据目录> <候选池.tsv>      合成候选池（去重、按星数排、标出出现在哪几组）
#   ./02_verify_repos.sh -f <入围清单> > <复核结果.txt>              入围的仓库逐个精确复核
#   python3 -I helpers/show_verified.py <复核结果.txt> <入围清单> [组名关键词]   按组打印成表
# 节流：仓库搜索约 30 次/分钟（每次后停 2.2 秒），代码搜索约 10 次/分钟（每次后停 7.5 秒）。
#       代码搜索一页最多 50 条，命中的仓库超过这个数时只能拿到前 50 个文件所在的仓库，不是全部。
# 续跑：某个序号的 json 已经存在且不是空文件，就不再请求，只重新数一遍。所以中断后原样重跑即可。
set -u
qf="${1:?用法：$0 <查询清单.tsv> <数据目录>}"; dd="${2:?缺数据目录}"
mkdir -p "$dd"
n=0; sum=""
while IFS=$'\t' read -r list kind q; do
  [ -z "${list:-}" ] && continue
  case "$list" in '#'*) continue ;; esac
  n=$((n + 1)); id=$(printf '%02d' "$n")
  if [ -s "$dd/$id.json" ]; then
    skip=1
  else
    skip=0
    if [ "$kind" = "code" ]; then
      gh api -X GET search/code -f q="$q" -f per_page=50 > "$dd/$id.json" 2> "$dd/$id.err"; wait_s=7.5
    else
      gh api -X GET search/repositories -f q="$q" -f sort=stars -f order=desc -f per_page=20 > "$dd/$id.json" 2> "$dd/$id.err"; wait_s=2.2
    fi
  fi
  # 命中总数来自接口的 total_count；本页条数是实际拿到的。报错或空文件记成 ERR
  cnt=$(python3 -I -c 'import json,sys
try:
    d = json.load(open(sys.argv[1], encoding="utf-8")); print(d.get("total_count", "ERR"), len(d.get("items", [])), sep="\t")
except Exception:
    print("ERR", 0, sep="\t")' "$dd/$id.json" 2>/dev/null)
  sum="${sum}${id}"$'\t'"${list}"$'\t'"${kind}"$'\t'"${cnt}"$'\t'"${q}"$'\n'
  [ "$skip" = 1 ] || sleep "$wait_s"
done < "$qf"
cp "$qf" "$dd/queries.tsv"
printf '%s' "$sum" > "$dd/summary.tsv"
printf '%s' "$sum"
echo "DONE ${n} queries -> ${dd}"
