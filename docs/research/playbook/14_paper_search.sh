#!/bin/bash
# 14_paper_search.sh —— 按查询清单批量找论文（30 一轮写的）
#
# 用法：
#   ./14_paper_search.sh -f <查询清单.tsv> -o <数据目录>
#   清单每行：组别<TAB>引擎<TAB>查询。引擎写 openalex 或 arxiv；空行和 # 开头的行跳过。
#   YEAR=2023 PER=50 ./14_paper_search.sh -f … -o …
#       YEAR  只要这一年之后发表的（openalex 用；默认 2022，填 0 就不筛）
#       PER   每组查询取前几篇（默认 50，两个接口一页的上限都是 50）
# 结果：<数据目录>/01.json 或 01.html…（按清单顺序编号，每组一份原始返回）、queries.tsv（清单原样拷贝）；
#   标准输出一行一篇，制表符分隔：序号 组别 引擎 命中总数 被引数 年份 标题 来源 机构 标识 开放获取
#   （arxiv 行的被引数是 "-"，来源是 arXiv，标识是 arXiv 编号加提交日期）
# 怎么写查询：
#   openalex 用 title_and_abstract.search，只搜标题和摘要；短语加双引号，可以用 AND / OR / NOT，查询里不要写逗号（逗号是筛选条件之间的分隔符）。
#     例："socratic" AND ("tutor" OR "teaching")
#   arxiv 是站内搜索框的写法（空格分词，all 字段），按提交日期倒序。
# 为什么要有这一步：论文是这类题目的"证据层"——产品页只说有效，到底有没有对照实验要看论文。
#   30 文档那轮先试了 Semantic Scholar（没 key 时 429）和 arXiv 官方接口 export.arxiv.org/api/query（这台机器上一直 429
#   "Rate exceeded"，出口 IP 共享），能稳定用的是 OpenAlex 和 arXiv 的搜索结果页。
# 为什么不用 OpenAlex 默认的 search 参数：它是全文任意词命中，按被引数排出来的是不相干的高被引论文
#   （"socratic tutor" 的第一页里有《Liberalism and Empire》）；换成 title_and_abstract.search 并限定年份才对题。
# 节流：openalex 每次后停 1 秒，arxiv 每次后停 4 秒。续跑同 12：某个序号的文件已存在且非空就不再请求。
# 额度：openalex 不带 key 时，和同一出口 IP 的所有人共享每天 0.10 美元的免费额度（一次查询约 0.001 美元，
#   返回的 meta.notice 里有说明）；量大的话去 openalex.org/settings/api 申请免费 key，网址里加 api_key= 参数。
# 注意：被引数是 OpenAlex 当天的计数；预印本和正式发表版可能各算一条，按标题去重。
#   两个接口都要带代理（本机是 127.0.0.1:4780，用 scutil --proxy 查）。读的是下载来的文本，Python 一律 -I。
set -u
qf=""; dd=""
while [ $# -gt 0 ]; do
  case "$1" in
    -f) qf="$2"; shift 2 ;;
    -o) dd="$2"; shift 2 ;;
    *) echo "用法：$0 -f <查询清单.tsv> -o <数据目录>" >&2; exit 1 ;;
  esac
done
[ -n "$qf" ] && [ -n "$dd" ] || { echo "用法：$0 -f <查询清单.tsv> -o <数据目录>" >&2; exit 1; }
mkdir -p "$dd"
here="$(cd "$(dirname "$0")" && pwd)"
year="${YEAR:-2022}"; per="${PER:-50}"
n=0
while IFS=$'\t' read -r grp engine q; do
  [ -z "${grp:-}" ] && continue
  case "$grp" in '#'*) continue ;; esac
  n=$((n + 1)); id=$(printf '%02d' "$n")
  if [ "$engine" = "arxiv" ]; then
    url="https://arxiv.org/search/?query=$(python3 -I -c 'import sys,urllib.parse; print(urllib.parse.quote_plus(sys.argv[1]))' "$q")&searchtype=all&abstracts=show&order=-announced_date_first&size=${per}"
    wait_s=4; ext=html
  else
    engine=openalex
    yr=""; [ "$year" != "0" ] && yr=",publication_year:>${year}"
    url="https://api.openalex.org/works?filter=title_and_abstract.search:$(python3 -I -c 'import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$q")${yr}&sort=cited_by_count:desc&per-page=${per}&select=id,doi,title,publication_year,cited_by_count,authorships,primary_location,open_access,locations,type"
    wait_s=1; ext=json
  fi
  if [ ! -s "$dd/$id.$ext" ]; then
    curl -sS -L -m 60 -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36' -o "$dd/$id.$ext" -w '%{http_code}' "$url" > "$dd/$id.code" 2>"$dd/$id.err"
    printf '\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$grp" "$engine" "$url" "$(cat "$dd/$id.code")" "$q" >> "$dd/requests.tsv"
    sleep "$wait_s"
  fi
  python3 -I "$here/helpers/paper_rows.py" "$id" "$grp" "$engine" "$dd/$id.$ext" 2>/dev/null
done < "$qf"
cp "$qf" "$dd/queries.tsv"
