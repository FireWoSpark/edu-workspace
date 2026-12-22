#!/usr/bin/env python3
# 04_fetch_h3.py —— 取 MiniMax H3 的 prompt 与成片：官方 skill、两个带出处的词库、一个带渲染参数的案例站
#
# 用法：
#   python3 -I 04_fetch_h3.py official             官方 h3-prompt-writing 里的完整案例（4 个基础模式 + 1 个全参考模式）
#   python3 -I 04_fetch_h3.py skills               官方仓库自带的 9 个 skill（8 个风格化视频 skill 各带成片 GIF）
#   python3 -I 04_fetch_h3.py beatapi   [条数]    BeatAPI 词库（551 个 JSON，每条带 X 原帖、提示词出处、成片）→ 等距抽样
#   python3 -I 04_fetch_h3.py atlascloud [条数]    AtlasCloudAI 词库里标注 official 的条目
#   python3 -I 04_fetch_h3.py maxvideoai [页数]    MaxVideoAI 案例站：列表页 → 每条详情页的原始 prompt、渲染参数、成片
#   python3 -I 04_fetch_h3.py all                  以上全部
#   LIMIT=40 PAGES=2 OUT=目录 python3 -I 04_fetch_h3.py all    用环境变量改默认值
#
# 输出：每个子命令写一个 JSONL 到 OUT（默认 ../data/prompt-collection），并打印一行统计。
# 为什么分这四个源：官方 skill 定"语法"，BeatAPI 定"出处"（X 原帖 + 提示词在哪条回复里），
#   AtlasCloud 是官方展示柜的搬运，MaxVideoAI 是唯一带"渲染参数 + 当前报价"的。
# GitHub 一律走 gh：本机直连 github.com 会超时，gh 正常（见 playbook/README.md）。
# 坑一：BeatAPI 的 prompts/ 里不只有 JSON，还有 README.md 和几个子目录，要先过滤；551 个里有 1 个缺 source 字段。
# 坑二：MaxVideoAI 详情页里"Original render settings"出现三次（卡片、正文、多语言文案），按标签顺序 Engine→Mode→Duration→…匹配才稳。
# 卫生：下载的压缩包和网页是不可信数据。压缩包只解到临时目录、用 filter='data' 解（拒绝越界路径），
#   只读其中的 JSON 和文本，不执行任何文件；运行时用 python3 -I（隔离模式）。
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import tarfile
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from urllib.parse import unquote

REPO_H3 = 'MiniMax-AI/MiniMax-H3'
REPO_BEAT = 'BeatAPI/awesome-minimax-h3-prompts'
REPO_ATLAS = 'AtlasCloudAI/awesome-minimax-h3-prompts'
MVA = 'https://maxvideoai.com'
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
TODAY = str(date.today())
OUT = os.environ.get('OUT', '../data/prompt-collection')
RAW = os.path.join(os.environ.get('RAW', os.path.join(os.environ.get('TMPDIR', '/tmp'), 'prompt-collection')))


def gh(args):
    r = subprocess.run(['gh', 'api', *args], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f'gh api {" ".join(args)} 失败：{r.stderr.decode(errors="ignore")[:200]}')
    return r.stdout


def gh_raw(repo, path):
    return gh(['-H', 'Accept: application/vnd.github.raw', f'repos/{repo}/contents/{path}']).decode('utf-8', 'ignore')


def gh_json(repo, path=''):
    return json.loads(gh([f'repos/{repo}/{path}'.rstrip('/')]))


def curl(url, dest):
    code = subprocess.run(['curl', '-sL', '-m', '60', '-A', UA, '-o', dest, '-w', '%{http_code}', url],
                          capture_output=True, text=True).stdout
    if code != '200':
        raise RuntimeError(f'HTTP {code} {url}')
    return open(dest, encoding='utf-8', errors='ignore').read()


