---
id: "cap/xhs-reader"
type: "capability"
title: "读小红书 · xhs-reader"
status: "trial"
date: "2026-12-03"
updated: "2026-12-03"
tags: ["cap"]
topics: ["chinese-platforms"]
summary: "待试项目技能 + 脚本 tools/xhs/（2026-12-03）"
reopen: "cookies 过期、上游大版本更新，或要在 Windows 用时。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

待试项目技能 + 脚本 tools/xhs/（2026-12-03）

## 依据

本地只读 xiaohongshu-mcp v2.8.0 服务，用户扫码登录一次，三家共用；查询时按需启动（冷启动约 8 秒）。二进制、内置浏览器、cookies、token 都在 `tools/xhs/{bin,home,data}`，不进 Git。只封装登录检查、搜索、读正文；报错带代码（NETWORK_DOWN、NOT_LOGGED_IN 等）。同日深圳行程里实用：搜 11 次、读 19 篇正文。冒烟：Claude 交互会话和无头 Claude（64 秒）通过；Codex 经 `dispatch.ps1 -Web` 两次通过（130 秒、100 秒）。agy 在 `--sandbox` 里不通：pwsh 建 XDG 目录失败（exit 70）、无网络，本项目不去放宽它的沙箱。心跳未测。仅 macOS arm64。[记录](../experiments/travel-planner/RESULT.md)

## 何时重审

cookies 过期、上游大版本更新，或要在 Windows 用时。

来源：[CATALOG 原表](_legacy/CATALOG.md)
