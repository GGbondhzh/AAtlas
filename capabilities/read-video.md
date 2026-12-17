---
id: "cap/read-video"
type: "capability"
title: "读视频内容 · read-video"
status: "adopted"
date: "2026-11-27"
updated: "2026-11-29"
tags: ["cap"]
topics: []
summary: "采用项目脚本"
reopen: "某平台持续失败、转写质量误导结论，或出现同等免登录且更全的方案。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目脚本

## 依据

2026-11-27 实测：YouTube 有可用字幕直接取（5 秒；指定 `-Lang` 时只试该语言族、人工优先，不指定时依次试人工、`*-orig`、媒体语言），没有可用字幕就用本地 whisper large-v3-turbo 转写（830 秒中文 21 秒，术语常错），`-Frames` 抽帧能看到屏幕上的提示词。B 站媒体 HTTP 567、抖音要 cookie，均未绕过（2026-11-29 复测 yt-dlp 2026.11.23 仍报 `Fresh cookies ... are needed`；Claude 内置浏览器免登录能打开抖音作品页，读到标题、简介和平台 AI 生成的章节要点，页面性能记录（`performance.getEntriesByType('resource')`）里有 zjcdn 的分轨音频地址（含 `media-audio`）；用 PowerShell 带 `Referer: https://www.douyin.com/` 直接下载，无需 cookie，5 分 16 秒得 7.6 MB 完整 AAC，本地 whisper 转写 14 秒，中文基本准确、英文术语常错（cloud ops=Claude Opus）。该地址带签名，会过期，要现开页面现取。尚未写进 read-video.ps1）。Claude 冒烟通过；Codex 沙箱 11-27 修权限后在 5.1 下用 `powershell.exe -File` 冒烟通过，字幕和 CUDA 转写都走通。[实验记录](../daily/2026/11/27/full.md)

## 何时重审

某平台持续失败、转写质量误导结论，或出现同等免登录且更全的方案。

来源：[CATALOG 原表](_legacy/CATALOG.md)
