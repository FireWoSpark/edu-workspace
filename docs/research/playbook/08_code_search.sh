#!/bin/bash
# 08_code_search.sh —— 在代码（主要是 README）里按短语搜，找出"写明用了某个技能"的仓库
#
# 用法：
#   ./08_code_search.sh '"built with taste-skill"' '"made with taste-skill"'
#   LIMIT=30 ./08_code_search.sh ...     每组取几条（默认 20）
#   SLEEP=12 ./08_code_search.sh ...     两组之间的间隔秒数（默认 7）
#
# 输出：每组查询一行标题，下面是"仓名 | 命中的文件路径"
# 为什么要有这一步：仓库搜索默认只看名称、描述和 topic。要找"README 里写了用了谁"的仓库，
#   一条路是仓库搜索加 in:readme（见 01 的注释），另一条就是这里的代码搜索，按短语精确匹配。
# 怎么读结果：
#   - 空结果就是空。22 文档里 "built with taste-skill" 这类 7 组短语全空，是真实情况，
#     不是接口坏了。先跑一组你知道有结果的短语当对照（例如某个仓库的描述原文），确认搜索本身可用。
#   - 英语常用词不能当短语搜："made with impeccable"、"made with hallmark" 命中的多半是普通英语用法，
#     要逐个打开 README 确认指的是技能。
#   - 短语里的引号要保留：查询写成单引号包双引号，GitHub 才按整句匹配。
# 限度：代码搜索只覆盖 GitHub 已索引的默认分支；限速约 10 次/分钟，所以两组之间等 7 秒。
# 坑：别在 zsh 里用 eval 拼这条命令——jq 里的方括号会被 zsh 当通配符，报 bad pattern。写成脚本文件用 bash 跑。
source "$(dirname "$0")/lib.sh"

[ "$#" -gt 0 ] || { echo "用法：$0 '短语1' '短语2' ...（每组的引号按上面的写法）" >&2; exit 1; }
for q in "$@"; do
  echo; echo "=== code: ${q}"
  gh search code "$q" --limit "${LIMIT:-20}" --json repository,path --jq '.[] | [.repository.nameWithOwner, .path] | join("  |  ")' 2>&1 \
    | cut -c1-200 | head -"${LIMIT:-20}"
  sleep "${SLEEP:-7}"    # 代码搜索限速约 10 次/分钟
done
