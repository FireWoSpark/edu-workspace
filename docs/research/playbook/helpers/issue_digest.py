#!/usr/bin/env python3
# issue_digest.py —— 把一个 GitHub issue 压成摘要：状态、标题、日期、评论数，正文开头，前几条评论
#
# 用法（从标准输入读 GraphQL 返回的 issue 节点）：
#   gh api graphql -F owner=OWNER -F name=REPO -F n=152 -f query='
#     query($owner:String!, $name:String!, $n:Int!) { repository(owner:$owner, name:$name) {
#       issue(number:$n) { number state title createdAt body
#         comments(first: 30) { nodes { author { login } body } } } } }' \
#     --jq '.data.repository.issue | .comments |= .nodes' | python3 -I helpers/issue_digest.py 152 600 300 6
# 参数：issue 号（只用来打标题）、正文取几个字符、每条评论取几个字符、最多几条评论。
#
# 为什么用 GraphQL 而不是 REST：REST 的 issue 接口只给评论数，评论要另外请求；GraphQL 一次把正文和评论一起取回。
# 坑：GraphQL 返回的 comments 是 {nodes: [...], pageInfo: ...} 这样的外壳，脚本要的是数组，所以 --jq 里要先把
#   .comments 换成 .comments.nodes。少了这一步，打出的"评论数"是外壳里键的个数（1 或 2），不是评论条数——
#   整理进 playbook 时漏写了这一步，重跑才发现。引用评论数时，另外用 REST 接口的 .comments 字段核一遍。
#   21 文档那轮要读十来个 issue（内网部署、Ollama 空响应、本地语音合成超时），每次只看开头几百个字符，
#   就够判断"它说的是不是这件事"，值得读的再读全文。
# 注意：comments(first: 30) 最多取 30 条，评论更多的 issue，这里打出的评论数只是下限。
# 安全：读的是下载来的数据，必须用 python3 -I 运行（不从当前目录和 PYTHONPATH 加载模块）。
import sys,json
n=sys.argv[1]; blen=int(sys.argv[2]); clen=int(sys.argv[3]); maxc=int(sys.argv[4])
d=json.load(sys.stdin)
body=(d.get("body") or "").replace("\r","")
print("#%s [%s] %s  (%s, 评论 %d)"%(n,d.get("state"),(d.get("title") or "")[:90],(d.get("createdAt") or "")[:10],len(d.get("comments") or [])))
print("正文:", " ".join(body.split())[:blen])
for c in (d.get("comments") or [])[:maxc]:
    t=" ".join((c.get("body") or "").replace("\r","").split())
    print("  - %s: %s"%(c.get("author",{}).get("login") if isinstance(c.get("author"),dict) else c.get("author"), t[:clen]))
