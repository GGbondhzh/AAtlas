---
id: "exp/empirical-cue"
type: "experiment"
title: "提示词里加 \"be empirical\" 有没有用"
status: "done"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: []
summary: "按预注册规则不采用（emp 比 base 少 1 题，需要多 4 题）。不写进 METHOD 的派活防护前言。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 按预注册规则不采用（emp 比 base 少 1 题，需要多 4 题）。不写进 METHOD 的派活防护前言。
- 能确认的只有一点：这句话会让 agent 在读代码就够的时候也去跑命令，多花约三成 token。在需要证明的任务里（比如审查、调 bug）可能有用，这一轮的题目测不出来。
- 和 AGENTS 三组消融一样，自动评分前要先抽查标准答案本身；这次 Q3 若不抽查，会把两边都错记 5 次。

## 原始材料

- [RESULT.md](RESULT.md)
