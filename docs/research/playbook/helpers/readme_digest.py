#!/usr/bin/env python3
# readme_digest.py —— 一批 README 的摘要：开头几行、标题、按关键词计数；再按需打印命中的行（31 一轮写的）
#
# 用法（README 由 15_fetch_readmes.sh 抓到同一个目录，文件名是 owner_repo.md）：
#   python3 -I helpers/readme_digest.py summary <README目录> [--lines 4] [--heads 12] [--kw 名称=正则 …] 仓名 …
#       每个仓库打印一段：字节数、标题、正文前几行、各组关键词出现的次数、各级标题
#   python3 -I helpers/readme_digest.py lines <README目录> --pattern 正则 [--max 12] 仓名 …
#       只打印命中这个正则的行（先去掉图片、标签，链接只留文字），每个仓库最多 --max 行
#   --kw 的写法：名称=正则，可以写多个，正则里不能有分号。例：--kw 出题=出题|变式|命题 组卷=组卷|试卷
# 怎么读：
#   计数是正则在整个 README 里命中了几次，只用来快速分档，"出题 0"不等于没有这个功能（可能写在别的文档里）。
#   摘出来是为了决定读哪几份的全文，不能代替读全文；入榜前对关键的几份再跑 lines 或直接读。
# 为什么单独一个文件：29、30、31 三轮都是临时写脚本做这件事，每轮的文件名规则和清洗方式都不一样。
# 注意：README 是下载来的第三方文本，只用正则读，不执行里面的任何内容；照例带 -I 运行。
import sys, re, os

def clean(l):
    l = re.sub(r'<img[^>]*>', '', l)
    l = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', l)
    l = re.sub(r'\[!\[.*?\]\]\(.*?\)', '', l)
    l = re.sub(r'<[^>]+>', ' ', l)
    return re.sub(r'\s+', ' ', l).strip()

def load(d, repo):
    fn = os.path.join(d, repo.replace('/', '_') + '.md')
    if not os.path.exists(fn) or os.path.getsize(fn) < 40:
        return None
    return open(fn, encoding='utf-8', errors='replace').read()

def summary(d, repos, nlines, nheads, kws):
    for repo in repos:
        t = load(d, repo)
        if t is None:
            print(f'\n#### {repo}  [没有 README]'); continue
        lines = [clean(l) for l in t.split('\n')]
        lines = [l for l in lines if l and not re.fullmatch(r'[\|:\-—= ]+', l)]
        title = next((l.lstrip('# ').strip() for l in lines if l.startswith('#')), '')
        heads = [l.lstrip('# ').strip() for l in lines if re.match(r'^#{1,3} ', l)]
        print(f'\n#### {repo}  [{len(t.encode()):,} b]  {title[:90]}')
        body = [l for l in lines if not l.startswith('#')][:nlines]
        for l in body:
            print('   ·', l[:230])
        if kws:
            print('   计数:', '  '.join(f'{name} {len(re.findall(pat, t, re.I))}' for name, pat in kws))
        print('   标题:', ' | '.join(h[:28] for h in heads[1:nheads + 1]))

def lines_mode(d, repos, pattern, mx):
    rx = re.compile(pattern, re.I)
    for repo in repos:
        t = load(d, repo)
        if t is None:
            print(f'\n#### {repo}  [没有 README]'); continue
        print(f'\n#### {repo}')
        n = 0
        for l in t.split('\n'):
            c = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', clean(l))
            if len(c) > 3 and rx.search(c):
                print('  -', c[:260]); n += 1
                if n >= mx: break

def main(argv):
    if len(argv) < 3 or argv[1] not in ('summary', 'lines'):
        sys.exit("用法：readme_digest.py summary|lines <README目录> [选项] 仓名 …（详见文件开头）")
    mode, d = argv[1], argv[2]
    nlines, nheads, mx, pattern, kws, repos = 4, 12, 12, None, [], []
    it = iter(argv[3:])
    for a in it:
        if a == '--lines': nlines = int(next(it))
        elif a == '--heads': nheads = int(next(it))
        elif a == '--max': mx = int(next(it))
        elif a == '--pattern': pattern = next(it)
        elif a == '--kw':
            for item in next(it).split(';'):
                if '=' in item:
                    name, pat = item.split('=', 1); kws.append((name.strip(), pat.strip()))
        else: repos.append(a)
    if not repos:
        sys.exit("要给至少一个仓名")
    if mode == 'summary':
        summary(d, repos, nlines, nheads, kws)
    else:
        if not pattern:
            sys.exit("lines 模式要给 --pattern 正则")
        lines_mode(d, repos, pattern, mx)

if __name__ == '__main__':
    main(sys.argv)
