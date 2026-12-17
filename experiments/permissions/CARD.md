---
id: "exp/permissions"
type: "experiment"
title: "提案：把“自由实验”需要的权限写成规则文件（待用户应用）"
status: "done"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "依据：Ethan 的 27 天多 agent 复盘——“把权限当成你写的文件，而不是一路点过去的弹窗”；他让 agent 改这个文件会被拦为自我修改，每次变更…"
raw: ["PROPOSAL.md"]
by: "migrate"
needs_review: true
---

## 结论

- 依据：Ethan 的 27 天多 agent 复盘——“把权限当成你写的文件，而不是一路点过去的弹窗”；他让 agent 改这个文件会被拦为自我修改，每次变更都由他本人在终端执行。本站 2026-11-27 的同类卡点：
- - 无头 Claude 子会话：Bash(npx remotion:) 在 Windows 不匹配 PowerShell 工具，渲染全被挡；改成 PowerShell(...) 后才通（见 Remotion 记录）。 - 盲评用的无头 Claude 想用 gh api 查仓库，被挡后就不开页面了，只看标题打分，结果作废。 - 主会话下载运行 Lockward 发布包被自动模式分类器拒绝——这类判断不该靠规则放开，保留。

## 原始材料

- [PROPOSAL.md](PROPOSAL.md)
