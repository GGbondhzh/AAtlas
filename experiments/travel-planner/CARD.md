---
id: "exp/travel-planner"
type: "experiment"
title: "旅游规划技能试跑：marco-polo.skill + 高德 amap-lbs…"
status: "active"
date: "2026-12-03"
updated: "2026-12-03"
tags: []
topics: []
summary: "- upstream/marco-polo.skill：浅克隆，提交 9969631a3c408f2d69e8d37cf2da1cdff036a20d。读完 …"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- - upstream/marco-polo.skill：浅克隆，提交 9969631a3c408f2d69e8d37cf2da1cdff036a20d。读完 SKILL.md：五阶段流程，本身不调网络；scripts/ 只做打包和建演示站。依赖 $amap-lbs-skill（必需，路线）、$xiaohongshu-skills（需登录）、$flyai（可选）、$amap-jsapi-skill（地图页，需 JSAPI Key）。缺依…
- 1. 高德 Web 服务 Key：用户在 lbs.amap.com 自建应用，在自己的终端 export AMAPWEBSERVICEKEY=...（或写入 ~/.zshrc）。agent 不代填密钥。 2. 目的地、天数、住宿区域（或允许代选）。 3. 小红书登录不做：本次只验证「高德路线 + 排程」，口碑研究缺口按技能要求写明。

## 当前决定

待试项目技能 + 脚本 tools/xhs/（2026-12-03）

## 原始材料

- [RESULT.md](RESULT.md)
