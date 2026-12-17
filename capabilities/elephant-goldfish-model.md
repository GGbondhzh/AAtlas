---
id: "cap/elephant-goldfish-model"
type: "capability"
title: "文档-代码漂移体检 · elephant-goldfish-model (eg…"
status: "adopted"
date: "2026-12-06"
updated: "2026-12-06"
tags: ["cap"]
topics: []
summary: "按需采用协议，不整包安装（2026-12-06）"
reopen: "定期重构核心脚本后复用，或上游 egm-drift-report 有大改时重审。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

按需采用协议，不整包安装（2026-12-06）

## 依据

Google 官方 Apache-2.0 插件。同题 agy medium 对照体检 `METHOD.md`/`SOURCES.md` vs `tools/`：比常规通审更快更省（186s/4.46pp vs 200s/4.59pp），检出漂移多 83%（22 vs 12），且独有挖出 4 项真实高危隐患（含 `triage-leads.ps1` 漏清 `ANTHROPIC_API_KEY`，已顺手修复）。仅借其 `egm-drift-report` 4 类结构化维度，不装全套 8 个弹窗式技能。[实测记录](../experiments/elephant-goldfish/RESULT.md)

## 何时重审

定期重构核心脚本后复用，或上游 egm-drift-report 有大改时重审。

来源：[CATALOG 原表](_legacy/CATALOG.md)
