#!/usr/bin/env python3
# check_doc_numbers.py —— 文档表格里引用的仓库数字，逐个对 02_verify_repos.sh 的复核结果（30 一轮写的）
#
# 用法：
#   python3 -I helpers/check_doc_numbers.py 文档.md 复核结果.txt [更多复核结果.txt…]
#   打印：对上的仓库数、不一致的格子（仓名、列名、文档里写的、复核结果里的）、文档里出现但复核文件里没有的仓库
#   退出码：有不一致或有没有复核过的仓库时为 1，可以接在写文档的命令后面当自检
#
# 对哪些列：只看列名能认出来的——Stars 开头、forks 开头、含"推送"、含"建仓"、含"许可"。别的列不碰。
# 怎么认仓名：一行里所有 github.com/ owner/repo 链接；仓名不分大小写。
# 怎么算对上：
#   星数、fork 数：只看格子开头的数，要和复核结果里的数（加千分位）一样
#   推送日期：完全一样；建仓：写年月或整日期都行
#   许可证：复核结果里是 none 时，格子写"无"或"none"都算；其余要以前缀对上，
#     因为格子里常在许可证后面加注（例如"无（README 徽章：代码 Apache-2.0…）"）
# 为什么要有这一步：文档是照着复核结果手抄的，星数、日期抄错一位，自检（06）查不出来；
#   29、30 两轮都是写完正文后再用一段临时脚本对一遍，30 那轮临时脚本自己还错过两次
#   （仓名大小写没统一；把"无"和"none"当成了不一致），所以整理成这个文件。
# 复核结果文件的行格式（02_verify_repos.sh 的输出）：
#   星数 fork数 比例 仓名 push 日期 created 日期 归档标记 许可证 描述…
# 注意：输入都是自己采集和写出来的文本，只用正则读；照例带 -I 运行。
import sys, re

def load_verify(fns):
    v = {}
    for fn in fns:
        for l in open(fn, encoding='utf-8'):
            m = re.match(r'\s*(\d+)\s+(\d+)\s+([\d.]+)\s+(\S+)\s+push\s+(\S+)\s+created\s+(\S+)\s+(\S+)\s+(\S+)', l)
            if m:
                v[m.group(4).lower()] = dict(stars=int(m.group(1)), forks=int(m.group(2)), push=m.group(5),
                                            created=m.group(6), lic=m.group(8))
    return v

def expected(col, d):
    if col.startswith('Stars'):
        return f"{d['stars']:,}"
    if col.lower().startswith('forks'):
        return f"{d['forks']:,}"
    if '推送' in col:
        return d['push']
    if '建仓' in col:
        return (d['created'], d['created'][:7])   # 29 写整日期，30 只写年月，两种都认
    if '许可' in col:
        return '无' if d['lic'] == 'none' else d['lic']
    return None

def same(col, cell, exp):
    cell = cell.replace('**', '').strip()
    if col.startswith(('Stars', 'forks')) or col.lower().startswith('forks'):
        m = re.match(r'[\d,]+', cell)
        return bool(m) and m.group(0) == exp
    if '建仓' in col:
        return cell in exp
    if '许可' in col:
        return cell == exp or cell.startswith(exp + '（') or (exp == '无' and cell.startswith('none'))
    return cell == exp

def main(argv):
    if len(argv) < 3:
        sys.exit("用法：check_doc_numbers.py 文档.md 复核结果.txt [更多复核结果.txt…]")
    v = load_verify(argv[2:])
    hdr = None; seen = set(); probs = []; unv = set()
    for ln in open(argv[1], encoding='utf-8').read().split('\n'):
        if not ln.startswith('|'):
            hdr = None
            continue
        cells = [c.strip() for c in ln.strip().strip('|').replace('\\|', '\x01').split('|')]   # 单元格里转义的竖线不算分列
        if set(''.join(cells)) <= set('-: '):        # 表头下的分隔行
            continue
        if hdr is None:
            hdr = cells
            continue
        row = dict(zip(hdr, cells))
        for r in re.findall(r'https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)', ln):
            r = r.rstrip('.').lower()
            if r not in v:
                unv.add(r)
                continue
            seen.add(r)
            for col, cell in row.items():
                exp = expected(col, v[r])
                if exp is not None and not same(col, cell, exp):
                    probs.append((r, col, cell, exp))
    print(f'对上 {len(seen)} 个仓库，不一致 {len(probs)} 格，文档里有但没有复核结果的仓库 {len(unv)} 个')
    for r, col, cell, exp in probs:
        exp = ' 或 '.join(exp) if isinstance(exp, tuple) else exp   # 建仓：整日期 或 年月
        print(f'  不一致  {r}  列"{col}"  文档里：{cell[:60]}  复核结果：{exp}')
    for r in sorted(unv):
        print(f'  没有复核结果  {r}')
    return 1 if (probs or unv) else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
