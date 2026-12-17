---
id: "exp/elephant-goldfish"
type: "experiment"
title: "Google elephant-goldfish-model（egm-drif…"
status: "adopted"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: []
summary: "采用 egm-drift-report 协议作为定期文档-代码一致性体检首选（不整体安装 EGM 8 个交互式设计技能，避免引入重型弹窗流程）。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 采用 egm-drift-report 协议作为定期文档-代码一致性体检首选（不整体安装 EGM 8 个交互式设计技能，避免引入重型弹窗流程）。
- 上游克隆目录已按 docs/cleanup.md 清理，复原命令：git clone https://github.com/google/elephant-goldfish-model.git && git checkout d35a61db814c81aa8714aee0087464867e1b9981。
- 已修复 tools/triage-leads.ps1 的 ANTHROPICAPIKEY / ANTHROPICAUTHTOKEN 清理逻辑，test-discover.ps1 全通过；其余 3 项隐患记入后续迭代候选。

## 当前决定

按需采用协议，不整包安装（2026-12-06）

## 原始材料

- [RESULT.md](RESULT.md)
