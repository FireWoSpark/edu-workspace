#!/usr/bin/env python3
# text_head.py —— 任意长文本的"开头 N 行"：先报字节数和行数，再列标题，再输出去掉 HTML 的前 N 行
#
# 用法（从标准输入读文本；第一个参数是输出几行）：
#   curl -s URL | python3 -I helpers/text_head.py 40
#   ./03_read_readme.sh full OWNER/REPO | python3 -I helpers/text_head.py 40
#
# 为什么要先报字节数：模型只看得见工具返回的内容，返回越长越贵。先知道"全文多大、有几行、标题是什么"，
#   再决定读哪一段，比直接读整篇省得多。
# 安全：读的是下载来的文本，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys,re
n=int(sys.argv[1])
t=sys.stdin.read()
lines=t.splitlines()
print("bytes",len(t.encode()),"lines",len(lines))
hs=[l.strip() for l in lines if re.match(r"^#{1,4} ",l)]
print("HEADINGS(%d): "%len(hs)+" | ".join(h[:44] for h in hs[:30]))
body=[l.rstrip() for l in lines if l.strip()]
c=0
for l in body:
    if re.match(r"^\s*(</?[a-z]|!\[|\[!\[)",l,re.I): continue
    print("  ",re.sub(r"\s+"," ",l.strip())[:215]); c+=1
    if c>=n: break
