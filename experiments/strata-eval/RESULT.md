# Strata 能力实测（2026-12-09，进行中）

题目：本地 Strata（Qwen3.8-Flash-Next IQ3_XXS，Windows GPU 节点，128K 上下文，DFlash2 草稿模型，一次只答一个请求）适合做什么；换小模型能不能跑更大的上下文。

## 接入
- `tools/gpu.ps1 llm-complete <提示词文件> [-MaxTokens N]`：温度 0，只输出回答，用量写到 stderr。密钥照旧每次经 SSH 读取，不落盘。
- `tools/triage-leads.ps1 -Agent strata`：每批经 `llm-complete` 调用；不走额度检查，`auto` 永远不会选到它。

## 可选模型（`strata launch --plan`，只预演，什么都没改）
- 现在这个模型（iq3_xxs，76GB）`--context 256k` 计划直接通过，只需另下 1.2GB DFlash2。**想要更大的上下文，不必换小模型**：先试 256K；`--kv q4_0` 能让上下文内存再减半。
- 小模型候选 Qwen4-35B-A3B：`Balanced` 下载 34.5GB（计划写 46GB），`UD-Q4_K_XL` 下载 40.8GB（含看图组件和草稿层），两者都可开 256K。其余尺寸：Compact、Ultra、UD-IQ4_XS、UD-IQ3_XXS、UD-Q5/6/8_K_XL、GSQ-RCO-*。inkling-2-mini、ling-3.2-air 的尺寸名还没查到（试 Q4_K_M/Balanced 都报错）。
- 换小模型的真正好处是更快（激活参数 3B）和支持并行请求，不是上下文；而且要先测质量。

## triage 对照（12-08 的 400 条，seed 42，与 agy 当天结果比较）
- 12 批，共调用 21 次，用时 1820 秒（约 30 分钟；agy 当天几分钟）。有 6 次调用 0/35 对上 ID（第 2、7、10、13、16、21 次），拆半后有 3 批仍然失败，退回规则打分：有效 350/400，`mode=llm+rule`。
- 前 12 条和 agy 重合 6 条。Strata 独有的：Anthropic/OpenAI 联合声明、OpenRouter 编码成本实测、Gemini 接 Claude Code 的 MCP、Prompt caching 实测等；agy 独有的：Qwen 4 Looped、Qwen4-35B-A3B 量化对比（正好和本题相关）、Claude Code advisor、/goal 实测等。两边都像样，没有明显的噪声入选。
- 结论（暂定）：质量可以当 agy 失败时的替补，但目前太慢，且每 3–4 批就有一批整批解析失败。

## 断点与下一步
1. 查整批失败的原因：用同样参数重跑可以复现同样的批次（`-Agent strata -TimeoutSec 600`），失败那次的原始输出要保留下来（`llm-complete` 的输出或 finish_reason，猜测是 `length` 截断或 ID 写法不对）。可在 `-Agent strata` 分支把失败的 stdout 存进 `Dir`。
2. 给 `-Agent strata` 加逐批进度输出（批次、秒数、有效条数）；用户问过怎么看进度。
3. `experiments/strata-eval/eval.py` 已写好、还没跑：json、math、code（本地跑断言）、format、inject、zh、long（8K–100K 藏三个事实，测预填充时间）。`python3 -I experiments/strata-eval/eval.py [测试名]`。
4. 12-07 对照还没跑。`merged.json` 不入库（与 `runs/` 重复）：先 `cp runs/2026-12-0X/merged.json experiments/strata-eval/triage/2026-12-0X/` 再跑，脚本会把 triaged.json 写进同一目录。
5. 长上下文测完后再决定：开 256K（改 preset），或者下载 Qwen4-35B-A3B 做对照。
