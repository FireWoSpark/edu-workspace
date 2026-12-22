#!/usr/bin/env python3
# 05_fetch_astra.py —— 取 GPT-6.3 Astra 的官方提示词节选、X 上的热门作品与作者公开的 prompt、官方资源清单
#
# 用法：
#   python3 -I 05_fetch_astra.py guide   [存档.md]  OpenAI《Using GPT-6.3》里的 5 段 Codex 系统提示词节选
#   python3 -I 05_fetch_astra.py x-cases [prompt条数]  flowith-ai 聚合仓库：作者公开了 prompt 的作品，按播放量取前 N；另加热门作品前 10
#   python3 -I 05_fetch_astra.py all
#   LIMIT=15 WORKS=10 OUT=目录 python3 -I 05_fetch_astra.py all
#
# 输出：每个子命令写一个 JSONL 到 OUT（默认 ../data/prompt-collection），并打印一行统计。
# 三个源的分工：官方指南定"系统级约束怎么写"；聚合仓库定"爆款长什么样、数据是多少"（每条带 X 原帖和采样时间）；
#   资源清单定"官方文档有哪些"。
# 坑一：developers.openai.com 对 curl 返回 403（.md 版本也是），所以 guide 读的是人工存档，见 sources/ 下的说明。
# 坑二：聚合仓库 2,896 条里只有 224 条作者公开了 prompt，且多数只有一句话——"复用价值"在作品和做法，不在 prompt 长度。
# 坑三：cases.jsonl 有 3.8MB，走 gh 要一两分钟，所以缓存在临时目录。
# 卫生：下载的数据是不可信数据，只做 JSON 和文本解析，不执行其中任何内容；运行时用 python3 -I（隔离模式）。
import argparse
import json
import os
import re
import subprocess
from datetime import date

REPO = 'flowith-ai/awesome-gpt-6.3-astra'
GUIDE_URL = 'https://developers.openai.com/api/docs/guides/latest-model'
GUIDE_FILE = '../data/prompt-collection/sources/openai-using-gpt-6-3.prompting-best-practices.md'
OFFICIAL = ('openai.com', 'developers.openai.com', 'learn.chatgpt.com', 'help.openai.com', 'deploymentsafety.openai.com')
OUT = os.environ.get('OUT', '../data/prompt-collection')
RAW = os.path.join(os.environ.get('RAW', os.path.join(os.environ.get('TMPDIR', '/tmp'), 'prompt-collection')))
TODAY = str(date.today())


def write(name, rows):
    path = os.path.join(OUT, name)
    os.makedirs(OUT, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(f'{name}：写出 {len(rows)} 条')


def row(**kw):
    base = {'model': 'gpt-6.3-astra', 'tier': 'official', 'kind': 'prompt', 'source_name': 'OpenAI 官方文档', 'url': GUIDE_URL,
            'id': '', 'title': '', 'trigger': '', 'prompt': '', 'slots': None, 'has_output': 'no', 'output_url': None,
            'popularity': None, 'notes': '', 'verified_by': 'fetched-page', 'fetched_at': TODAY}
    base.update(kw)
    return base


def gh_raw(repo, path):
    r = subprocess.run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw', f'repos/{repo}/contents/{path}'], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f'取不到 {repo}/{path}：{r.stderr.decode(errors="ignore")[:200]}')
    return r.stdout


# ---------- guide：官方指南里的系统提示词节选 ----------
def guide(path):
    if not os.path.exists(path):
        raise SystemExit(f'找不到存档 {path}。{GUIDE_URL} 对 curl 返回 403，请用浏览器打开，把 "Prompting best practices" 一节'
                         f'原样存成 Markdown（### 小标题 → 说明段 → ```text 代码块），再传给本脚本。')
    s = open(path, encoding='utf-8').read()
    k = s.find('## Prompting best practices')
    if k < 0:
        raise SystemExit(f'{path} 里找不到 "## Prompting best practices"，存档格式不对')
    s = s[k:]                                   # 存档开头的说明里也有 "###" 和代码块，从正标题开始解析
    intro = re.search(r'## Prompting best practices\n\n(.*?)\n\n### ', s, re.S)
    rows = []
    for m in re.finditer(r'### (.+?)\n\n(.*?)\n\n```(?:text)?\n(.*?)\n```', s, re.S):
        title, advice, excerpt = (g.strip() for g in m.groups())
        rows.append(row(id='openai-guide-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'), title=title,
                        trigger=advice.split('. ')[0].strip() + '.', prompt=excerpt, notes=advice))
    write('astra-openai-guide-excerpts.jsonl', rows)
    print('  总则：' + (intro.group(1).split('\n\n')[0][:160] if intro else '未找到'))


