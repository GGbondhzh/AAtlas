---
id: "exp/specialist-search"
type: "experiment"
title: "专职检索子 agent：对照实测，不采用"
status: "rejected"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: []
summary: "主 agent 上下文增长降了 57%，方向和原作一致：检索结果留在子 agent 那边，主 agent 只收到几行摘要。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 主 agent 上下文增长降了 57%，方向和原作一致：检索结果留在子 agent 那边，主 agent 只收到几行摘要。
- 但 6 道题每一道都更慢，中位耗时从 11.7 秒涨到 22.3 秒（+91%）。主要是多了一层：主 agent 先写任务说明，子 agent 冷启动后检索，结果再回传给主 agent 读。
- 费用只降了 8%，没过事先定的 20%。Q6 反而从 $0.015 涨到 $0.044：主 agent 自己一条 grep 就能命中，委托出去等于白加一个会话。
- 按预注册规则不采用：正确数持平，但耗时降幅（需 ≥15%）和费用降幅（需 ≥20%）都没达到。

## 原始材料

- [RESULT.md](RESULT.md)
