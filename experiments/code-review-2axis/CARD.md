---
id: "exp/code-review-2axis"
type: "experiment"
title: "两轴代码审查 vs 单次通审"
status: "done"
date: "2026-11-29"
updated: "2026-12-07"
tags: []
topics: []
summary: "不采用两轴流程：埋点检出相同，真实问题反而是单次通审多，判断项噪声更大。可能原因：本项目的规范本来就写进了需求和 AGENTS，两轴拆分没有带来新视角。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 不采用两轴流程：埋点检出相同，真实问题反而是单次通审多，判断项噪声更大。可能原因：本项目的规范本来就写进了需求和 AGENTS，两轴拆分没有带来新视角。
- 保留现在的做法并写明：重要改动交两家不同的 agent 各做一次单次通审，取并集。今天两家单审的并集覆盖了全部真实问题。
- 局限：只有一份补丁、3 个埋点，埋点偏明显；判分人是出题人。

## 原始材料

- [RESULT.md](RESULT.md)
