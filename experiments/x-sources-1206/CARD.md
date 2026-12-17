---
id: "exp/x-sources-1206"
type: "experiment"
title: "X 聚合站盲评"
status: "parked"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: ["x-data-source"]
summary: "现有流程仍然最好（两位评委均分都最高）。X 聚合站是补充，不是替代。"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 现有流程仍然最好（两位评委均分都最高）。X 聚合站是补充，不是替代。
- AIHOT：采用，接进 Feeds。 均分中等，但它是唯一提供开放接口的（匿名 REST、RSS、MCP，不要密钥），覆盖 X 帖子和官方博客，并贡献了一条两家都给 2 分、现有采样没有的条目。接法：在 tools/feeds.json 加一行；discover.ps1 的 RSS 分支新增可选字段 linkFrom: "description"，取描述里第一个站外链接作为线索地址，这样能和原帖、仓库去重。test-discover.…
- xfeed、X榜单：保留为手动渠道，不进脚本。 这两个是 X 源里分数最高的（Sonnet 0.88，0 分条数也最少），pinky 和 SDLC 文章都来自它们。但程序访问被 Cloudflare 挡住；两站的 MCP 共用一套密钥，要注册账号，属于需要用户同意的事。做法：每天用内置浏览器打开 xfeed「最近热门」和 X榜单 AI 栏各看一遍，写进 SOURCES。
- SoPilot、XHunt、推楼1号：丢弃。 SoPilot 两家都是 7/8 零分，AI 分类里混着币圈和带货；XHunt 的 AI 标签也偏币圈和八卦；推楼1号首页没有 AI 筛选。

## 当前决定

12 月 6 日降级：7 天只有 2 条帖子，量太少（盲评）。仍可顺手看；对具体 status 用 api.fxtwitter.com/status/<id 免登录取正文和发帖时间（官方 oEmbed 需跟随 301）。

## 原始材料

- [RESULT.md](RESULT.md)
