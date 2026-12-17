---
id: "exp/triage-hardening"
type: "experiment"
title: "宽采后置去重、分层预筛与语义粗分加固实验"
status: "adopted"
date: "2026-12-04"
updated: "2026-12-04"
tags: []
topics: ["lead-ranking"]
summary: "2026-12-04 09:57（悉尼）首次在无人值守心跳中以新宽采 + triage-leads.ps1 产出线上 runs/2026-12-04/tria…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 2026-12-04 09:57（悉尼）首次在无人值守心跳中以新宽采 + triage-leads.ps1 产出线上 runs/2026-12-04/triaged.json，暴露出 5 处可复现退化（方案见 PROTOCOL.md）：
- 1. 大块粗分掉块与长尾超时：ChunkSize=80 / agy 22 KB 提示上限导致每批 60–66 条，Chunk 3 + Chunk 4 共 123 条（30.75%）两轮原块重试均失败，validCount=277/400，粗分用时 925 秒（15 分 25 秒）。 2. rule-fallback 涨分反超 LLM：New-RuleRow 将 RuleScore=4 映射到 TriageScore=4（Tier 1）…

## 当前决定

采用。11 月 27 日盲评胜 last30days（18 对 10，rank-signal）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回 2/14 - 9/14，48h 盲评 15 对 10（开放发现记录）。同日下午与 Claude 两轮通审协作完成加固（lead-key 共用空预发布/热度解析、摘要 Project 提取保留讨论键别名、子路径与多仓防误合、分层抽样 + H…

## 原始材料

- [RESULT.md](RESULT.md)
