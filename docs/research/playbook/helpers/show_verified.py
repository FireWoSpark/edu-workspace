"""把 02_verify_repos.sh 的输出按组打印成表。27 一轮用的。
用法：python3 -I show_verified.py <复核结果.txt> <分组清单.tsv> [组名关键词]
分组清单的写法：组名写成一行"# ---- 组名"，下面每行一个仓库。按星数从高到低打印。"""
import re, sys

groups, cur, order = {}, None, []
for line in open(sys.argv[2], encoding='utf-8'):
    line = line.strip()
    if line.startswith('#'):
        cur = line.lstrip('# ').strip(); groups[cur] = []; order.append(cur)
    elif line:
        groups[cur].append(line)
want = sys.argv[3] if len(sys.argv) > 3 else None
info = {}
for line in open(sys.argv[1], encoding='utf-8'):
    # 一行：星数 fork 比例 仓库 push 日期 created 日期 归档标记 许可 描述；行首可能有"比例异常"
    m = re.match(r'\s*(比例异常)?\s*([\d,]+)\s+([\d,]+)\s+([\d.]+)\s+(\S+)\s+push (\d{4}-\d{2}-\d{2})\s+created (\d{4}-\d{2}-\d{2})\s+(\S+)\s+(\S+)\s+(.*)$', line.rstrip('\n'))
    if m:
        flag, stars, forks, ratio, name, push, created, _, lic, desc = m.groups()
        info[name] = (flag or '', int(stars.replace(',', '')), int(forks.replace(',', '')), ratio, push, created, lic, desc[:70])
for g in order:
    if want and want not in g:
        continue
    rows = sorted([info[r] for r in groups[g] if r in info], key=lambda x: -x[1])
    missing = [r for r in groups[g] if r not in info]
    print(f'\n=== {g} ({len(rows)} 个有数据)')
    for flag, s, f, ratio, push, created, lic, desc in rows:
        print(f'{s:>7} {f:>6}f {ratio:>5} {push} c{created[:7]} {lic[:11]:<11} {flag:<4} {desc}')
    if missing:
        print('  没对上复核结果的：', ' '.join(missing))
