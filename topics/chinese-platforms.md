---
id: "topic/chinese-platforms"
type: "topic"
title: "中文平台能接到什么程度"
status: "active"
date: "2026-11-29"
updated: "2026-12-14"
tags: ["zh", "source"]
topics: []
summary: "V2EX、掘金热榜进了每日采样；抖音单帖能读、搜索不行；微博/知乎免登录不可用；linux.do 手动看"
raw: []
by: "claude-opus"
---

## 每个平台的状态

| 平台 | 状态 | 入口 |
| --- | --- | --- |
| V2EX | 每日采样 | discover `-V2EXWide` |
| 掘金 AI 热榜 | 每日采样（快照源） | discover `-Juejin`，[来源卡](../sources/juejin-cn.md) |
| 抖音 | 单帖可读，搜索页弹验证码 | [来源卡](../sources/douyin-com.md)，[热榜取舍](../experiments/douyin-hotlist/CARD.md) |
| linux.do | 手动用浏览器看（2026-12-14 用户决定，不改用 curl） | [普查](../experiments/cn-x-sources-1211/CARD.md) |
| 小红书 | 要扫码登录，只在 Mac 上试过 | [能力卡](../capabilities/xhs-reader.md) |
| B 站 | 搜索免登录可用，字幕要登录 | [能力卡](../capabilities/agent-reach.md) |
| 微博 / 知乎 | 免登录 403 / 401，不可用 | [普查](../experiments/cn-x-sources-1211/CARD.md) |

## 原则

不登录、不伪装浏览器 UA、不绕验证码；需要登录的入口先问用户。
