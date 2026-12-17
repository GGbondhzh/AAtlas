---
id: "exp/overhaul-1208"
type: "experiment"
title: "全项目重审：token 去哪了、修了什么"
status: "done"
date: "2026-12-08"
updated: "2026-12-08"
tags: []
topics: []
summary: "- 首轮 7–9 万主要是桌面端注入的工具定义和连接器说明（浏览器、电脑操控、文档、可视化、会话管理等）；项目文件（AGENTS+USER）只约 2.4K。项…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- - 首轮 7–9 万主要是桌面端注入的工具定义和连接器说明（浏览器、电脑操控、文档、可视化、会话管理等）；项目文件（AGENTS+USER）只约 2.4K。项目无法关掉它们，只能请用户在桌面端为本项目关闭不用的连接器（NEXT 队列 2）。 - 累计成本 ≈ 调用次数 × 平均上下文。三场自由实验 100+ 次调用、每次带着 16 万上下文，才到 2000 万。工具结果本身每场只有 15–40 万字节。所以最大杠杆是主会话少调用、少把…
- 旧版 = f99743f，新版 = 本提交的 AGENTS/METHOD/NEXT + tools/brief.ps1。各 2 次，Claude opus-5-5 low（AGENTS+USER 经 --append-system-prompt），agy neon low。

## 原始材料

- [RESULT.md](RESULT.md)
