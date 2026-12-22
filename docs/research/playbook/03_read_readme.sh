#!/bin/bash
# 03_read_readme.sh —— 只读 README 里"能回答问题"的那部分，避免把整篇塞进上下文
#
# 用法：
#   ./03_read_readme.sh outline OWNER/REPO [行数]   标题 + 列表项 + 表格行（看课程大纲、分类结构）
#   ./03_read_readme.sh head    OWNER/REPO [行数]   开头若干行，去掉空行和 HTML 标签（看它是什么、支不支持某功能）
#   ./03_read_readme.sh grep    OWNER/REPO 正则     只看命中的行（验证"README 里有没有写到 X"）
#   ./03_read_readme.sh count   OWNER/REPO          数条目：几种常见的列表写法各数一遍
#   ./03_read_readme.sh full    OWNER/REPO          输出全文（超过 512KB 自动改走 blob 接口），一般接管道再处理
#
# 为什么要"抽着读"：README 动辄几万字，整篇读进上下文既贵又挤掉别的东西。
#   而多数问题只需要结构信息——"这门课有哪几课""这个合集分几类""有没有 skills"——标题和表格行就够了。
# 数条目的教训：不同合集的写法不一样（"- ["、目录式、图库卡片），换一种写法数字就差很多。
#   所以报告数字时要写明"按哪种写法数的"，拿不准就几种都数。
set -o pipefail
source "$(dirname "$0")/lib.sh"

mode="$1"; repo="$2"; n="${3:-45}"
case "$mode" in
  outline)
    readme_full "$repo" | grep -E '^(#{1,3} |[-*] \[|[0-9]+\||\| *\[?[0-9])' | cut -c1-170 | head -"$n" ;;
  head)
    readme_full "$repo" | grep -vE '^\s*$|^<|^\[!\[|^!\[' | cut -c1-210 | head -"$n" ;;
  grep)
    readme_full "$repo" | grep -iE -- "$3" | cut -c1-230 ;;
  count)
    full=$(readme_full "$repo")
    printf '%s：README 共 %s 字节\n' "$repo" "$(printf '%s\n' "$full" | wc -c | tr -d ' ')"
    printf '  顶层 "- [" 行：   %s\n' "$(printf '%s\n' "$full" | grep -cE '^- \[')"
    printf '  所有 "- [" 行：   %s（含缩进的子条目）\n' "$(printf '%s\n' "$full" | grep -cE '^[[:space:]]*- \[')"
    printf '  二级 / 三级标题： %s / %s\n' "$(printf '%s\n' "$full" | grep -cE '^## ')" "$(printf '%s\n' "$full" | grep -cE '^### ')"
    printf '  目录式条目行：   %s（形如"   [名称 - 描述](链接)"）\n' "$(printf '%s\n' "$full" | grep -cE '^[[:space:]]+\[[^]]+\]\(')"
    printf '  图库卡片：       %s（<sub><b>名称</b></sub>）\n' "$(printf '%s\n' "$full" | grep -oE '<sub><b>[^<]{2,90}</b></sub>' | wc -l | tr -d ' ')" ;;
  full)
    readme_full "$repo" ;;
  *)
    echo "用法见文件开头注释" >&2; exit 1 ;;
esac
