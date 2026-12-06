---
name: xinshu-scan
description: 为番茄新书扫榜选材，比较男女频新书榜、阅读榜、综合榜和首秀样本，核对多日题材热度。适用于开书调研、找对标作品和评估中长篇赛道。
---

# 番茄新书扫榜

## 取样

- 从[官网分类榜](https://fanqienovel.com/rank/1_1_262)核对榜名、截止日、上下榜条件和频道。未指定频道时查看男女频的新书榜和阅读榜。
- 用[综合榜逐书快照](https://xiaomomini.github.io/fanqie-rank-scout/data/api/latest.json)的 `boards[].rows` 找跨榜作品。先按作品 ID 去重，仍保留它出现过的榜。用[分类快照](https://xiaomomini.github.io/fanqie-rank-scout/data/latest.json)的 `scans[].rows` 比较同一榜型各分类的 `median_read`。短篇、衍生与长篇原创分开取样。
- 按要求的日期区间比较。默认最近七个已更新的自然日，列出实际截止日、有效天数和缺失日期。某天的榜单、分类或指标缺失时保留空值。分别记录样本日期、抓取时间，不以当天重复填充历史空档。
- 到[首秀样本](https://novelcatch.com/market)记录频道、观察窗口、该分类首秀作品数及首秀后在读中位数。它能补充一般新书的观察；头部前十中位数只反映当时上榜作品。两个样本各自比较，缺少首秀材料就说明证据仅覆盖榜单。
- 在候选分类选取能核实的作品，标注书名、作品页、字数、连载状态和读者打开第一章能得到的东西。优先选择与目标篇幅、开篇方式相近的作品。作品改名时按 ID 识别。

## 复核数据

进入本目录运行，无第三方依赖。`--scan` 展示各分类的有效条数。历史比较输出每个自然日的数值，缺失时附原因；还可用 `--directory` 从本地的 `YYYY-MM-DD.json` 重放同一批快照。

```bash
python fanqie_rank_scout.py --list
python fanqie_rank_scout.py -b male-new -c 都市高武 --json
python fanqie_rank_scout.py -b female-read --scan
python compare_history.py --board male-new --category 都市高武 --end 2026-12-05 --days 7
python -m unittest discover -s tests
```

四个榜型参数为 `male-new`、`male-read`、`female-new`、`female-read`。脚本依赖公开页面结构。遇到空结果先打开源页核实，再试[每日快照站](https://xiaomomini.github.io/fanqie-rank-scout/)，记录从哪个来源补齐。手工核对时记录每类实际可读条数，分类快照没有给出逐书条数时标为未披露。`ratio` 是在读人数与字数的比值，不能用作留存率。

## 交付给选题环节

给出一张可追溯的对照表，含频道／类别、榜型、统计窗口、样本数、指标与来源。给出两三种可行方向及一项反证。区分来源支持的分类需求和作者原创的具体设定。用户要定题时，将首选、次选、相似作品链接、样本局限及目标篇幅传给 `xinshu-idea`。

## 来源

分类榜解析器和解析测试来自 [xiaomomini/fanqie-rank-scout 固定版本](https://github.com/xiaomomini/fanqie-rank-scout/tree/57787110782bf5554cb819ec263809b67d081ce8)，保留 [MIT 许可](LICENSE) 与[原版入口](references/upstream-skill.md)。本仓库补充历史比较、缺失样本处理和首秀对照。
