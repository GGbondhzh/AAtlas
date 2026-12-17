---
id: "cap/maintain-formal-verification-skill"
type: "capability"
title: "验证与代码同步 · maintain-formal-verification-…"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-27"
tags: ["cap"]
topics: []
summary: "采用项目技能（pstack 原件，固定 b7b93c36）"
reopen: "不再有项目验证技能，或上游有实质更新。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目技能（pstack 原件，固定 b7b93c36）

## 依据

2026-11-27 实测：代码改了而验证没跟着改时，把验证拉回一致并给出结论。重构场景判为漂移（写回被沙箱拒绝，如实报告受阻），悄悄改坏的场景判为缺陷并点名提交，真实仓库判为仍同步。Codex 冒烟、Claude 冒烟都通过。[实测记录](../experiments/pstack-fv/RESULT.md)

## 何时重审

不再有项目验证技能，或上游有实质更新。

来源：[CATALOG 原表](_legacy/CATALOG.md)
