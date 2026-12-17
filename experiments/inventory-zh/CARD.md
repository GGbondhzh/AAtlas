---
id: "exp/inventory-zh"
type: "experiment"
title: "中文检索本机能力"
status: "adopted"
date: "2026-11-27"
updated: "2026-12-04"
tags: []
topics: []
summary: "AGENTS 规则的作用：“带英文同义词”这条是必要的，纯中文查询一题都找不到。现在只要查询里全是非英文词，inventory.ps1 就会提示补英文词。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- AGENTS 规则的作用：“带英文同义词”这条是必要的，纯中文查询一题都找不到。现在只要查询里全是非英文词，inventory.ps1 就会提示补英文词。
- 采用：整词去词尾，默认开启，-NoStem 关闭。脚本保持纯 ASCII，在 5.1 和 7 下都验证过。
- 不采用：固定的中文对照表。它补全召回的代价是 5 倍噪声，覆盖也有限，“去重”“批注”“滑块”这类领域词它管不到。agent 自己翻译效果更好。
- 局限：只有 12 道题，题目出自 Codex，检索词也出自 Codex，只有一家。

## 当前决定

采用项目脚本

## 原始材料

- [RESULT.md](RESULT.md)
