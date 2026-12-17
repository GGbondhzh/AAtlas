---
id: "cap/verify-report-publication"
type: "capability"
title: "日报发布验证 · verify-report-publication"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-27"
tags: ["cap"]
topics: []
summary: "采用项目技能"
reopen: "改 tools/publish-report.ps1 后没有重跑；或者装了 Java，可以换成真正的模型检查。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目技能

## 依据

2026-11-27 由 Codex 照 pstack 的 create-formal-verification-skill（cursor/plugins @ b7b93c36）生成：枚举 25 种桌面和归档状态，真跑发布脚本副本，逐字节比对。5.1 和 7 都是 0 失败；三种独立破坏（去归档核对、去新期守卫、跳过归档复制）分别有 4、18、10 次失败。Codex 冒烟、Claude 冒烟（直接执行脚本）都通过。[实测记录](../experiments/pstack-fv/RESULT.md)

## 何时重审

改 tools/publish-report.ps1 后没有重跑；或者装了 Java，可以换成真正的模型检查。

来源：[CATALOG 原表](_legacy/CATALOG.md)
