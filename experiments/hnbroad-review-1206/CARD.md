---
id: "exp/hnbroad-review-1206"
type: "experiment"
title: "HN Broad 3 天跨厂商复评"
status: "done"
date: "2026-12-06"
updated: "2026-12-07"
tags: []
topics: ["lead-ranking"]
summary: "跨厂商一致率：35/36（97.2%）完全一致，0 条相反意见（0 对 2）。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 跨厂商一致率：35/36（97.2%）完全一致，0 条相反意见（0 对 2）。
- HN Broad 按 points 阈值分层（24 条样本）：
- 2026-12-07 核对补注：key.json 里 36 条的 points 全是 0（build.py 没匹配上分数），上面按 points 分层的数字是按标题方括号里的分数手算的，用目录里的脚本复现不出来。
- 全量 3 天池子（159 条）减负效果：points < 10 共 72/159（45.3%），调高门槛可直接削减近一半进入 merged.json 和 triage-leads.ps1 的 HN Broad 噪声。

## 原始材料

- [RESULT.md](RESULT.md)
