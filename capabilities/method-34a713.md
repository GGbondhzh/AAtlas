---
id: "cap/method-34a713"
type: "capability"
title: "公开动态采样 + 分片合并排序 + 语义批量粗分"
status: "adopted"
date: "2026-11-24"
updated: "2026-12-06"
tags: ["method"]
topics: []
summary: "采用。11 月 27 日盲评胜 last30days（18 对 10，rank-signal）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回…"
reopen: "滚动观察 3 天真实日报 calls[].sec、poolBeforeCap 与 crossSourceEntities 演化，或额度策略变动时复评。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用。11 月 27 日盲评胜 last30days（18 对 10，rank-signal）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回 2/14 - 9/14，48h 盲评 15 对 10（开放发现记录）。同日下午与 Claude 两轮通审协作完成加固（lead-key 共用空预发布/热度解析、摘要 Project 提取保留讨论键别名、子路径与多仓防误合、分层抽样 + HasSubstance、回退封顶 3 分、Tier 1/2 同仓单席、35 条分块 + DFS 二分 + 动态预算与熔断）：同模型 agy 实跑 400/400 覆盖（491.7s 对旧版 925s / 277/400），Claude 独立盲评 13/24 - 16/24（2 分 3-5，0 分 2-1，粗分加固记录）。

## 依据

采用。11 月 27 日盲评胜 last30days（18 对 10，[rank-signal](../experiments/rank-signal/RESULT.md)）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回 2/14 -> 9/14，48h 盲评 15 对 10（[开放发现记录](../experiments/open-discovery/RESULT.md)）。同日下午与 Claude 两轮通审协作完成加固（`lead-key` 共用空预发布/热度解析、摘要 `Project` 提取保留讨论键别名、子路径与多仓防误合、分层抽样 + `HasSubstance`、回退封顶 3 分、Tier 1/2 同仓单席、35 条分块 + DFS 二分 + 动态预算与熔断）：同模型 `agy` 实跑 `400/400` 覆盖（491.7s 对旧版 925s / `277/400`），Claude 独立盲评 **13/24 -> 16/24**（2 分 3->5，0 分 2->1，[粗分加固记录](../experiments/triage-hardening/RESULT.md)）。

## 何时重审

滚动观察 3 天真实日报 calls[].sec、poolBeforeCap 与 crossSourceEntities 演化，或额度策略变动时复评。

来源：[CATALOG 原表](_legacy/CATALOG.md)
