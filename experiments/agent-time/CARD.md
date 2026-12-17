---
id: "exp/agent-time"
type: "experiment"
title: "本站 agent 时间花在哪"
status: "done"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "2026-11-27。方法借自 Juraj：编码 agent 大多在等：用会话日志时间戳分桶。脚本 analyze.ps1。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 2026-11-27。方法借自 Juraj：编码 agent 大多在等：用会话日志时间戳分桶。脚本 analyze.ps1。
- - Codex：~/.codex/sessions/<日期/.jsonl，模型时间 = 上次工具输出（或开始）到下一次工具调用/最终消息，工具时间 = 调用到输出。 - 无头 Claude：--output-format json 的 durationms 与 durationapims。

## 原始材料

- [RESULT.md](RESULT.md)
