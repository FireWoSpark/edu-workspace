#!/usr/bin/env python3
# model_file_sizes.py —— 列出 ModelScope 上一个模型仓库里大于 50 MB 的文件，按大小从大到小
#
# 用法（从标准输入读 ModelScope 的文件列表 JSON）：
#   curl -s 'https://www.modelscope.cn/api/v1/models/ORG/MODEL/repo/files?Revision=master&Recursive=true' \
#     | python3 -I helpers/model_file_sizes.py
#
# 为什么用 ModelScope：21 文档那轮 Hugging Face 连不上；MiniCPM5、VoxCPM2 在 ModelScope 有仓库，文件列表接口不用登录。
#   接口里的 Size 是字节数，这里换算成 GB（10^9）打印，和文档里的写法一致。
# 为什么设 50 MB 的门槛：仓库里还有说明、配置、分词器，筛掉以后剩下的就是权重文件，
#   一眼能看出"有哪几档量化、各多大"。要看全部文件就把 50_000_000 改成 0。
# 安全：读的是下载来的数据，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys,json
d=json.load(sys.stdin)
files=(d.get("Data") or {}).get("Files") or []
rows=[(f.get("Path"),f.get("Size")) for f in files if f.get("Type")=="blob"]
for p,s in sorted(rows,key=lambda x:-(x[1] or 0)):
    if s and s>50_000_000: print("  %-62s %8.2f GB"%(p,s/1e9))
