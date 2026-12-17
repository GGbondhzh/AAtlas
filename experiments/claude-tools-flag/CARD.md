---
id: "exp/claude-tools-flag"
type: "experiment"
title: "claude -p：dispatch 是否平时也传 --tools"
status: "done"
date: "2026-12-04"
updated: "2026-12-04"
tags: []
topics: []
summary: "交接队列第 13 项。环境：Mac，Claude Code 2.1.333，claude-opus-5-5 --effort low，在只有三个数字文件的空目…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 交接队列第 13 项。环境：Mac，Claude Code 2.1.333，claude-opus-5-5 --effort low，在只有三个数字文件的空目录里跑（不加载项目 CLAUDE.md）。脚本见 run.sh，每种配置各跑 1 次。
- - 官方 CLI 文档：--allowedTools 只是预先批准，要真正限定工具集得用 --tools。 - 第三方文章（startdebugging.net，2026-11）提醒：--tools 列表不含 ToolSearch 时，MCP 工具定义会一次全部加载。文中有一次健康检查从 2.8K 涨到 43 万 token，建议加上 ToolSearch 或 --strict-mcp-config。 - 本项目账本：12 月 2 日…

## 原始材料

- [RESULT.md](RESULT.md)
