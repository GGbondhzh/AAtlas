---
id: "cap/aaa-brief"
type: "capability"
title: "Claude 开工状态简报 · aaa-brief"
status: "adopted"
date: "2026-12-06"
updated: "2026-12-06"
tags: ["cap"]
topics: []
summary: "采用 Claude 专属项目技能（2026-12-06）"
reopen: "Claude Code 变更技能预执行语法，或 agy/Codex 也支持预执行后评估合并到 .agents/skills/。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用 Claude 专属项目技能（2026-12-06）

## 依据

基于 AIHOT 收录的 Advent of Claude Day 2（`` !`command` `` 预执行语法）。同题 3 次对照实测：显式 `/aaa-brief` 将轮数从 2 降至 1（-50%）、耗时 6.94s→4.33s（-37.6%）、总输入 token 34,282→15,566（-54.6%）、热缓存单次成本 `$0.0520`→`$0.0053`。严格受 Bash 权限约束（`--tools ""` 时被拒）；自动触发反而升至 3 轮；agy 不支持（只见字面量），故放 `.claude/skills/` 并经 `.gitignore` 单独跟踪。真实冒烟 1 轮通过，`test-start` 7/7 通过。[实测记录](../experiments/skill-shell-preprocess/RESULT.md)

## 何时重审

Claude Code 变更技能预执行语法，或 agy/Codex 也支持预执行后评估合并到 .agents/skills/。

来源：[CATALOG 原表](_legacy/CATALOG.md)