def write(name, rows):
    path = os.path.join(OUT, name)
    os.makedirs(OUT, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(f'{name}：写出 {len(rows)} 条')


def row(**kw):
    base = {'model': 'minimax-h3', 'tier': 'official', 'kind': 'prompt', 'source_name': 'MiniMax 官方仓库 ' + REPO_H3,
            'id': '', 'title': '', 'trigger': '', 'prompt': '', 'slots': None, 'has_output': 'no', 'output_url': None,
            'popularity': None, 'notes': '', 'verified_by': 'gh-api', 'fetched_at': TODAY}
    base.update(kw)
    return base


def evenly(items, n):
    """从有序列表里等距取 n 个（不随机，同样的输入每次结果一样）。"""
    if n >= len(items) or n <= 0:
        return items
    step = len(items) / n
    return [items[int(i * step)] for i in range(n)]


# ---------- official：官方 skill 里的完整案例 ----------
def official(_):
    branch = gh_json(REPO_H3)['default_branch']
    base_ref, ref_ref = 'skills/h3-prompt-writing/references/base-en.txt', 'skills/h3-prompt-writing/references/ref-en.txt'
    base, ref = gh_raw(REPO_H3, base_ref), gh_raw(REPO_H3, ref_ref)
    blob = f'https://github.com/{REPO_H3}/blob/{branch}/'
    rows = []
    for m in re.finditer(r'### Case (\d+): (\w+)\n\n(.*?)\n\n```text\n(.*?)\n```', base, re.S):
        n, mode, note, prompt = m.groups()
        rows.append(row(id=f'official-case-{n}-{mode.lower()}', title=f'官方案例 {n}：{mode}', url=blob + base_ref,
                        trigger={'T2VA': '文生视频', 'I2VA': '首帧图生视频', 'FL2VA': '首尾帧生视频', 'L2VA': '尾帧图生视频'}[mode],
                        prompt=prompt.strip(), notes=note.strip(), has_output='no'))
    m = re.search(r'## 7\. Complete Example.*?```text\n(.*?)\n```', ref, re.S)
    if m:
        rows.append(row(id='official-case-5-ref2va', title='官方案例 5：Ref2VA（全参考）', url=blob + ref_ref,
                        trigger='全参考（图片 + 视频 + 音色参考）', prompt=m.group(1).strip(),
                        notes='六段式：subject_definitions → summary → retention_analysis → detailed_description → overall_soundscape → non_diegetic_music'))
    write('h3-official-cases.jsonl', rows)


# ---------- skills：官方仓库自带的 skill ----------
def skills(_):
    info = gh_json(REPO_H3)
    assets = {i['name'] for i in gh_json(REPO_H3, 'contents/assets')}
    rows = []
    for item in gh_json(REPO_H3, 'contents/skills'):
        if item['type'] != 'dir':
            continue
        text = gh_raw(REPO_H3, f'skills/{item["name"]}/SKILL.md')
        # description 多数写成多行块（description: >- 后面缩进若干行），只取第一行会得到一个 ">"，所以要把缩进续行拼起来
        m = re.search(r'^description:[ \t]*(.*?)(?=^\S|\Z)', text, re.S | re.M)
        desc = ' '.join(l.strip() for l in m.group(1).splitlines() if l.strip() and l.strip() not in ('|', '>', '|-', '>-', '|+', '>+')) if m else ''
        gif = f'{item["name"]}.gif' in assets
        rows.append(row(kind='skill', id=f'official-skill-{item["name"]}', title=item['name'],
                        url=f'https://github.com/{REPO_H3}/blob/{info["default_branch"]}/skills/{item["name"]}/SKILL.md',
                        trigger=desc.strip('"')[:200], prompt=None,
                        has_output='yes' if gif else 'no',
                        output_url=f'https://github.com/{REPO_H3}/blob/{info["default_branch"]}/assets/{item["name"]}.gif' if gif else None,
                        notes='写 prompt 的通用 skill，任何 agent 可用' if item['name'] == 'h3-prompt-writing'
                              else '风格化视频 skill，依赖 MiniMax Hub 画布，不可移植'))
    write('h3-official-skills.jsonl', rows)


# ---------- beatapi：带 X 出处的第三方词库 ----------
def beatapi(limit):
    branch = gh_json(REPO_BEAT)['default_branch']
    d = os.path.join(RAW, 'h3-beatapi')
    os.makedirs(d, exist_ok=True)
    tgz = os.path.join(d, 'repo.tgz')
    if not os.path.exists(tgz):                       # 约 7MB，走 gh 要一两分钟，所以缓存
        open(tgz, 'wb').write(gh([f'repos/{REPO_BEAT}/tarball']))
    ext = os.path.join(d, 'extract')
    shutil.rmtree(ext, ignore_errors=True)
    os.makedirs(ext)
    with tarfile.open(tgz) as t:
        t.extractall(ext, filter='data')
    pdir = os.path.join(ext, os.listdir(ext)[0], 'prompts')
    rows, bad = [], []
    for f in sorted(os.listdir(pdir)):
        if f.endswith('.json'):
            try:
                r = json.load(open(os.path.join(pdir, f), encoding='utf-8'))
                r['_file'] = f
                rows.append(r)
            except (ValueError, OSError):
                bad.append(f)
    ok = [r for r in rows if r.get('prompt') and r.get('source')]
    print(f'{REPO_BEAT}：{len(rows)} 个 JSON，缺 prompt 或 source 的 {len(rows) - len(ok)} 个，解析失败 {len(bad)} 个；'
          f'模式 {dict(Counter(r.get("mode") for r in ok).most_common(4))}；时长 {dict(Counter(r.get("duration") for r in ok).most_common(3))}')
    out = []
    for r in evenly(sorted(ok, key=lambda r: (str(r.get('category')), r['slug'])), limit):
        title = r['title'] if isinstance(r['title'], str) else r['title'].get('en', r['slug'])
        zh = r['title'].get('zh') if isinstance(r['title'], dict) else ''
        out.append(row(tier='github', source_name='BeatAPI H3 词库', id='beatapi-' + r['slug'],
                       title=title + (f'（{zh}）' if zh else ''),
                       url=f'https://github.com/{REPO_BEAT}/blob/{branch}/prompts/{r["_file"]}',
                       trigger=f"{r.get('mode')} · {r.get('duration')} · {r.get('aspectRatio')}", prompt=r['prompt'],
                       has_output='yes' if r.get('video') else 'no', output_url=r.get('video'),
                       x_post=r['source'].get('url'), prompt_source=r.get('promptSourceUrls'),
                       notes=f"分类 {r.get('category')}；出处在{'原帖' if r.get('promptVisibility') == 'same-post' else '作者回复'}；"
                             f"要素 {', '.join(r.get('ingredients', []))}；outputStatus={r.get('outputStatus')}（仓库自述）"))
    write('h3-beatapi-sample.jsonl', out)


# ---------- atlascloud：官方展示柜的搬运 ----------
def atlascloud(limit):
    branch = gh_json(REPO_ATLAS)['default_branch']
    data = json.loads(gh_raw(REPO_ATLAS, 'data/prompts.json'))
    off = [r for r in data if r.get('source_platform') == 'official']
    print(f'{REPO_ATLAS}：共 {len(data)} 条，标注 official 的 {len(off)} 条；分类 {dict(Counter(r.get("category") for r in data).most_common(6))}')
    out = []
    for r in evenly(off, limit):
        out.append(row(tier='gallery', source_name='AtlasCloudAI H3 词库（标注 official）', id='atlas-' + r['id'],
                       title=r['title'], url=r.get('source_link') or f'https://github.com/{REPO_ATLAS}/blob/{branch}/data/prompts.json',
                       trigger=f"{len(r.get('reference_images') or [])} 张参考图 · {len(r.get('reference_videos') or [])} 段参考视频",
                       prompt=r['prompt'], has_output='yes' if r.get('video_url') else 'no', output_url=r.get('video_url'),
                       notes=f"作者 {r.get('author_name')}；分类 {r.get('category')}；source_platform=official（仓库自述）"))
    write('h3-atlascloud-sample.jsonl', out)


# ---------- maxvideoai：带渲染参数的案例站 ----------
def flatten(seg):
    t = re.sub(r'<script.*?</script>|<svg.*?</svg>', ' ', seg, flags=re.S)
    t = re.sub(r'<(br|/p|/div|/li|/h[1-6]|/pre|/tr|/dt|/dd|/span|/button|/summary)[^>]*>', '\n', t)
    return [re.sub(r'\s+', ' ', l).strip() for l in html.unescape(re.sub(r'<[^>]+>', ' ', t)).split('\n')]


def parse_mva(s, uid):
    og = dict(re.findall(r'<meta property="(og:[a-z:]+)" content="([^"]*)"', html.unescape(s)))
    k = s.rfind('<h2', 0, s.find('id="example-reader-prompt-title"'))     # 从 <h2 起切，否则第一行会带上标签尾巴
    lines = [l for l in flatten(s[k:k + 20000]) if l]
    end = next((i for i, l in enumerate(lines) if l in ('Show full prompt', 'Share')), len(lines))
    body = [l for l in lines[:end] if not l.startswith('Original prompt') and l != 'Copy prompt']
    text = re.sub(r'\s+', ' ', ' '.join(flatten(s)))                     # 拼接后有空行留下的双空格，先压掉再匹配
    st = re.search(r'Engine (.+?) Mode (.+?) Duration (\d+)s Aspect ratio (\S+) Resolution (\S+)(?: Audio (\S+))?', text)
    video = re.search(r'<video src="([^"]+)"', s)
    if not st or not body:
        raise RuntimeError(f'{uid} 没解析出参数或 prompt')
    engine, mode, dur, aspect, res, audio = st.groups()
    price = re.search(r'\$[\d.]+ \d+ s · \S+ · \S+ · (?:Audio on|No audio)', text)
    return row(tier='gallery', source_name='MaxVideoAI 案例库', id='maxvideoai-' + uid,
               title=re.sub(r' — MaxVideoAI$', '', og.get('og:title', uid)).split('example: ')[-1],
               url=f'{MVA}/video/{uid}', engine=engine, trigger=f'{mode} · {dur}s · {aspect} · {res}',
               prompt=' '.join(body), has_output='yes' if video else 'no',
               output_url=html.unescape(video.group(1)) if video else None,
               notes=f"原始渲染参数 Engine={engine}，Audio={audio or '未标注'}；报价 {price.group(0) if price else '未标注'}（站点自测，非官方）",
               verified_by='fetched-page')


def maxvideoai(pages):
    tmp = tempfile.mkdtemp(prefix='maxvideoai-')
    uids, failed = [], []
    try:
        for p in range(1, pages + 1):
            s = curl(f'{MVA}/examples/hailuo?page={p}', os.path.join(tmp, f'list-{p}.html'))
            for u in re.findall(r'href="/video/([0-9a-f-]{36})"', s):
                if u not in uids:
                    uids.append(u)

        def one(u):
            try:
                return parse_mva(curl(f'{MVA}/video/{u}', os.path.join(tmp, u + '.html')), u)
            except (RuntimeError, OSError) as e:
                failed.append(str(e)[:80])
                return None
        with ThreadPoolExecutor(4) as ex:
            rows = [r for r in ex.map(one, uids) if r]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    write('h3-maxvideoai-examples.jsonl', rows)
    print(f'  列表页 {pages} 页共 {len(uids)} 条，解析失败 {len(failed)} 条' + (f'：{failed[:3]}' if failed else ''))


def main():
    ap = argparse.ArgumentParser(description='取 MiniMax H3 的 prompt 与成片')
    ap.add_argument('source', choices=['official', 'skills', 'beatapi', 'atlascloud', 'maxvideoai', 'all'])
    ap.add_argument('n', nargs='?', type=int, help='抽样条数（maxvideoai 是列表页数）')
    a = ap.parse_args()
    if a.source in ('official', 'all'):
        official(None)
    if a.source in ('skills', 'all'):
        skills(None)
    if a.source in ('beatapi', 'all'):
        beatapi(a.n or int(os.environ.get('LIMIT', 40)))
    if a.source in ('atlascloud', 'all'):
        atlascloud(a.n or int(os.environ.get('LIMIT', 40)))
    if a.source in ('maxvideoai', 'all'):
        maxvideoai(a.n or int(os.environ.get('PAGES', 2)))


if __name__ == '__main__':
    main()
