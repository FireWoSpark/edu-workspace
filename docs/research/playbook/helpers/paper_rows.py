#!/usr/bin/env python3
# paper_rows.py —— 把 14_paper_search.sh 的一份原始返回（OpenAlex 的 JSON 或 arXiv 搜索页的 HTML）拆成一行一篇
#
# 用法（由 14 调用，也可以单独用）：
#   python3 -I helpers/paper_rows.py 序号 组别 引擎 文件
#   打印：序号 组别 引擎 命中总数 被引数 年份 标题 来源 机构 标识 开放获取
#
# 为什么单独一个文件：OpenAlex 一条作品里有几十个字段，arXiv 的 HTML 一条结果有十几个标签，解析逻辑放在
#   shell 里既难读又容易把引号写错；12_repo_queries.sh 里只数个数的两行 Python 才留在脚本内。
# 怎么读：
#   没有命中时打一行标题为"（0 条命中）"的记录；读不了的返回打一行 ERR（标题里写原因）。两种都不中断整批。
#   被引数（cited_by_count）是 OpenAlex 当天的计数；arXiv 行没有这个数，写 "-"。
#   年份：OpenAlex 行是出版年；arXiv 行取日期串里最后一个四位数（有新版本时也是最初那一版的年份）。
#   机构取作者机构名去重后的前三个；来源取期刊或会议名；标识是 DOI（去掉前缀）或 arXiv 编号。
#   开放获取：True / False 是 OpenAlex 的 is_oa；arXiv 行都是 True。
# 注意：文件是下载来的文本，只用 json 和正则读，不执行里面的任何内容；运行时带 -I。
import sys, re, json

def one(s):
    return re.sub(r'\s+', ' ', s or '').strip()

def openalex(fn):
    d = json.load(open(fn, encoding='utf-8'))
    total = d.get('meta', {}).get('count', '?')
    rows = []
    for w in d.get('results', []):
        insts = []
        for a in w.get('authorships', []):
            for i in a.get('institutions', []):
                n = one(i.get('display_name'))
                if n and n not in insts:
                    insts.append(n)
        src = ((w.get('primary_location') or {}).get('source') or {}).get('display_name') or ''
        doi = (w.get('doi') or '').replace('https://doi.org/', '')
        rows.append([str(w.get('cited_by_count', '')), str(w.get('publication_year', '')), one(w.get('title')),
                     one(src), '; '.join(insts[:3]), doi or (w.get('id') or '').rsplit('/', 1)[-1],
                     str(bool((w.get('open_access') or {}).get('is_oa')))])
    return total, rows

def arxiv(fn):
    t = open(fn, encoding='utf-8', errors='replace').read()
    m = re.search(r'Showing \d+[–-]\d+ of ([\d,]+) results', t)
    total = m.group(1) if m else '?'
    rows = []
    for blk in re.split(r'<li class="arxiv-result">', t)[1:]:
        i = re.search(r'href="https://arxiv\.org/abs/([\d.]+)"', blk)
        ti = re.search(r'<p class="title is-5 mathjax">(.*?)</p>', blk, re.S)
        dt = re.search(r'<p class="is-size-7">(.*?)</p>', blk, re.S)
        date = one(re.sub(r'<[^>]+>', ' ', dt.group(1))) if dt else ''
        date = date.replace('Submitted', '').strip()
        # 年份取日期串里最后一个四位数。arXiv 的日期行是"25 November, 2026; originally announced November 2026."，
        # 以句号结尾，原先取末尾 4 个字符得到的是 "026."（30 一轮存档前发现，重新拆了一遍）
        ys = re.findall(r'\d{4}', date)
        rows.append(['-', ys[-1] if ys else '', one(re.sub(r'<[^>]+>', ' ', ti.group(1))) if ti else '', 'arXiv', '',
                     (i.group(1) + ' ' + date).strip() if i else '', 'True'])
    return total, rows

def main(argv):
    if len(argv) < 5:
        sys.exit("用法：paper_rows.py 序号 组别 引擎 文件")
    sid, grp, engine, fn = argv[1:5]
    try:
        total, rows = arxiv(fn) if engine == 'arxiv' else openalex(fn)
    except Exception as e:  # 文件没下全、是 429 的提示页等：报出来，不中断整批
        print(f'{sid}\t{grp}\t{engine}\tERR\t-\t-\t读不了这份返回：{type(e).__name__}: {str(e)[:80]}\t\t\t\t-')
        return
    if not rows:   # 接口正常、就是没有命中：也要打一行，否则和"读不了"分不清
        print('\t'.join([sid, grp, engine, str(total), '-', '-', '（0 条命中）', '', '', '', '-']))
        return
    for cited, year, title, src, inst, ident, oa in rows:
        print('\t'.join([sid, grp, engine, str(total), cited, year, title, src, inst, ident, oa]))

if __name__ == '__main__':
    main(sys.argv)
