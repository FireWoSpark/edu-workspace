# data/topic-feeds：23 文档的信息源实测

调研日 2026-12-20。用 [playbook](../../playbook/README.md) 里的 `09_check_feeds.sh` 和 `10_check_pages.sh` 各跑一遍，输入和原始输出都在这里，没有改动。过一段时间重跑同样的输入，和这里的结果对比，就知道哪些源改版了、停了、变慢了。

| 文件 | 是什么 | 行数 |
|---|---|---|
| [feeds-candidates.txt](./feeds-candidates.txt) | 116 个订阅与接口网址，每行"编号 网址" | 116 |
| [feed-tests.tsv](./feed-tests.tsv) | `09` 的输出：编号、HTTP 状态码、格式、条数、最近一条距今天数、AI×教育命中、仅教育命中、标题 | 116 |
| [pages-candidates.txt](./pages-candidates.txt) | 35 个网页网址，每行"编号 网址" | 35 |
| [page-tests.tsv](./page-tests.tsv) | `10` 的输出：编号、HTTP 状态码、页面最新日期、AI×教育链接数、仅教育链接数、页面声明的订阅地址、标题 | 35 |
| [feeds-retest-proxy.txt](./feeds-retest-proxy.txt) | 当天晚上带代理重测：第一轮没取到的 60 个订阅与接口，重测后的输出（列同 `feed-tests.tsv`） | 60 |
| [pages-retest-proxy.txt](./pages-retest-proxy.txt) | 第一轮没取到的 7 个网页，带代理重测后的输出（列同 `page-tests.tsv`） | 7 |

## 带代理的重测（同一天晚上）

第一轮实测时 curl 没有走系统代理，海外的站点是直连的。后来发现这台机器的系统代理开着（`127.0.0.1:4780`），但命令行工具不会自动用它，就把第一轮没取到的 67 个带代理重测了一遍。原始输出是上面两个文件。

结果：能当订阅用的只多了 eSchool News 一个（200 条，最近一条 2 天前）；RSSHub 主站从连接失败变成 403 人机验证；EdWeek、EdTech Review、EEF、OECD 仍然 403；Hugging Face、Brookings、DeepMind 能打开了，但试的地址返回的是网页，不是订阅。直连成功的那些源没有带代理重测。

输入是第一轮结果里状态码不是 200 的那几行，从候选清单里对回网址：

```bash
cd docs/research/data/topic-feeds
awk 'NR==FNR { if ($0 !~ /^[[:space:]]*(#|$)/) map[$1]=$2; next } FNR>1 && $2 != 200 && ($1 in map) { print $1 " " map[$1] }' feeds-candidates.txt feed-tests.tsv > /tmp/feeds-fail.txt
cd ../../playbook
https_proxy=http://127.0.0.1:4780 http_proxy=http://127.0.0.1:4780 JOBS=8 ./09_check_feeds.sh -f /tmp/feeds-fail.txt
```

网页那一半同理，把 `feeds-candidates.txt`、`feed-tests.tsv` 换成 `pages-candidates.txt`、`page-tests.tsv`，脚本换成 `10`。代理端口用 `scutil --proxy` 看，每台机器不一样。

## 重跑

两个脚本的标准输出是"竖线加空格"分隔的，先转成制表符再比较。

```bash
cd docs/research/playbook
TO_TSV="NF>=8 && \$1 !~ /^ / {print \$1\"\t\"\$2\"\t\"\$3\"\t\"\$4\"\t\"\$5\"\t\"\$6\"\t\"\$7}"
JOBS=8 ./09_check_feeds.sh -f ../data/topic-feeds/feeds-candidates.txt | awk -F' \\| ' "$TO_TSV" | sort > /tmp/feeds-new.tsv
diff <(tail -n +2 ../data/topic-feeds/feed-tests.tsv | cut -f1-7 | sort) /tmp/feeds-new.tsv
```

网页那一半同理：`10` 的输出是 7 列，比较时去掉标题行、取前 6 列（最后一列是标题，改版后最容易变，不参与比较）。

## 怎么读

- "距今天数"是抓取当天算的，重跑时数值会变；超过 60 说明这个源不更新了，"-" 说明订阅里没有日期（Elsevier）或者解析不出日期。
- 同一个编号可能出现两次、指向不同的网址（例如 k12dive 有 `/feed/` 和 `/feeds/news/` 两个猜测），保留两次是为了记录"哪个猜对了"。
- 主题命中只是粗筛。"AI×教育"是标题加摘要里同时有 AI 词和教育词的条数，词表在两个脚本的开头。
- HTTP 000 是连接失败或超时，不等于网站不存在；403 多半是反爬，浏览器里一般能打开。
