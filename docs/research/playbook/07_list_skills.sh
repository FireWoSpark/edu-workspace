#!/bin/bash
# 07_list_skills.sh —— 列出一个仓库里的全部 SKILL.md
#
# 用法：
#   ./07_list_skills.sh kaankiziltug/logo-design-skill anthropics/skills
#   ./07_list_skills.sh -f repos.txt                       从文件读（每行一个 OWNER/REPO，# 后是注释）
#   ONLY_COUNT=1 ./07_list_skills.sh -f repos.txt          只输出个数
#   EXCLUDE='^dist/' ./07_list_skills.sh rampstackco/claude-skills   不数 dist/ 下的副本
#
# 为什么要有这一步：搜 "logo skill" 会搜出模型仓库、素材仓库、落地页仓库，描述里都带 skill 或 logo。
# 是不是 Agent Skill，看目录树里有没有 SKILL.md 最可靠；合集仓库则靠它找出与题目相关的子技能。
# 怎么读结果：个数是 0 的不算技能（20 文档里的 inkloom 就是这样排除的）；个数很多的是合集，
#   把路径按关键词筛一遍再决定哪个子技能入榜。
# 注意：目录树接口对超大仓库会截断，截断时个数只是下限，脚本会标出来。
# 限度：大小写不同的文件名（例如 skill.md）不算在内，脚本最后会提醒有没有这种文件。
set -o pipefail
source "$(dirname "$0")/lib.sh"

repos=()
if [ "$1" = "-f" ]; then
  while IFS= read -r line; do
    line="${line%%#*}"; line=$(echo "$line" | tr -d '[:space:]')
    [ -n "$line" ] && repos+=("$line")
  done < "$2"
else
  repos=("$@")
fi
[ ${#repos[@]} -gt 0 ] || { echo "用法：$0 [-f 仓名文件] | OWNER/REPO ..." >&2; exit 1; }

errfile=$(mktemp); trap 'rm -f "$errfile"' EXIT
for r in "${repos[@]}"; do
  # 先取默认分支：仓库不一定是 main（例如 alchaincyf/huashu-design 是 master）
  br=$(gh api "repos/$r" --jq .default_branch 2>"$errfile"); rc=$?
  # 看退出码，不看输出是否为空：404 时 gh 会把报错 JSON 原样输出，分支名看上去"有值"
  if [ "$rc" -ne 0 ] || [ -z "$br" ]; then
    echo "${r}  <-- 取不到默认分支：$(gh_why "$errfile" "$rc")"
    continue
  fi
  # 变量不叫 path：在 zsh 里 path 和 PATH 是绑定的，赋值会把命令路径清空
  tree=$(gh api "repos/$r/git/trees/${br}?recursive=1" --jq '.truncated, .tree[].path' 2>"$errfile"); rc=$?
  if [ "$rc" -ne 0 ]; then
    echo "${r}  <-- 目录树取不到：$(gh_why "$errfile" "$rc")"
    continue
  fi
  printf '%s\n' "$tree" | awk -v r="${r}" -v br="${br}" -v only="${ONLY_COUNT:-0}" -v ex="${EXCLUDE:-}" '
      NR == 1 { truncated = ($0 == "true"); next }
      ex != "" && $0 ~ ex { next }
      /(^|\/)SKILL\.md$/ { n++; if (only != "1") print "  " $0; next }
      /(^|\/)[Ss][Kk][Ii][Ll][Ll]\.md$/ { lower = 1 }
      END {
        printf "%s（%s 分支）SKILL.md %d 个%s%s\n", r, br, n, \
          (truncated ? "（目录树被截断，这是下限）" : ""), (lower ? "（另有小写的 skill.md，没有计入，见脚本注释）" : "")
      }'
done
