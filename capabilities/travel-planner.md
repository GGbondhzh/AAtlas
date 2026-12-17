---
id: "cap/travel-planner"
type: "capability"
title: "旅游规划 · travel-planner"
status: "trial"
date: "2026-12-03"
updated: "2026-12-03"
tags: ["cap"]
topics: []
summary: "待试项目技能 + 脚本 tools/travel/amap.mjs（2026-12-03）"
reopen: "再排一次真实行程后定采用；或要做地图页时。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

待试项目技能 + 脚本 tools/travel/amap.mjs（2026-12-03）

## 依据

流程参考 marco-polo.skill（无许可证，未复制原文，按自己的试跑重写）。高德助手无第三方依赖，节流 0.5 秒并重试 QPS 错误，`legs` 按直线距离自动选步行、公交、驾车。实跑：一次 3 日城市行程，查 21 段交通、核 16 家店（2 家同名错店被挡下）。冒烟：Claude 交互、无头 Claude、Codex 都通过 `check` 和 POI 查询；agy 沙箱里 DNS 解析失败（ENOTFOUND），脚本如实报 `NETWORK_DOWN`。HTML 地图页这一步未做。[记录](../experiments/travel-planner/RESULT.md)

## 何时重审

再排一次真实行程后定采用；或要做地图页时。

来源：[CATALOG 原表](_legacy/CATALOG.md)
