#!/usr/bin/env python3
# 03_fetch_claude.py —— 取 Claude 的官方 prompt 库与社区作品画廊
#
# 用法：
#   python3 -I 03_fetch_claude.py library [page.html]   Claude Code 官方 Prompt Library 的全部条目（现抓，或解析已下载的页面）
#   python3 -I 03_fetch_claude.py gallery                Made with Claude 画廊：首页 + 11 个分类页
#   python3 -I 03_fetch_claude.py simon                  Simon Willison 工具集的公开索引 tools.json
#   python3 -I 03_fetch_claude.py all
#   OUT=目录 python3 -I 03_fetch_claude.py all
#
# 输出：每个子命令写一个 JSONL 到 OUT（默认 ../data/prompt-collection），并打印一行统计。
# 为什么要自己解析官方库：这些 prompt 不在 markdown 正文里——正文只有"六大模式"——而是内嵌在页面组件的数据里：
#   const RAW=[...] 是条目骨架，const text={...} 是标题和 "Why this works"，const SOURCES={...} 是每条的出处。
#   通用网页抓取工具只拿得到模式说明，拿不到具体 prompt。
# 画廊的局限：Made with Claude 不公开 prompt、没有浏览量和日期，页脚链的 GitHub 仓库已 404——只能当"长什么样"的参考，排不出"热门"。
# 坑：官方库那段 JS 嵌在页面脚本的字符串里，所有双引号都被转义成 \"（键名、next 字段都是），不先还原就取不到标题和出处。
# 卫生：下载的网页是不可信数据，只做文本解析，不执行其中任何内容；运行时用 python3 -I（隔离模式）。
import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import date
from urllib.parse import unquote

PAGE = 'https://code.claude.com/docs/en/prompt-library'
GALLERY = 'https://madewithclaude.com'
CATS = ['tools', 'design', 'data', 'graphics', 'education', 'programming', 'creative', 'web-design', 'game', 'applications', 'entertainment']
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
OUT = os.environ.get('OUT', '../data/prompt-collection')
TODAY = str(date.today())
ORIGIN_LABEL = {
    'workflows': 'Common workflows', 'teams': 'How Anthropic teams use Claude Code',
    'legal': 'How Anthropic uses Claude in Legal', 'cybersecurity': 'How Anthropic uses Claude in Cybersecurity',
    'best-practices': 'Best practices', 'ebook': 'Scaling agentic coding guide',
}