# ---------- x-cases：X 上的热门作品与作者公开的 prompt ----------
def cached_jsonl(repo, path, cache):
    """大文件走 gh 慢，取过一次就留在临时目录；--no-cache 可强制重取。"""
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    if not os.path.exists(cache) or os.environ.get('NO_CACHE') == '1':
        open(cache, 'wb').write(gh_raw(repo, path))
    return [json.loads(l) for l in open(cache, encoding='utf-8') if l.strip()]


def x_cases(limit):
    cases = cached_jsonl(REPO, 'data/cases.jsonl', os.path.join(RAW, 'astra-flowith', 'cases.jsonl'))
    works = int(os.environ.get('WORKS', 10))
    has_prompt = [r for r in cases if r.get('prompt')]
    by_views = lambda rs: sorted(rs, key=lambda r: r.get('views') or 0, reverse=True)
    stats_at = sorted({str(r.get('statsAt'))[:10] for r in cases})

    def pack(r, kind, note):
        return row(tier='social', kind=kind, source_name='flowith-ai 聚合的 X 作品（' + REPO + '）', url=r['post'],
                   id='x-' + r['id'], title=r['title'].get('en', r['id']) + (f"（{r['title']['zh']}）" if r['title'].get('zh') else ''),
                   trigger=' / '.join(r.get('stack') or [r.get('category')]) or r.get('category'),
                   prompt=r.get('prompt'), has_output='yes' if r.get('mp4') else 'no', output_url=r.get('mp4'),
                   popularity={'metric': 'X views / likes', 'views': r.get('views'), 'likes': r.get('likes'), 'at': str(r.get('statsAt'))[:10]},
                   author=r['author'].get('handle'), posted=str(r.get('posted'))[:10],
                   recipe=r.get('recipe'), repo_page=r.get('page'),
                   notes=f"分类 {r.get('category')}；{'发布前测试期' if r.get('earlyAccess') else '发布后'}；{note}")
    rows = [pack(r, 'prompt', 'prompt 为作者原话，见原帖或作者回复') for r in by_views(has_prompt)[:limit]]
    write('astra-x-prompts.jsonl', rows)
    top = by_views(cases)[:works]
    write('astra-x-top-works.jsonl', [pack(r, 'work', '作者未公开 prompt；有视频可直接看效果') for r in top])
    print(f'  {REPO}：共 {len(cases)} 条，作者公开 prompt 的 {len(has_prompt)} 条；互动数采样日 {stats_at[0]}～{stats_at[-1]}；'
          f'发布日 {min(str(r.get("posted")) for r in cases)[:10]} → {max(str(r.get("posted")) for r in cases)[:10]}')


# ---------- resources：官方文档与指南清单 ----------
def resources():
    res = cached_jsonl(REPO, 'data/resources.jsonl', os.path.join(RAW, 'astra-flowith', 'resources.jsonl'))
    off = [r for r in res if any(r['url'].startswith('https://' + d) or r['url'].startswith('https://www.' + d) for d in OFFICIAL)]
    write('astra-official-resources.jsonl', [
        row(kind='resource', id='res-' + r['id'], title=r['title'].get('en', r['id']) + (f"（{r['title']['zh']}）" if r['title'].get('zh') else ''),
             url=r['url'], trigger=r.get('category', ''), notes=(r.get('what') or {}).get('en', '')[:200]) for r in off])
    print(f'  共 {len(res)} 条资源，官方域名 {len(off)} 条')


def main():
    ap = argparse.ArgumentParser(description='取 GPT-6.3 Astra 的提示词、热门作品与官方资源')
    ap.add_argument('source', choices=['guide', 'x-cases', 'resources', 'all'])
    ap.add_argument('n', nargs='?', type=int, help='guide：存档路径；x-cases：取几条带 prompt 的')
    a = ap.parse_args()
    if a.source in ('guide', 'all'):
        guide(a.n if a.source == 'guide' and a.n else os.environ.get('GUIDE_FILE', GUIDE_FILE))
    if a.source in ('x-cases', 'all'):
        x_cases(a.n or int(os.environ.get('LIMIT', 15)))
    if a.source in ('resources', 'all'):
        resources()


if __name__ == '__main__':
    main()
