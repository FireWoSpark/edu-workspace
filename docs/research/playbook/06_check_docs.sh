#!/bin/bash
# 06_check_docs.sh —— 写完文档后的机械自检
#
# 用法：./06_check_docs.sh ../13-problem-first-usecases.md ../README.md
#
# 检查四件事：
#   1. 相对链接（./xxx）指向的文件存在
#   2. 每张表格各行竖线数一致（列数对齐——单元格里混进一个未转义的 | 就会把表撑坏）
#   3. 必备章节齐全（结论先行 / 难点与现实差异 / 中国特殊情况）
#   4. 文中引用的 §N 在本文里确实有第 N 节（只对带编号章节的文档检查）
#
# 为什么要交给脚本：模型写长文档时可能把链接写错、把表格写歪。这类问题靠"回读"很容易漏——
#   本次写 14 文档时就出过两处（一个写错的章节号、一个撑坏表格的竖线），都是落盘后回读才发现的。
#   回读会累，脚本不会；规则性检查交给脚本更可靠。
for f in "$@"; do
  dir=$(dirname "$f")
  echo "== $f"
  # 1. 相对链接
  grep -oE '\]\(\./[^)#]+' "$f" | sed 's/](\.\///' | sort -u | while IFS= read -r p; do
    [ -e "$dir/$p" ] || echo "  断链：$p"
  done
  # 2. 表格列数
  awk '/^\|/ { n = gsub(/\|/, "|"); if (!intable) { intable = 1; want = n; start = NR } else if (n != want) { printf "  表格列数不一致：第 %d 行有 %d 个竖线，表头（第 %d 行）是 %d 个\n", NR, n, start, want } ; next } { intable = 0 }' "$f"
  # 3. 必备章节
  for s in "结论先行" "难点与现实差异" "中国特殊情况"; do
    grep -q "$s" "$f" || echo "  缺章节：$s"
  done
  # 4. §N 引用（没有编号章节的文档跳过，比如索引页）
  secs=$(grep -E '^## [0-9]+\.' "$f" | sed -E 's/^## ([0-9]+)\..*/\1/' | tr '\n' ' ')
  if [ -n "$secs" ]; then
    for ref in $(grep -oE '§[0-9]+' "$f" | sort -u | tr -d '§'); do
      case " $secs " in *" $ref "*) ;; *) echo "  §$ref 引用的章节不存在（本文的章节：$secs）" ;; esac
    done
  fi
  echo "  行数 $(wc -l < "$f" | tr -d ' ')，表格 $(grep -c '^|---' "$f")，章节：${secs:-（无编号章节）}"
done
