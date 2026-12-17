---
id: "exp/video-hyperframes"
type: "experiment"
title: "HyperFrames 本地短片实验"
status: "parked"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "两版都通过验收。HyperFrames v0.9.96 在这台 Windows 沙箱内用本地 HTML、Chrome Headless Shell 和 FFm…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 两版都通过验收。HyperFrames v0.9.96 在这台 Windows 沙箱内用本地 HTML、Chrome Headless Shell 和 FFmpeg 生成了 1280×720、30 fps、5.000000 秒的 H.264 MP4。最终两次运行的命令墙钟耗时分别为 8.55 秒和 8.46 秒。
- 墙钟从调用 CLI 到进程退出，使用 PowerShell 的 Stopwatch。两次都复用了预装浏览器和已有的项目缓存，均为单 worker、软件截图捕获，两份日志的编译时间都四舍五入为 0.0 秒。0.09 秒的差值只反映这两次运行。第一版原始日志 · 第二版原始日志

## 当前决定

备选

## 原始材料

- [RESULT.md](RESULT.md)
