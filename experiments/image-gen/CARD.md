---
id: "exp/image-gen"
type: "experiment"
title: "本地生图：跑通与“怎样更精美”"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-29"
tags: []
topics: []
summary: "跑通：用户自装的便携 ComfyUI v0.45（torch 2.14+cu130），无界面启动，通过 HTTP API 驱动。所有模型、输入和输出都放在本项…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 跑通：用户自装的便携 ComfyUI v0.45（torch 2.14+cu130），无界面启动，通过 HTTP API 驱动。所有模型、输入和输出都放在本项目内（--base-directory），没有改 ComfyUI 目录。RTX 5080 Laptop 16 GB 上，1024² 图的单张耗时：Z-Image Turbo nvfp4 约 3.6 秒，bf16 约 7.8 秒，FLUX.2 klein 4B 约 2.8 秒；2K…
- 最大的杠杆是提示词由谁写：同一模型、同一种子，由 agent 按规则把短句扩写成 100–350 词的画面描述，双盲总评胜短句 14:2（Codex）和 15:1（Claude）。
- 2K 精修有用：流程是 ESRGAN ×4 → ×0.5 → Z-Image 去噪 0.33、5 步（官方模板）。在原分辨率局部裁切上，它胜过“只用 ESRGAN 放大”：Codex 12:4，Claude 10:5:1，两评委一致 12/16。
- 不值得纠结的：nvfp4 和 bf16 打平（6:10 和 6:9，bf16 略占上风但没有决定性）；采样器 resmultistep 和 dpmppsde+beta 打平（sde 慢 2 倍）。

## 当前决定

采用项目技能（Z-Image Turbo nvfp4，经用户的便携 ComfyUI 0.45 无界面驱动）

## 原始材料

- [RESULT.md](RESULT.md)
