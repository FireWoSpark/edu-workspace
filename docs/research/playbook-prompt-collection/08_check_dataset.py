#!/usr/bin/env python3
# 08_check_dataset.py —— 数据集自检：文件能不能读、必备字段全不全、链接像不像链接、有没有重复、样本名额够不够
#
# 用法：
#   python3 -I 08_check_dataset.py            检查 OUT 下所有 JSONL
#   N=50 python3 -I 08_check_dataset.py       顺便检查 sample-50 的名额（默认 50）
#   OUT=目录 python3 -I 08_check_dataset.py
#
# 输出：每个文件一行（条数、各模型条数、问题），最后一行总结；有问题时退出码为 1。
# 为什么要自检：合并、改名额、换源之后很容易带出"空链接""同一条出现两次""某个模型一条都没有"，
#   这些在表格里肉眼很难发现。写完文档后另跑 ../playbook/06_check_docs.sh 查断链和表格列数。
# 查不了的也写明白：脚本只看字段形状，判断不了"这条 prompt 效果到底好不好"。
import glob
import json
import os
import re
import sys
from collections import Counter

OUT = os.environ.get('OUT', '../data/prompt-collection')
N = int(os.environ.get('N', 50))
MODELS = {'claude', 'gpt-6.3-astra', 'minimax-h3'}
# 取数脚本的行：这些字段必须有
BASE = ['model', 'tier', 'kind', 'source_name', 'url', 'id', 'title', 'has_output', 'verified_by', 'fetched_at']
# 样本的行：来源、链接、成片挪进了 input / output 两段里，另外要有 structure 和 evidence
SAMPLE = ['input', 'output', 'structure', 'evidence']
NESTED = {'source_name': ('input', 'source'), 'url': ('input', 'url'), 'has_output': ('output', 'has_output'), 'output_url': ('output', 'output_url')}


def get(r, k, is_sample):
    """样本行按嵌套位置取字段；取数脚本的行是平的。"""
    if is_sample and k in NESTED:
        return r.get(NESTED[k][0], {}).get(NESTED[k][1])
    return r.get(k)


def check(path, is_sample):
    rows, problems = [], []
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        try:
            rows.append(json.loads(line))
        except ValueError as e:
            problems.append(f'第 {n} 行不是合法 JSON：{e}')
    need = BASE + (SAMPLE if is_sample else [])
    for r in rows:
        miss = [k for k in need if get(r, k, is_sample) in ('', None)]
        if miss:
            problems.append(f'{r.get("id", "?")} 缺字段 {miss}')
        if not str(get(r, 'url', is_sample) or '').startswith(('http://', 'https://')):
            problems.append(f'{r.get("id", "?")} 的 url 不像链接：{str(get(r, "url", is_sample))[:40]}')
        if r.get('model') not in MODELS:
            problems.append(f'{r.get("id", "?")} 的 model 不认识：{r.get("model")}')
        if get(r, 'has_output', is_sample) == 'yes' and not get(r, 'output_url', is_sample):
            problems.append(f'{r.get("id", "?")} 写了有成片却没有 output_url')
        if is_sample:
            s = r['structure']
            if not s.get('skeleton'):
                problems.append(f'{r["id"]} 没认出骨架')
            if r['output'].get('has_output') == 'yes' and not r['evidence'].startswith(('A', 'B')):
                problems.append(f'{r["id"]} 有成片但证据等级是 {r["evidence"][:1]}')
    dup = [k for k, v in Counter(r['id'] for r in rows).items() if v > 1]
    if dup:
        problems.append(f'id 重复：{dup[:5]}')
    by = Counter(r.get('model') for r in rows)
    if is_sample:
        want = len(rows)
        if want != N:
            problems.append(f'样本 {want} 条，名额 {N}')
        if any(by[m] < N // 6 for m in MODELS):
            problems.append(f'有模型不足 {N // 6} 条：{dict(by)}')
    return rows, by, problems


def main():
    files = sorted(glob.glob(os.path.join(OUT, '*.jsonl')))
    if not files:
        raise SystemExit(f'{OUT} 下没有 JSONL，先跑 03/04/05/07')
    bad = 0
    for p in files:
        name = os.path.basename(p)
        rows, by, problems = check(p, name.startswith('sample-'))
        bad += len(problems)
        summary = ' '.join(f'{m}:{by[m]}' for m in MODELS if by[m])
        print(f'{name:<40} {len(rows):>4} 条  {summary:<34}' + (f'  ✗ {len(problems)} 个问题' if problems else '  ✓'))
        for x in problems[:4]:
            print(f'    - {x[:150]}')
    print('自检通过' if not bad else f'共 {bad} 个问题，先修再写文档')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
