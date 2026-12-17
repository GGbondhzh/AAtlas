---
id: "exp/agy-neon-effort"
type: "experiment"
title: "Gemini 4 Neon 推理档位：自由实验用哪档"
status: "done"
date: "2026-11-28"
updated: "2026-12-07"
tags: []
topics: []
summary: "两道有明确规格和验收的编码题上，四档全对，low 连跑 3 次也全对。high/xhigh 多花 6–9 倍 token、5–9 倍时间，没换来任何分数。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 两道有明确规格和验收的编码题上，四档全对，low 连跑 3 次也全对。high/xhigh 多花 6–9 倍 token、5–9 倍时间，没换来任何分数。
- 自由实验派给 Neon 时默认用 medium（与 METHOD 的“写代码、设计实验用 medium”一致），读网页打分、分类、核对这类判断活和规格写死、有隐藏测试的编码活用 low；low/medium 的结果不对再升 high，xhigh 只在 high 也失败时用。一个 5 小时窗口大约够 medium 档 40 次题 2 规模的任务。
- 一定要显式写 --model gemini-4-neon-medium（或 low）：默认 high，同样的活约 2.5 倍消耗。
- 外部资料：Apidog 指南称 Google 建议复杂任务默认 high、high 失败再 xhigh（来源，作者转述，未见官方原文）；ComputingForGeeks 单题测得思考 token 从 LOW 约 1.9k 到 XHIGH 约 22k。本机数据显示在规格清楚的任务上 high 不必要。

## 原始材料

- [RESULT.md](RESULT.md)
