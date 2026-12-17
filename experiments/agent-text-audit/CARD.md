---
id: "exp/agent-text-audit"
type: "experiment"
title: "仓库智能体文本审计与消融评估"
status: "done"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: []
summary: "达到预注册标准，正式合入：两家合计 20/20 vs 20/20 零退步；低频规则（T3）两家均通过入口链接准确找到 docs/skills-lifecycl…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 达到预注册标准，正式合入：两家合计 20/20 vs 20/20 零退步；低频规则（T3）两家均通过入口链接准确找到 docs/skills-lifecycle.md 并拿满分；所有日常会话每次启动永久节省 5,400–5,800+ 输入 token（多轮会话按轮数倍增节省）。
- tools/test-check-docs.ps1 新增 3 条先红后绿测试（5.1 非 ASCII、弯引号、docs/ 断链），全部通过。

## 原始材料

- [RESULT.md](RESULT.md)
