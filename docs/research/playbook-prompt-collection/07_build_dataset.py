#!/usr/bin/env python3
# 07_build_dataset.py —— 把各源取回的数据合成一份"50 条样本"，每条按"输入—输出—结构"三段式归档
#
# 用法：
#   python3 -I 07_build_dataset.py             读 OUT/ 下的 JSONL 和 github-repos.tsv，写 OUT/sample-50.jsonl 与 OUT/sample-50.md
#   N=80 python3 -I 07_build_dataset.py        改总量（各源名额同比例放大，取整）
#   OUT=目录 python3 -I 07_build_dataset.py
#
# 三段式字段（每条）：
#   input      适用模型与模式、触发条件、来源、链接
#   output     有没有可看的成片或产物（has_output / output_url）、热度（指标名 + 数值 + 采样日）
#   structure  控制语法骨架（skeleton）、可替换变量（variables）、prompt 节选与原文字数
#   另有 evidence：A 官方一手 / B 有成片可核对 / C 只有文本，没人验证过效果
# 名额怎么定：三个模型各占三分之一；每个模型内部"官方 → 带成片的案例 → 社区仓库"递减，
#   保证每条样本都能追到一个可打开的出处。选哪几条是写死的（id 列表），源数据变了会在终端报"找不到"。
# 骨架是按正则从 prompt 里认出来的（H3 的字段名、[Shot N]、(S1)、<d>[语言]；Claude 的六大模式；Astra 的规则句式），
#   认不出来的写"自由文本"——这本身就是一条信息：第三方案例站的 prompt 多数不是官方字段式。
# 卫生：只读写下来的 JSON/TSV，不联网；运行时用 python3 -I（隔离模式）。
import csv
import json
import os
import re
import sys
from datetime import date

OUT = os.environ.get('OUT', '../data/prompt-collection')
N = int(os.environ.get('N', 50))
TODAY = str(date.today())
SCALE = N / 50
MODEL_CN = {'claude': 'Claude', 'gpt-6.3-astra': 'GPT-6.3 Astra', 'minimax-h3': 'MiniMax H3'}
KIND_CN = {'prompt': '提示词', 'work': '作品', 'skill': 'Skill', 'repo': '仓库', 'resource': '官方文档'}
TIER_CN = {'official': '官方', 'gallery': '画廊/案例站', 'github': 'GitHub', 'social': '社交'}
H3_VARS = ['主体/说话人 (S1)(S2)', '场景与风格', '镜头运动（类型+幅度+速度）', '切点 At 00:0X.XXX', '台词 <d>[语言]…</d>', '环境音', '配乐']
CLAUDE_VARS = ['要匹配的参照物（文件 / 模式 / 截图）', '验收方式（跑测试 / 截图对比 / 阈值）']
ASTRA_VARS = ['任务目标（一句话）', '技术栈（如 three.js / Blender / Suno）', '时长与交付形式']


def load(name):
    path = os.path.join(OUT, name)
    if not os.path.exists(path):
        raise SystemExit(f'缺 {path}，先跑对应的 03/04/05 取数脚本')
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]


def take(seq, n):
    """按名额取前 n 个（名额随 N 同比例缩放，至少 1 个）。"""
    return seq[:max(1, round(n * SCALE))]


def by_ids(rows, ids, label):
    idx = {r['id']: r for r in rows}
    missing = [i for i in ids if i not in idx]
    if missing:
        print(f'  注意：{label} 里找不到 {missing}（源数据变了？）', file=sys.stderr)
    return [idx[i] for i in ids if i in idx]


