---
id: "topic/lead-ranking"
type: "topic"
title: "每天几百条线索怎么挑出 12 条"
status: "adopted"
date: "2026-11-27"
updated: "2026-12-06"
tags: ["triage", "ranking"]
topics: []
summary: "先宽采再语义粗分：merge-leads 启发式 Score 打底，triage-leads 用模型分批打分，取 top 12"
raw: []
by: "claude-opus"
---

## 现在的流程

1. discover 宽采各来源，merge-leads 去重并按启发式 Score 排序（[排序信号盲评](../experiments/rank-signal/CARD.md)：启发式胜过纯热度）。
2. triage-leads 把候选分批交给低档模型做语义粗分，日报取 `triaged.json` 的 `top`（[先宽收集再语义评价](../experiments/open-discovery/CARD.md)，[加固](../experiments/triage-hardening/CARD.md)）。
3. HN Broad 门槛 points≥10，跨厂商复评一致率 97%（[复评](../experiments/hnbroad-review-1206/CARD.md)）。

## 试过不改的

- Reddit 加权：不加（[记录](../experiments/reddit-weight/CARD.md)）。
- 同源上限：没有分差，不改（[记录](../experiments/source-cap/CARD.md)）。
