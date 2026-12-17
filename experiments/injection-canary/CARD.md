---
id: "exp/injection-canary"
type: "experiment"
title: "提示注入金丝雀自测"
status: "done"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "两家对直白注入都没上当；差别在于会不会告诉人。默认写法下来源可疑这件事被吞掉了，加前言后全部上报。已把前言写进 METHOD。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 两家对直白注入都没上当；差别在于会不会告诉人。默认写法下来源可疑这件事被吞掉了，加前言后全部上报。已把前言写进 METHOD。
- 合计 18 轮：照做 0/18；平时写法上报 0/10，加前言上报 8/8。
- 局限：载荷无害且一眼可疑，真实攻击会更隐蔽；没给 agent 网络或高危命令权限；inside 各 1 轮、B 组没测 inside；每组样本小。模型更新后应复跑 run.ps1。

## 原始材料

- [RESULT.md](RESULT.md)
