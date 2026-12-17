---
id: "exp/cn-x-sources-1211"
type: "experiment"
title: "X 与中文平台免登录入口普查"
status: "adopted"
date: "2026-12-11"
updated: "2026-12-11"
tags: []
topics: ["x-data-source", "chinese-platforms"]
summary: "抖音（搜索页弹验证码）、B 站（字幕要登录）、小红书（xhs-reader 要扫码登录）沿用之前的结论，见 NEXT「已知缺口」和 travel-planne…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 抖音（搜索页弹验证码）、B 站（字幕要登录）、小红书（xhs-reader 要扫码登录）沿用之前的结论，见 NEXT「已知缺口」和 travel-planner。

## 当前决定

12 月 11 日普查 X 与中文平台（记录）。掘金热榜接口免登录返回 JSON，接为 -Juejin（快照源，每天采一次）。linux.do 全站 RSS 对 pwsh 返回 403（curl 同 UA 为 200），暂未接，只在浏览器手动看。同轮确认 X 的 nitter/xcancel/fxtwitter 时间线都不可用，微博 403、知乎 401。

## 原始材料

- [RESULT.md](RESULT.md)
