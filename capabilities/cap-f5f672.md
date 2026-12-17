---
id: "cap/cap-f5f672"
type: "capability"
title: "搜寻本机已有能力"
status: "adopted"
date: "2026-11-24"
updated: "2026-12-06"
tags: ["cap"]
topics: []
summary: "采用项目脚本"
reopen: "出现已知技能漏检、多语言查询不匹配或新增安装位置。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目脚本

## 依据

`tools/inventory.ps1` 同时搜索名称和描述，支持多个同义词。11 月 25 日补扫 Claude 目录，多找回 14 个技能。不做自动翻译，中文任务仍要带英文词：11 月 27 日的盲测里纯中文查询 0/12，agent 自写中英文词 9/12；加整词去词尾后 10/12（[记录](../experiments/inventory-zh/RESULT.md)）。查询里没有英文词时会提示。

## 何时重审

出现已知技能漏检、多语言查询不匹配或新增安装位置。

来源：[CATALOG 原表](_legacy/CATALOG.md)
