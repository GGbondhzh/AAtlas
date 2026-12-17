---
id: "topic/x-data-source"
type: "topic"
title: "怎么拿到 X（推特）上的 AI 动态"
status: "active"
date: "2026-12-06"
updated: "2026-12-14"
tags: ["x", "source"]
topics: []
summary: "免登录直读 X 已基本走不通；现在靠 AIHOT 转手，xfeed/X榜单手动看，官方 X API 待用户决定"
raw: []
by: "claude-opus"
---

## 现状（2026-12-14）

- 每日采样里 X 内容只来自 [AIHOT](../sources/aihot.md)（RSS，覆盖 X 帖子和官方博客）。
- [xfeed、X榜单](../sources/xfeed.md) 盲评分数最高，但程序访问被 Cloudflare 挡住，只作手动渠道。
- 免登录入口普查：nitter 410、xcancel 451、fxtwitter 时间线/搜索不可用，只剩按单条 status 取正文（[普查](../experiments/cn-x-sources-1211/CARD.md)）。
- [follow-builders 的 feed-x.json](../sources/follow-builders.md) 两次盲评都没过采用线（[重评](../experiments/follow-builders-1211/CARD.md)）。
- [HN 的 x.com 投稿入口](../sources/x-hn.md) 7 天只有 2 条，已降级。

## 待决定

2026-12-14 给过两条付费路线：官方 X API 按量（约 $0.005/条读取）或 xAI Grok API 的 X Search。推荐前者加每日上限，等用户同意和密钥。

## 相关

- [X 聚合站盲评](../experiments/x-sources-1206/CARD.md)
