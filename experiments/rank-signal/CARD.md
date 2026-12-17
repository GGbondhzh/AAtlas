---
id: "exp/rank-signal"
type: "experiment"
title: "候选排序信号盲评"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: ["lead-ranking"]
summary: "采用：启发式写进 merge-leads.ps1 的 Score，新线索按 Score、再按时间排序。在同一池上复算，前 12 与实验完全一致（12/12）。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 采用：启发式写进 merge-leads.ps1 的 Score，新线索按 Score、再按时间排序。在同一池上复算，前 12 与实验完全一致（12/12）。
- 局限：只有一个窗口、只测了 HN；启发式由 Claude 设计，Claude 也当了评委（Codex 评委结论相同）；上一轮 last30days 已知的 6 条好线索一条都没进启发式前 12——它找到的是另一批（主要是带仓库的 Show HN），有两条离题（记账 App、旅行博客）。另外 Codex 评委在两个仓库 README 里发现写给 agent 的安装/登录请求，已按防护前言列为可疑、未执行。
- 正面对比本站胜（13–14 对 10），但只是一个窗口、一个主题；last30days 的发现模式（Reddit 归档）没参与。
- 下一步：换一周窗口复测；给启发式加“与 agent 主题相关”的约束压掉离题 Show HN；试 Reddit 归档补源。

## 当前决定

采用。11 月 27 日盲评胜 last30days（18 对 10，rank-signal）。12 月 4 日上午补宽采与低档位批量语义粗分：3 天金集召回 2/14 - 9/14，48h 盲评 15 对 10（开放发现记录）。同日下午与 Claude 两轮通审协作完成加固（lead-key 共用空预发布/热度解析、摘要 Project 提取保留讨论键别名、子路径与多仓防误合、分层抽样 + H…

## 原始材料

- [RESULT.md](RESULT.md)
