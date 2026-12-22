#!/bin/bash
# 11_read_readme_features.sh —— 一批仓库的 README 按关键词抽读：先看它是什么，再看有没有"创建 / 编辑 / 界面 / 评测"这些功能行
#
# 用法：./11_read_readme_features.sh xingkongliang/skills-manager refly-ai/refly …
#   HEAD=3 LINES=7 WIDTH=170 可以调：开头打印几行、每个仓库最多打印几条命中、每行截到多少字符
#
# 为什么要有它：24、25 文档那两轮要判断几十个仓库"有没有图形界面、能不能创建 Skill"。
#   整份 README 读下来太占地方，只读开头又看不到功能。这里每个仓库固定打印"开头几行 + 命中关键词的几行"。
# 只读：只调 GitHub API；不 clone、不安装、不运行任何第三方代码。
# 坑一：README 超过 512KB 时 raw 媒体类型会被截断（见 lib.sh 的 readme_full）。做功能抽查时截断不影响结论，就不走 blob 接口了。
# 坑二：macOS 自带的 bash 3.2 里，变量后面紧跟中文全角括号会吞掉首字节，所以一律写成 ${r}（…）。
# 坑三：`$?` 要在 gh api 之后立刻存下来，中间插了别的命令就不是它的退出码了。

source "$(dirname "$0")/lib.sh"

HEAD="${HEAD:-3}" LINES="${LINES:-7}" WIDTH="${WIDTH:-170}"
# 命中这些词的行才会被打印：创建、脚手架、生成、向导、编辑器、界面技术、评测、校验、预览
PAT='creat|scaffold|generat|wizard|builder|editor|dashboard|desktop app|electron|tauri|flutter|swiftui|menu ?bar|tray|vs ?code|extension|raycast|eval|lint|validat|preview|workbench|studio|gui'

for r in "$@"; do
  f=$(mktemp); err=$(mktemp)
  if ! gh api -H "Accept: application/vnd.github.raw" "repos/$r/readme" >"$f" 2>"$err"; then
    rc=$?
    echo "=== $r：$(gh_why "$err" "$rc")"
    rm -f "$f" "$err"; continue
  fi
  echo "=== ${r}（README $(wc -c < "$f" | tr -d ' ') 字节）"
  # 开头：去掉空行、徽章行、HTML 标签行
  grep -v -E '^\s*$|^\s*<|^\[!\[|^!\[|^\s*\[!\[' "$f" | head -n "$HEAD" | cut -c1-"$WIDTH" | sed 's/^/  头  /'
  # 功能行：带行号，方便回查
  grep -n -i -E "$PAT" "$f" | grep -v -E '^[0-9]+:\s*<|shields\.io|img src' | head -n "$LINES" | cut -c1-"$WIDTH" | sed 's/^/  命  /'
  rm -f "$f" "$err"
done