def curl(url):
    """抓一个页面，返回正文；失败（状态码不是 200）时抛错。偶发连接失败（000）重试一次。"""
    for _ in range(2):
        r = subprocess.run(['curl', '-sL', '-m', '60', '-A', UA, url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8', 'ignore')
    raise RuntimeError(f'抓取失败：{url}')


def write(name, rows):
    path = os.path.join(OUT, name)
    os.makedirs(OUT, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(f'{name}：写出 {len(rows)} 条')


def row(**kw):
    base = {'model': 'claude', 'tier': 'official', 'kind': 'prompt', 'source_name': 'Claude Code 官方 Prompt Library', 'url': PAGE,
            'id': '', 'title': '', 'trigger': '', 'prompt': '', 'slots': None, 'has_output': 'no', 'output_url': None,
            'popularity': None, 'notes': '', 'verified_by': 'fetched-page', 'fetched_at': TODAY}
    base.update(kw)
    return base


# ---------- library：官方 Prompt Library ----------
def read_backtick(s, i):
    r"""读一段 JS 字符串。delim 是反引号或双引号；只还原 \" \\ \` 三种转义，其余原样保留。"""
    delim = s[i - 1]
    out, n = [], len(s)
    while i < n:
        c = s[i]
        if c == '\\' and i + 1 < n and s[i + 1] in ('"', '\\', '`'):
            out.append(s[i + 1]); i += 2; continue
        if c == delim:
            return ''.join(out), i + 1
        out.append(c); i += 1
    raise ValueError('字符串没有收尾')


def parse_js(s, i):
    """解析页面里那一段 JS 字面量：只有对象、数组、字符串、数字、true/false/null/undefined。"""
    while s[i] in ' \n\r\t':
        i += 1
    c = s[i]
    if c in '`"':
        return read_backtick(s, i + 1)
    if c == '[':
        i, arr = i + 1, []
        while True:
            while s[i] in ' \n\r\t':
                i += 1
            if s[i] == ']':
                return arr, i + 1
            v, i = parse_js(s, i)
            arr.append(v)
            while s[i] in ' \n\r\t':
                i += 1
            i += (s[i] == ',')
    if c == '{':
        i, obj = i + 1, {}
        while True:
            while s[i] in ' \n\r\t':
                i += 1
            if s[i] == '}':
                return obj, i + 1
            if s[i] in '`"':
                key, i = read_backtick(s, i + 1)
            else:
                j = s.index(':', i)
                key, i = s[i:j], j
            v, i = parse_js(s, i + 1)
            obj[key] = v
            while s[i] in ' \n\r\t':
                i += 1
            i += (s[i] == ',')
    j = i
    while s[j] not in ',}]':
        j += 1
    tok = s[i:j].strip()
    if tok in ('true', 'false', 'null'):
        return {'true': True, 'false': False, 'null': None}[tok], j
    if re.fullmatch(r'-?\d+(\.\d+)?', tok):
        return float(tok) if '.' in tok else int(tok), j
    return '' if tok == 'undefined' else tok, j


def block(s, head):
    """从 head 之后开始解析一个 JS 字面量；head 不存在时给出明确的报错。"""
    k = s.find(head)
    if k < 0:
        raise SystemExit(f'页面里找不到 {head!r}——页面结构可能变了，请打开 {PAGE} 人工确认')
    return parse_js(s, k + len(head))[0]


def library(saved):
    s = curl(PAGE) if not saved else open(saved, encoding='utf-8', errors='ignore').read()
    s = s.replace('\\"', '"')                      # 这段代码嵌在页面脚本的字符串里，双引号都被转义成 \"，先还原
    raw, meta, sources = block(s, 'const RAW=useMemo(()=>'), block(s, 'const text='), block(s, 'const SOURCES=useMemo(()=>(')
    paste_cn = {'mockup': '设计稿', 'design': '设计图', 'screenshot': '控制台截图', 'plan': 'Terraform 计划输出', 'error': '报错', 'csv': 'CSV'}
    rows = []
    for p in raw:
        t = meta.get(p['id'], {})
        origin = p.get('src')
        rows.append(row(
            id=p['id'], title=t.get('title', p['id']), phase=p.get('sdlc'), category=p.get('cat'), roles=p.get('roles', []),
            start_here=p.get('startN'), trigger=('粘贴' + paste_cn.get(p.get('paste'), p.get('paste')) + '后发送') if p.get('paste') else '直接发送',
            prompt=t.get('prompt', p.get('prompt')), slots=t.get('slots', p.get('slots')), needs=p.get('needs'),
            why=t.get('teaches'), next=t.get('next'), origin=ORIGIN_LABEL.get(origin, origin),
            origin_url=('https://code.claude.com/docs' + sources[origin]) if str(sources.get(origin, '')).startswith('/') else sources.get(origin)))
    write('claude-code-prompt-library.jsonl', rows)
    bad = [r['id'] for r in rows if not r['title'] or not r['prompt'] or not r['why']]
    print(f'  "先试这五条" {sum(1 for r in rows if r["start_here"])} 条；带槽位 {sum(1 for r in rows if r["slots"])} 条'
          + (f'；缺标题、prompt 或 why：{bad}' if bad else ''))


# ---------- gallery：Made with Claude ----------
def gallery():
    rows, failed = {}, []
    pages = [GALLERY + '/'] + [f'{GALLERY}/artifacts/{c}' for c in CATS]
    for u in pages:
        try:
            s = curl(u)
        except RuntimeError as e:
            failed.append(u)
            continue
        for href, title, desc in re.findall(r'<h3[^>]*><a href="(/artifact/[^"]+)"[^>]*>(.*?)</a></h3><p[^>]*>(.*?)</p>', s, re.S):
            rows.setdefault(href, row(tier='gallery', kind='work', source_name='Made with Claude 画廊', id='mwc-' + href.rsplit('/', 1)[-1],
                                      title=html.unescape(re.sub(r'<[^>]+>', '', title)).strip(), url=GALLERY + href,
                                      trigger='单文件交互式 Artifact（可 Remix）', prompt=None, has_output='yes', output_url=GALLERY + href,
                                      notes=html.unescape(re.sub(r'<[^>]+>', '', desc)).strip()))
    write('claude-madewithclaude-gallery.jsonl', list(rows.values()))
    print(f'  首页 + {len(CATS)} 个分类页，打不开 {len(failed)} 个' + (f'：{failed}' if failed else '')
          + '；站点不公开 prompt、浏览量和日期')


# ---------- simon：Simon Willison 的工具集（几乎全由 Claude Artifacts 生成）----------
SIMON = 'https://tools.simonwillison.net'


def simon():
    data = json.loads(curl(SIMON + '/tools.json'))     # 页面是脚本渲染的，但索引是公开的 JSON：title / description / slug / created / updated
    rows, years = [], {}
    for t in data:
        y = str(t.get('created', ''))[:4]
        years[y] = years.get(y, 0) + 1
        rows.append(row(tier='gallery', kind='work', source_name="Simon Willison's Tools Collection", id='simonw-' + t['slug'],
                        title=t['title'], url=SIMON + t['url'], trigger='单文件 HTML 工具', prompt=None, has_output='yes',
                        output_url=SIMON + t['url'], notes=f"{str(t.get('description', '')).strip()}（创建 {y}，更新 {str(t.get('updated', ''))[:10]}）"))
    write('claude-simonw-tools.jsonl', rows)
    print('  按创建年份：' + '，'.join(f'{k} 年 {v} 个' for k, v in sorted(years.items())) + '；工具页不附当时的 prompt')


def main():
    ap = argparse.ArgumentParser(description='取 Claude 的官方 prompt 库与社区作品画廊')
    ap.add_argument('source', choices=['library', 'gallery', 'simon', 'all'])
    ap.add_argument('saved', nargs='?', help='library 用：已下载的页面；不给就现抓')
    a = ap.parse_args()
    if a.source in ('library', 'all'):
        library(a.saved)
    if a.source in ('gallery', 'all'):
        gallery()
    if a.source in ('simon', 'all'):
        simon()


if __name__ == '__main__':
    main()
