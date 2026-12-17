---
id: "exp/anime"
type: "experiment"
title: "二次元人物图：选模型、调参、LoRA 微调"
status: "active"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "8 个原创角色题目（prompts/briefs.json，含多角色、手部、全身、细节眼睛），每题 2 个种子，832×1216。每个模型用模型卡或 Comf…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 8 个原创角色题目（prompts/briefs.json，含多角色、手部、全身、细节眼睛），每题 2 个种子，832×1216。每个模型用模型卡或 ComfyUI 官方模板推荐的格式和参数（presets.py）。每题把 6 张图打乱编号放进一张网格，Codex 和 Claude 子 agent 按保真度、人体缺陷、美感、总评各排名一次（标准见 judgea/JUDGE.md），用 python -I judgea/tally.py…
- - 两位评委的排名相关系数（逐题 Spearman）平均 0.64，分歧主要在 Anima Turbo 和 Z-Image 上。 - 2026 年的博客综述多推荐 NoobAI、Animagine、Illustrious，但本机两位评委都把 NoobAI 排在最后。纯 danbooru 标签写不出“精灵坐在骑士左肩上”这类关系，它在 A6 多角色题上画成了坐在头盔上，还多出一个骑士。 - Z-Image 的人体缺陷最少（Codex 给…

## 原始材料

- [RESULT.md](RESULT.md)
