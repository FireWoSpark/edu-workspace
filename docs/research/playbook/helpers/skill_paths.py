#!/usr/bin/env python3
# skill_paths.py —— 把 07_list_skills.sh 的输出和入围清单对上，列出每个仓库该读哪个 SKILL.md
#
# 用法：
#   python3 -I helpers/skill_paths.py 入围清单.tsv [手动路径.tsv|-] 目录树文件.txt [目录树文件2.txt …] > 路径清单.tsv
#   例：python3 -I helpers/skill_paths.py ../data/extract-css-skills/04_shortlist.tsv manual.tsv \
#         ../data/extract-css-skills/06_skills_tree.txt > ../data/extract-css-skills/07_skill_paths.tsv
#   输出每行"仓库<TAB>路径"，顺序跟入围清单一致，可以直接喂给 while read 循环逐个取 SKILL.md。
#
# 规则：入围清单里"#"开头是分组注释；手动路径.tsv 每行"仓库<TAB>路径"，给多技能仓库指定要读的子技能；
#   没有手动路径、而目录树里恰好只有 1 个 SKILL.md 的仓库，自动取那一个；其余的跳过。
#
# 为什么要有这一步：29 文档那轮先手工做这件事，把路径错配给了相邻仓库——07 的输出是"先列路径、
#   后写汇总行"，按汇总行去认后面的路径，正好错一位，结果 20 多份 SKILL.md 取到 404（返回 127 字节的报错 JSON）。
#   这里改成先攒路径、读到汇总行再归到仓名下，并对每个手动路径检查它确实在那个仓库的目录树里。
# 注意：手动路径不在目录树里时照常输出，但在屏幕上报告；读回来的正文先看字节数，127 字节就是 404。
# 安全：读的是下载来的文本，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys

def read_shortlist(fn):
    repos = []
    for line in open(fn, encoding='utf-8'):
        line = line.strip()
        if line and not line.startswith('#'):
            repos.append(line)
    return repos

def read_manual(fn):
    man = {}
    if fn == '-':
        return man
    for line in open(fn, encoding='utf-8'):
        if line.strip():
            r, p = line.rstrip('\n').split('\t')
            man.setdefault(r, []).append(p)
    return man

def read_trees(fns):
    paths = {}
    for fn in fns:
        buf = []
        for line in open(fn, encoding='utf-8'):
            line = line.rstrip('\n')
            if line.startswith('  ') and line.strip().endswith('SKILL.md'):
                buf.append(line.strip())
                continue
            if 'SKILL.md' in line and ' 个' in line:
                repo = line.split('（')[0]
                paths.setdefault(repo, []).extend(buf)
                buf = []
    return paths

def main(argv):
    if len(argv) < 4:
        sys.exit("用法：skill_paths.py 入围清单.tsv [手动路径.tsv|-] 目录树文件.txt […]")
    shortlist, manual_fn, tree_fns = argv[1], argv[2], argv[3:]
    repos = read_shortlist(shortlist)
    manual = read_manual(manual_fn)
    paths = read_trees(tree_fns)
    n = bad = skipped = 0
    for r in repos:
        rows = []
        if r in manual:
            for p in manual[r]:
                if p not in paths.get(r, []):
                    print(f'手动路径不在目录树里：{r} {p}', file=sys.stderr)
                    bad += 1
                rows.append(p)
        elif len(paths.get(r, [])) == 1:
            rows.append(paths[r][0])
        if not rows:
            skipped += 1
            continue
        for p in rows:
            print(f'{r}\t{p}')
        n += len(rows)
    print(f'输出 {n} 行；跳过 {skipped} 个仓库（目录树里 0 个或多个 SKILL.md，又没给手动路径）；手动路径对不上的 {bad} 个', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv)
