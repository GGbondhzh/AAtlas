---
id: "exp/agy-agent-quota"
type: "experiment"
title: "Antigravity CLI：自定义 agent 扣额约 3–4 倍"
status: "done"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: []
summary: "- google-antigravity/antigravity-cli1890 属实：2026-11-26 提交，ACP + Neon XHigh 对照，按…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- - google-antigravity/antigravity-cli1890 属实：2026-11-26 提交，ACP + Neon XHigh 对照，按 API 价格归一化后的扣额率是 4.001 倍；协作者 11-27 回复说这是有意的改动、不是回归，随后关闭。按他的说法，.agents/agents/、插件 agent 及其子 agent 走高费率，默认和内置 agent 费率不变。 - 论坛有人在 1.5.18 交互模式下…
- 在 ws/ 下放了一个最小自定义 agent（ws/.agents/agents/plain.md，只有一行系统提示）。同一条读文件并总结的任务交替跑 3 对，每次运行前后用 agy -p /usage --output-format json 读 remainingfraction。

## 原始材料

- [RESULT.md](RESULT.md)
