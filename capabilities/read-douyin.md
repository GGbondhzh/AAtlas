---
id: "cap/read-douyin"
type: "capability"
title: "读抖音帖子 · read-douyin"
status: "adopted"
date: "2026-11-29"
updated: "2026-11-29"
tags: ["cap"]
topics: ["chinese-platforms"]
summary: "采用项目脚本（2026-11-29）"
reopen: "提取连续失败（抖音改版），或沙箱放开后补测 Codex/agy。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目脚本（2026-11-29）

## 依据

用本机 Chrome（无则 Edge）无头打开，agent-browser 0.45.0 驱动（`tools/douyin`，固定版本，`npm ci --prefix tools/douyin` 还原），每帖新建临时配置、用浏览器自己的 User-Agent、不导入 cookie、不登录。取标题、作者、正文、帖子图片地址。实测 9 次：图文、短链各次通过；`/video/` 直链会偶发被跳到精选页，第二次改走 `jingxuan?modal_id=` 后 3/3 通过；5–27 秒/条，5.1 和 7 都能跑。视频画面里的字和音频不在范围（画面用内置浏览器截帧；音频见上一行 read-video 的 11-29 复测）。图片地址带签名会过期。只在 Claude 的 shell 冒烟通过：Codex 和 agy 沙箱里 MSIX pwsh 起不来，Codex 沙箱起不动正常 Chrome，agy 沙箱的 shell 看不到工作目录外的脚本。Codex 曾冒充 Googlebot 拿到抖音给搜索引擎的版本，本项目不采用这条路。[记录](../experiments/douyin-hotlist/RESULT.md)

## 何时重审

提取连续失败（抖音改版），或沙箱放开后补测 Codex/agy。

来源：[CATALOG 原表](_legacy/CATALOG.md)
