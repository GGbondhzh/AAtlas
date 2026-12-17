---
id: "cap/blast-radius"
type: "capability"
title: "改动影响审查 · blast-radius"
status: "trial"
date: "2026-11-27"
updated: "2026-11-27"
tags: ["cap"]
topics: []
summary: "试验件，按需派给 Codex"
reopen: "需要经常审高风险改动时，再考虑装进项目技能，并去掉对 unslop 的依赖。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

试验件，按需派给 Codex

## 依据

2026-11-27 审 `07eab08`（发布脚本兼容 5.1），90 秒给出可运行的证明，在 5.1 下复跑 5/5 通过。顺带找出文件被锁时发布失败、重试可恢复的场景，这不是回归。它要求报告用 unslop 写，并引用了没装的 how、why、arena，所以没装进项目技能。[记录](../experiments/pstack-blast/RESULT.md)

## 何时重审

需要经常审高风险改动时，再考虑装进项目技能，并去掉对 unslop 的依赖。

来源：[CATALOG 原表](_legacy/CATALOG.md)