def spread(rows, n):
    """从已取回的样本里等距挑 n 个，尽量覆盖不同分类。"""
    n = max(1, round(n * SCALE))
    step = max(1, len(rows) // n)
    return rows[::step][:n]


def lang(text):
    if re.search(r'[\u3040-\u30ff]', text):
        return '日语'
    if re.search(r'[\uac00-\ud7af]', text):
        return '韩语'
    if re.search(r'[\u4e00-\u9fff]', text):
        return '中文'
    return '英语' if re.search(r'[A-Za-z]{3}', text) else '其他'


# ---------- 骨架：按正则从 prompt 里认控制语法 ----------
H3_MARKS = [
    ('三字段式', r'^\s*integrated_multimodal_description:'), ('六段式', r'^\s*subject_definitions:'),
    ('首帧/尾帧对齐指令', r'^For the target video, at 0\.00 seconds|^How the reference pictures align'),
    ('镜头 [Shot N]', r'\[Shot \d+\]'), ('切点 At 00:0X.XXX', r'At \d{2}:\d{2}\.\d{3}'), ('说话人 (S1)', r'\(S\d(,S\d)*\)'),
    ('台词 <d>[语言]…</d>', r'<d>\['), ('参考标签 <Picture/Video/Audio N>', r'<(?:Picture|Video|Audio) \d+>'),
    ('主体 <Subject N>', r'<Subject \d+>'), ('画外音 off-screen voiceover', r'off-screen voiceover'),
    ('跨切点 <scenetrans>', r'<scenetrans>'), ('屏幕文字（引号原文）', r'reading "[^"\n]{1,40}"'),
    ('镜头运动术语', r'push(?:es|ing)? in|pull(?:s|ing)? out|pan(?:s|ning)? (?:left|right)|tilt(?:s|ing)? (?:up|down)|truck(?:s|ing)?|arc shot|tracking shot|static shot|POV'),
    ('切镜动词 the camera cuts to', r'camera cuts to|shot cuts to|shot transitions to|shot changes to|shot switches to'),
]


def skeleton_h3(r):
    p = r.get('prompt') or ''
    if r['kind'] == 'skill':
        return '官方 SKILL.md：工作流步骤 + 参考文件（base-en.txt / ref-en.txt）', ['输入模式 T2VA/I2VA/FL2VA/L2VA/Ref2VA', '风格模板（8 个）']
    found = [name for name, pat in H3_MARKS if re.search(pat, p, re.M)]
    if not found:
        found = ['自由文本（非官方字段式）']
    if len(p) < 120:
        found.append('一句话任务指令')
    return '、'.join(found), H3_VARS


def skeleton_claude(r):
    if r['kind'] == 'work':
        return '单文件交互式 Artifact（HTML/CSS/JS，可 Remix）', ['主题与玩法', '视觉风格']
    if r['kind'] == 'repo':
        return r.get('notes') or '见仓库', ['—']
    p = (r.get('prompt') or '').lower()
    slots = r.get('slots') or {}
    pats = []
    if re.search(r'\b(run|test|compare|verify|confirm|screenshot|fix)\b', p):
        pats.append('带自检')
    if re.search(r'\b(same|pattern|existing|match)\b', p):
        pats.append('给参照')
    if re.search(r'\d\s*(%|ms|kb|px)|under \d|above \d', p) or {'target', 'goal', 'amount'} & slots.keys():
        pats.append('给阈值')
    if r.get('needs') or (r.get('trigger') or '').startswith('粘贴') or any(str(v).startswith('@') for v in slots.values()):
        pats.append('直接给材料')
    if 'subagent' in p:
        pats.append('交给子代理')
    if re.search(r'skill|hook|mcp|claude\.md', p):
        pats.append('固化成 skill / 规则 / 工具')
    if re.search(r'\b(plan|list|which files|interview)\b', p) and not re.search(r'\bedit|implement|fix|write tests', p):
        pats.append('先探明再动手')
    variables = [f'{{{k}}}' for k in slots] + (['要匹配的参照物', '验收方式'] if not slots else [])
    return ' + '.join(pats) or '一句话说清要什么', variables or CLAUDE_VARS


def skeleton_astra(r):
    if r['kind'] == 'resource':
        return '官方文档条目', ['—']
    if r['kind'] == 'repo':
        return r.get('notes') or '见仓库', ['—']
    if r['tier'] == 'official':
        return '系统提示词规则：情境 → 期望行为 → 例外条件', ['情境（被质疑 / 受阻 / 进度更新 / 代写 / 动画）', '期望行为', '例外条件']
    p = r.get('prompt') or ''
    if r['kind'] == 'work' or not p:
        return '作品（作者未公开 prompt）', ASTRA_VARS
    stack = [s for s in ('three.js', 'webgl', 'blender', 'suno', 'mcp', 'mv', 'fps', 'trailer', 'video', '游戏', '宣传片') if s in p.lower()]
    return f'一句话任务指令（{lang(p)}，{len(p)} 字符' + (f'；提到 {"、".join(stack)}' if stack else '') + '）', ASTRA_VARS


def evidence(r):
    if r['kind'] == 'repo':
        return 'C 只核对了仓库元数据'
    if r['tier'] == 'official':
        return 'A 官方一手'
    return 'B 有成片可核对' if r.get('has_output') == 'yes' else 'C 只有文本，效果未核'


def heat(r):
    pop = r.get('popularity')
    if not pop:
        return None
    m, v = pop.get('metric', ''), pop.get('views', pop.get('value'))
    if m == 'X views / likes':
        wan = f'{v / 10000:.1f}万' if v and v >= 10000 else v
        return f'{wan}播放 · {pop.get("likes")} 赞（{pop.get("at")} 采样）'
    return f'{v:,} ★' if v is not None else None


def archive(r, skeleton, variables, note=''):
    p = r.get('prompt') or ''
    return {
        'model': r['model'], 'kind': r['kind'], 'tier': r['tier'], 'id': r['id'], 'title': r['title'],
        'input': {'source': r['source_name'], 'url': r['url'], 'trigger': r.get('trigger') or '', 'mode': r.get('engine') or ''},
        'output': {'has_output': r.get('has_output'), 'output_url': r.get('output_url'), 'heat': heat(r)},
        'structure': {'skeleton': skeleton, 'variables': variables, 'prompt_chars': len(p), 'prompt_excerpt': p[:400]},
        'evidence': evidence(r), 'notes': '；'.join(x for x in [r.get('notes'), note] if x),
        'verified_by': r.get('verified_by'), 'fetched_at': r.get('fetched_at'),
    }


def repo_rows(model, names, note):
    path = os.path.join(OUT, 'github-repos.tsv')
    if not os.path.exists(path):
        raise SystemExit(f'缺 {path}，先跑 ./02_discover_repos.sh')
    with open(path, encoding='utf-8') as f:
        idx = {r[3]: r for r in csv.reader(f, delimiter='\t')}
    out = []
    for n in names:
        if n not in idx:
            print(f'  注意：github-repos.tsv 里没有 {n}', file=sys.stderr)
            continue
        stars, forks, name, pushed, flag, desc = idx[n][1], idx[n][2], idx[n][3], idx[n][4], idx[n][5], idx[n][6]
        out.append(archive({'model': model, 'kind': 'repo', 'tier': 'github', 'id': 'repo-' + name, 'title': name, 'url': 'https://github.com/' + name,
                            'source_name': 'GitHub', 'trigger': desc, 'has_output': 'unknown', 'verified_by': 'gh-api', 'fetched_at': TODAY,
                            'popularity': {'metric': 'GitHub stars', 'value': int(stars), 'at': TODAY},
                            'notes': f'★ {stars} · fork {forks} · 推送 {pushed}' + (f' · 标记：{flag}' if flag != '-' else '') + note},
                           '见仓库（未逐条读内容）', ['—']))
    return out


def cell(s, n):
    s = re.sub(r'\s+', ' ', str(s if s not in (None, '') else '—')).replace('|', '｜')
    return s if len(s) <= n else s[:n - 1] + '…'


def main():
    rows = []
    # ---- Claude：官方库 12 + 画廊 1 + 仓库 4 ----
    lib = load('claude-code-prompt-library.jsonl')
    start = [r['id'] for r in sorted((r for r in lib if r['start_here']), key=lambda r: r['start_here'])]
    picks = start + ['implement-from-a-screenshot', 'build-a-small-internal', 'draft-a-spec-by', 'fix-a-precise-visual',
                     'run-a-security-review', 'turn-a-recurring-task', 'migrate-a-pattern-across']
    for r in take(by_ids(lib, picks, 'Claude 官方库'), 12):
        rows.append(archive(r, *skeleton_claude(r), note=('官方 "Why this works"：' + r['why'].split('. ')[0]) if r.get('why') else ''))
    for r in take(by_ids(load('claude-madewithclaude-gallery.jsonl'), ['mwc-3d-physics-playground'], 'Made with Claude'), 1):
        rows.append(archive(r, *skeleton_claude(r)))
    rows += take(repo_rows('claude', ['multica-ai/andrej-karpathy-skills', 'hesreallyhim/awesome-claude-code',
                                      'VoltAgent/awesome-claude-code-subagents', 'Piebald-AI/claude-code-system-prompts'], ''), 4)

    # ---- MiniMax H3：官方案例 4 + 官方 skill 2 + 官方展示柜 4 + X 出处词库 4 + 案例站 2 + 仓库 1 ----
    for r in take(by_ids(load('h3-official-cases.jsonl'), ['official-case-1-t2va', 'official-case-2-i2va', 'official-case-3-fl2va', 'official-case-4-l2va'], 'H3 官方案例'), 4):
        rows.append(archive(r, *skeleton_h3(r)))
    for r in take(by_ids(load('h3-official-skills.jsonl'), ['official-skill-h3-prompt-writing', 'official-skill-brand-promo-video-generator'], 'H3 官方 skill'), 2):
        rows.append(archive(r, *skeleton_h3(r)))
    for r in spread(load('h3-atlascloud-sample.jsonl'), 4):
        rows.append(archive(r, *skeleton_h3(r)))
    for r in spread(load('h3-beatapi-sample.jsonl'), 4):
        rows.append(archive(r, *skeleton_h3(r), note=f"X 原帖 {r.get('x_post')}"))
    mva = load('h3-maxvideoai-examples.jsonl')
    mva_pick = ([next((r for r in mva if 'multi-shot' in r['title'].lower() and r.get('engine') == 'MiniMax H3 Max'), None),
                 next((r for r in mva if 'dialogue' in r['title'].lower()), None)] + mva)
    for r in take([r for r in mva_pick if r], 2):
        rows.append(archive(r, *skeleton_h3(r)))
    rows += take(repo_rows('minimax-h3', ['LoveRain1997/h3-prompt-journal', 'BeatAPI/awesome-minimax-h3-prompts'], ''), 1)

    # ---- GPT-6.3 Astra：官方指南 5 + X 上公开了 prompt 的 7 + 热门作品 2 + 仓库 2 ----
    for r in take(load('astra-openai-guide-excerpts.jsonl'), 5):
        rows.append(archive(r, *skeleton_astra(r), note=f"用法：{r['trigger']}"))
    for r in take(load('astra-x-prompts.jsonl'), 7):
        rows.append(archive(r, *skeleton_astra(r), note=f"作者 {r.get('author')} · {r.get('posted')}"))
    for r in take(load('astra-x-top-works.jsonl'), 2):
        rows.append(archive(r, *skeleton_astra(r), note=f"作者 {r.get('author')} · {r.get('posted')}"))
    rows += take(repo_rows('gpt-6.3-astra', ['momozi1996/awesome-gpt-6.3-astra-games', '51bodila/101-percent-of-astra-6.3'], ''), 2)

    # ---- 落盘 ----
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f'sample-{N}.jsonl'), 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    counts = {(m, k): sum(1 for r in rows if r['model'] == m and r['kind'] == k) for m in MODEL_CN for k in KIND_CN}
    lines = [f'# 样本 {len(rows)} 条（{TODAY} 取数；每条的完整字段见 sample-{N}.jsonl）', '',
             '三段式：**输入** = 适用模式与触发条件；**输出** = 有没有成片可看、热度；**结构** = 控制语法骨架与可替换变量。'
             '证据 A 官方一手 / B 有成片可核对 / C 只有文本。', '']
    for m, cn in MODEL_CN.items():
        mine = [r for r in rows if r['model'] == m]
        lines += [f'## {cn}（{len(mine)} 条：' + '、'.join(f'{KIND_CN[k]} {v}' for (mm, k), v in counts.items() if mm == m and v) + '）', '',
                  '| # | 类型 | 名称 | 热度 | 输入：适用模式 / 触发 | 结构骨架 | 可替换变量 | 证据 | 来源 |',
                  '|---|---|---|---|---|---|---|---|---|']
        for r in mine:
            i = rows.index(r) + 1
            lines.append('| ' + ' | '.join([str(i), KIND_CN[r['kind']], f"[{cell(r['title'], 40)}]({r['input']['url']})", cell(r['output']['heat'], 30),
                                            cell(r['input']['trigger'] or r['input']['mode'], 44), cell(r['structure']['skeleton'], 60),
                                            cell('、'.join(r['structure']['variables']) if r['structure']['variables'] != ['—'] else '—', 60),
                                            r['evidence'][:1], cell(r['input']['source'], 22)]) + ' |')
        lines.append('')
    with open(os.path.join(OUT, f'sample-{N}.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    ev = {e: sum(1 for r in rows if r['evidence'].startswith(e)) for e in 'ABC'}
    print(f'样本 {len(rows)} 条 → sample-{N}.jsonl / .md；' + '，'.join(f'{cn} {sum(1 for r in rows if r["model"] == m)}' for m, cn in MODEL_CN.items())
          + f'；证据 A {ev["A"]} / B {ev["B"]} / C {ev["C"]}；带成片 {sum(1 for r in rows if r["output"]["has_output"] == "yes")}')


if __name__ == '__main__':
    main()
