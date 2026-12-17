---
id: "exp/krea2"
type: "experiment"
title: "Krea 2 本地跑通、调参与 LoRA"
status: "done"
date: "2026-11-29"
updated: "2026-11-30"
tags: []
topics: []
summary: "跑通：ComfyUI v0.45 原生支持（CLIPLoader type=krea2），用官方模板设置：8 步、CFG 1、euler/simple、102…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 跑通：ComfyUI v0.45 原生支持（CLIPLoader type=krea2），用官方模板设置：8 步、CFG 1、euler/simple、1024²、负面条件置零。RTX 5080 Laptop 16 GB 上，FP8 Scaled 热跑中位 11.6 秒/张（48 张），NVFP4 约 11 秒（冒烟 12 s，冷启动 FP8 23 s）。Z-Image Turbo nvfp4 是 3.6 秒，Krea 2 慢约 3 …
- Krea 2 胜过现用的 Z-Image：同一扩写提示词、同种子 16 对，三评委多数票 14 : 2（agy 15:1、Claude 13:3、Codex 7:9）。Codex 是唯一反对者，理由集中在动作细节（补网的手、风筝是否在空中）。
- 中文招牌写对了：P5「山海茶馆」FP8 两张横匾（按传统从右往左）和原句那张竖牌都对，本机亲眼核对（out/p5check.jpg，未提交）；NVFP4 那张「海」字变形。外部资料此前没有任何中文测评。
- 用 FP8 Scaled，不用 NVFP4：多数票 11 : 3（2 对无多数），与社区 LPIPS 对 BF16 的差距一致（FP8 Scaled 0.094，NVFP4 0.205，见 调研）。

## 原始材料

- [RESULT.md](RESULT.md)
