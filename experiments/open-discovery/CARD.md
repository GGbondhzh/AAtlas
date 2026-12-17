---
id: "exp/open-discovery"
type: "experiment"
title: "开放式 AI Agent 信息发现与「先宽收集、再语义评价」实验"
status: "adopted"
date: "2026-12-04"
updated: "2026-12-04"
tags: []
topics: ["lead-ranking"]
summary: "三家 CLI agent 先完全独立阅读代码、最近三天分片（2026-12-01 至 12-03）和历史实验记录，再交叉挑刺收敛： - 第一轮独立提案：pro…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 三家 CLI agent 先完全独立阅读代码、最近三天分片（2026-12-01 至 12-03）和历史实验记录，再交叉挑刺收敛： - 第一轮独立提案：proposal-agy.md · proposal-claude.md · proposal-codex.md - 第二轮交叉批评：critique-agy.md · critique-claude.md（Codex 第二轮因 chatgpt.com/backend-api/wham…
- 三方共同定位的五处根因： 1. 入口偏科：discover.ps1 硬编码 HNQuery、YouTubeQuery、Subreddit 偏向 Claude/Codex，无官方发布/工程博客 RSS，V2EX 只读 /go/create；heartbeat.ps1 每日沿用冻结的 runs/last-sample.json 兴趣词。 2. 采集过早截断且丢正文：Reddit 每版按赞取 Top 3 且不抓 selftext，与 red…

## 当前决定

采用。11 月 27 日盲评胜 last30days（18 对 10，rank-signal）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回 2/14 - 9/14，48h 盲评 15 对 10（开放发现记录）。同日下午与 Claude 两轮通审协作完成加固（lead-key 共用空预发布/热度解析、摘要 Project 提取保留讨论键别名、子路径与多仓防误合、分层抽样 + H…

## 原始材料

- [RESULT.md](RESULT.md)
