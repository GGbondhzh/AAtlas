---
id: "cap/local-image-gen"
type: "capability"
title: "本地生图 · local-image-gen"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-27"
tags: ["cap"]
topics: []
summary: "采用项目技能（Z-Image Turbo nvfp4，经用户的便携 ComfyUI 0.45 无界面驱动）"
reopen: "用户在 Hugging Face 接受 FLUX.3 klein 许可后（自带 9B 扩写器），用同一套盲评复测；或 ComfyUI 大版本升级。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目技能（Z-Image Turbo nvfp4，经用户的便携 ComfyUI 0.45 无界面驱动）

## 依据

2026-11-27 实测：1024² 图约 3.6 秒，2K 精修约 20 秒，中文招牌 16/16 写对。双盲 96 对（Codex + Claude）：agent 扩写提示词胜短句 14:2 和 15:1，是最大的杠杆；2K 精修胜纯 ESRGAN 12:4 和 10:5；nvfp4/bf16、两种采样器都打平；FLUX.2 klein 4B 打平但写不了中文。模型约 12 GB（`--all` 时 31 GB）在 `tools/image/base`，不进 Git。Codex 冒烟通过（沙箱里 pwsh 起不来，用 5.1 启动；中文纸条写对）。无头 Claude 冒烟通过（3 只狗、"PICNIC DAY" 都对，含 2K 精修，0.68 美元）。[实测记录](../experiments/image-gen/RESULT.md)

## 何时重审

用户在 Hugging Face 接受 FLUX.3 klein 许可后（自带 9B 扩写器），用同一套盲评复测；或 ComfyUI 大版本升级。

来源：[CATALOG 原表](_legacy/CATALOG.md)
