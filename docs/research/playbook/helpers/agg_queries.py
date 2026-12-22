"""把 12_repo_queries.sh 存下的检索结果合成候选池（去重后按星数排）。27 一轮用的。
用法：python3 -I agg_queries.py <数据目录> <输出 tsv> [每组最多打印几行，默认 45]
输出 tsv 的列：仓库、星数、fork、最后推送、是否归档、许可、出现在哪几组、描述（截到 110 字符）、命中的文件（代码搜索才有，至多 3 个）
序号按清单里有效行的数目算（去掉空行和 # 开头的行），和 12 的编号一致。
代码搜索的每条结果是"仓库里的一个文件"，同一个仓库会命中多次，这里并成一行。"""
import glob, json, os, sys

dd, out = sys.argv[1], sys.argv[2]
per_list = int(sys.argv[3]) if len(sys.argv) > 3 else 45
lists, order = {}, []
n = 0
for line in open(os.path.join(dd, 'queries.tsv'), encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if len(p) < 3 or not p[0] or p[0].startswith('#'):
        continue
    n += 1
    lists['%02d' % n] = p[0]
    if p[0] not in order:
        order.append(p[0])
pool, errors, parsed = {}, [], 0
for f in sorted(glob.glob(os.path.join(dd, '*.json'))):
    try:
        d = json.load(open(f, encoding='utf-8'))
        items = d['items']
    except Exception as e:
        errors.append((os.path.basename(f), str(e)[:60])); continue
    parsed += 1
    for it in items:
        repo = it.get('repository') if 'repository' in it else it
        name = repo.get('full_name')
        if not name:
            continue
        row = pool.setdefault(name, {
            'name': name, 'stars': repo.get('stargazers_count') or 0, 'forks': repo.get('forks_count'),
            'pushed': (repo.get('pushed_at') or '')[:10], 'archived': bool(repo.get('archived')),
            'license': ((repo.get('license') or {}).get('spdx_id')), 'sets': set(), 'paths': set(),
            'desc': ' '.join((repo.get('description') or '').split())[:110]})
        row['sets'].add(lists.get(os.path.basename(f)[:2], '?'))
        if it.get('path') and len(row['paths']) < 3:
            row['paths'].add(it['path'])
rows = sorted(pool.values(), key=lambda r: (-r['stars'], r['name']))
with open(out, 'w', encoding='utf-8') as fh:
    for r in rows:
        fh.write('\t'.join([r['name'], str(r['stars']), str(r['forks']), r['pushed'], str(r['archived']), str(r['license']),
                            ','.join(sorted(r['sets'])), r['desc'], ';'.join(sorted(r['paths']))]) + '\n')
print('parsed files:', parsed, '| errors:', errors[:5], '| unique repos:', len(rows))
for L in order:
    sub = [r for r in rows if L in r['sets']]
    print(f'\n===== 组 {L}: {len(sub)} 个仓库（打印前 {min(per_list, len(sub))} 个）')
    for r in sub[:per_list]:
        tag = 'ARCH ' if r['archived'] else ''
        print(f"{r['stars']:>7} {r['forks']:>6}f {r['pushed']} {tag}{r['name'][:46]:<46} x{len(r['sets'])} {r['desc'][:84]}")
        if r['paths']:
            print(f"{'':26}命中文件: {'; '.join(sorted(r['paths']))[:150]}")
