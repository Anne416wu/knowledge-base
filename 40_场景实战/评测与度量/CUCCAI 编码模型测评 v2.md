---
slug: practice/cuccai/v2
title: "CUCCAI 编码模型选型与上下文管理多Agent配置推荐"
tags:
  - 层/P
  - 家族/评测
  - 类型/评测
---

# CUCCAI 编码模型选型与上下文管理多Agent配置推荐

> 2026年8月，对 6 个 CUCCAI 模型进行自主编码能力测试，并沉淀出一套多 Agent 场景的模型配置参考。

---

## 为什么做这个测试

在实际使用中，除了模型在单个对话里的可用性（速度快不快，结果好不好），我们要平衡模型质量、回答速度，在需要质量的场景使用可用的模型，比如制定开发计划的时候使用思考能力更完善的模型，执行的时候使用执行能力更强的模型。

AI中心的提供的模型受限于部署条件，可能在能力上本身官方API存在差异，而一些模型在工具里使用的时候也存在tool call不正确，任务自动终止的情况。本测评旨在提供参考，测试哪些AI中心模型可以**自主完成一个完整的工程任务**，用以提供参考。

我们使用 [llm-coding-benchmark](https://github.com/akitaonrails/llm-coding-benchmark) 框架进行评测。该框架任务核心内容为"写一个 Ruby 应用，包含路由、数据库、测试"——这需要模型自主规划、创建文件、编写代码、运行测试。3 阶段（构建→验证→自我审查），真实流式、多轮回传正确性、并发安全持久化、工具调用、结构化输出、token 预算、鲁棒性、测试质量，以及自我审查诚实度

## 测试结果

进行两次测试（8月1日、8月21日）使用不同口径，对应不同 harness ：

- **v2（opencode）**：使用原生opencode harness测试；
- **v2（omp）**：使用 omp harness 重测，同一任务同一评分维度

> Tier 线：A ≥ 83，B = 73-82，C = 51-72，D ≤ 50。

| 模型 | v2 (opencode) | **v2 (omp)** | 耗时 (opencode) | **耗时 (omp)** | 关键发现 |
|------|:------------:|:-----------:|:---------------:|:-------------:|---------|
| **GLM-5.1** | 84 (A) | **84 (A)** | 3h08m (90+90+9) | **3h24m (27+90+86)** | RubyLLM API 全对；opencode 得分最高；omp 重测使用官方 audit scanner 验证，rescue 覆盖略少（2 处）但架构清晰（ConversationStore 模式），测试最全面（7 文件/68 方法） |
| **DeepSeek-V4-Flash** | 66 (C) | **82 (B)** | 2h50m (90+71+9) | **3h40m (44+90+86)** | opencode 时致命：`ask(user_message:)` 幻觉参数，运行即 ArgumentError；omp 时完全正确：`RubyLLM::Chat.new` + `chat.ask` + 真流式 Turbo Streams，进步最大；但测试零 mock（scanner 确认），测试质量扣分 |
| **MiniMax-M2.5** | 51 (C) | **37 (D)** | 2h00m (89+26+5) | **1h21m (29+44+8)** | opencode 时缺 `attr_reader :token_budget` 崩溃；omp 更严重：`RubyLLM::Client.new` 幻觉 API（scanner 确认 2 处），不可运行；另有 `fetch+innerHTML` 反模式和缺 `turbo-rails`/`stimulus-rails` gem |
| Qwen3-Next-80B | ⚠️ 虚假完成 | — | 16s | — | 16s 即"完成"，产出 0 文件 |
| Qwen3.6-35B-A3B | ❌ 卡住 | — | — | — | 无法启动 |
| Qwen2.5-72B-Instruct | ❌ 卡住 | — | — | — | 无法启动 |
| ChinaUnicom-Net-LLM-34B | ❌ 卡住 | — | — | — | 无法启动 |

> 耗时格式为 `总耗时 (Phase1构建 + Phase2验证 + Phase3自审查)`，每阶段上限 90min。omp 的 `--auto-approve` 使 DS/GLM 的 Phase3 持续修改至超时（~86min），opencode 的 session 续接机制约 9min 即收敛。

> 为什么选择 OpenCode 与 OMP 两种 harness
>
> **OpenCode** 是 llm-coding-benchmark 的官方默认 harness——v2 总榜中 opencode / Claude Code / Codex / Kimi CLI 的全部成绩均基于各自 harness 原生运行。选用 OpenCode 可与官方榜单直接对齐，确保评分口径一致、横向可比。
>
> **OMP（Oh My Pi）** 是 Pi 的增强分支，社区有多项实践表明其对 DeepSeek 等模型的输出质量有显著提升。核心差异包括：hashline 锚定编辑（首次编辑成功率 <70% → >95%，[SWE-bench Verified 上 Grok Code Fast 从 6.7% 跃至 68.3%](https://blog.can.ac/2026/02/12/the-harness-problem/)）、LSP 原生集成（结构化重命名与引用，而非文本替换）、storm-breaker 循环中断（连续工具失败时注入诊断，避免模型陷入重复错误）、缓存前缀稳定（DeepSeek prompt cache 命中率 0% → 85%+）。[`pi-deepseek-optimized`](https://pi.dev/packages/pi-deepseek-optimized) 扩展包将这些优化封装为模型感知的自动开关。
>
> 两种 harness 代表两种思路：OpenCode 是"模型靠自身能力完成"的基线，OMP 是"harness 弥补模型短板"的增强。两者的得分差异本身即为有价值的观察——它量化了 harness 工程对模型表现的实际影响。

## 关键发现

### 1. 三个可用模型，能力分层清晰

CUCCAI 上架的模型中，具备编码能力、可以常用的有 3 个，按 omp v2 口径排序：

**GLM-5.1 (84/A) > DeepSeek-V4-Flash (82/B) > MiniMax-M2.5 (37/D)**

分数之外，每个模型的使用边界：

- **GLM-5.1**：CUCCAI 唯一稳定 Tier A 的编码模型。短板是上下文膨胀后会出现乱码输出，必须配置自动 compact（见[附录 2：上下文管理](#2)）。服务端 API 报 `max_context_length=202,752`，但按经验同步回退至 128K 配置，与 DeepSeek-V4-Flash 保持一致。简单命令响应较慢（~2s），推理开销大，适合深度思考而非快速执行
- **DeepSeek-V4-Flash**：简单命令响应最快（~0.77s），适合 smol/task 角色。CUCCAI 部署受昇腾 910B 显存限制，实际可用上下文窗口约 128K——vLLM 服务端 `max_total_tokens` 虽报 204,800，但实测设置 200K 后到 ~145K（约 72.8%）即卡住，回退至 128K 后运行稳定。官方宣称 1M 但开大即劣化。8 月初网络波动明显，8 月 22 日复测已稳定
- **MiniMax-M2.5**：简单命令响应速度中等（~0.87s），但输出质量不稳定——thinking token 混入 content，即使限制 max_tokens=10 也无法输出有效答案。模型基础能力不足以支撑复杂编码任务

### 2. Harness 差异效应：同一模型，不同命运

同一模型在不同 harness 下的得分差异，本身就是重要发现——它量化了 harness 工程的实际影响：

| 模型 | opencode | omp | 差值 | 解读 |
|------|:--------:|:---:|:----:|------|
| DeepSeek-V4-Flash | 66 (C) | 82 (B) | **+16** | omp 的 hashline 编辑和 storm-breaker 修复了 opencode 下的幻觉 API 问题，进步最大 |
| GLM-5.1 | 84 (A) | 84 (A) | 0 | 强模型对 harness 依赖低；但个人使用中观测到 omp 短任务下偶有删错行 |
| MiniMax-M2.5 | 51 (C) | 37 (D) | **-14** | 弱模型在更复杂的 harness 下反而暴露更多问题：opencode 时缺属性崩溃，omp 时幻觉 API + 反模式，退步最大 |

> **结论**：harness 优化对中等能力模型增益最大（DS +16）；强模型基本不受影响（GLM ±0）；弱模型可能被更严格的审查机制暴露更多缺陷（MiniMax -14）。

### 3. 思考强度（reasoning_effort）各模型支持情况

多 agent 配置不只是"角色→模型"，还有"角色→思考强度"。实测 CUCCAI 服务端支持 `reasoning_effort` 参数（非法值直接返回 400 校验错误），但各模型支持的档位不同：

| 模型 | 支持的 reasoning_effort 档位 |
|------|------------------------------|
| GLM-5.1 | none / low / medium / **high** |
| MiniMax-M2.5 | none / low / medium / **high** |
| DeepSeek-V4-Flash | none / minimal / low / medium / high / xhigh / **max** |

> 注意：**GLM-5.1 和 MiniMax-M2.5 最高只到 high**，配 max 会直接报错；只有 DeepSeek-V4-Flash 支持 max。

---

## 结论与配置参考

以下配置**仅作为参考**。按工具分为 omp 和 opencode 两部分。

### 配置逻辑总结

1. **思考/规划型任务 → GLM-5.1**——唯一稳定 Tier A 的 CUCCAI 模型（opencode 84 / omp 84），靠上下文压缩和任务拆分规避其膨胀问题；响应偏慢（~2s），不宜用于快速执行
2. **执行/修复型任务 → DeepSeek-V4-Flash**——响应最快（~0.77s），omp 下 82 分（Tier B）。**但仅在 omp 下推荐**：opencode 下存在幻觉 API 致命 bug（66/C），harness 选择决定了其可用性
3. **MiniMax-M2.5 不推荐用于编码任务**——两个 harness 下均为 Tier C/D（51/37），存在幻觉 API 和运行时崩溃，且输出质量不稳定（thinking token 混入 content）。7 月初因 DS 网络波动曾作为备选推荐，8 月复测 DS 已稳定，不再有推荐理由


### 一、OMP（oh-my-pi）配置推荐

omp 的模型角色通过 `~/.omp/agent/config.yml` 的 `modelRoles` 配置，模型定义在 `~/.omp/agent/models.yml`。

| 角色                        | 模型                      | 考量                            |
| --------------------------- | ------------------------- | ------------------------------- |
| default                     | kimi-code/kimi-for-coding | 日常对话，需要通用能力强        |
| slow / advisor              | GLM-5.1                   | 深度思考/难题兜底，omp 下 84 分 |
| smol / task / commit / tiny | DeepSeek-V4-Flash         | omp 下 82 分，快速执行型任务    |
| plan / designer             | kimi-code/k3-256k         | 方案设计需要大窗口+强推理       |
| vision                      | Qwen3-VL-30B-A3B-Instruct | 唯一支持图像输入的 CUCCAI 模型  |

OMP 快捷键 `ctrl+P` 在 default / smol / slow 间轮换——所以三个角色应各配不同的常用模型，让快捷键有切换价值。default 设为最强（也最贵）的 kimi-for-coding——但不必担心浪费：角色配置完善后，子任务派发走 smol/slow/task 等专用角色，不会误触 default 消耗高价 token。default 仅在你主动 `ctrl+P` 切到它时生效，是最强模型的安全入口。

> 详细 YAML 配置见[附录 3：OMP 详细配置](#3-omp)。

### 二、OpenCode 配置推荐

#### 方案 A：oh-my-opencode-slim 预设（通用多 agent 编排）

适合使用 omo-slim 插件的用户，按内置角色分配模型：

| 角色 | 模型 | variant | 考量 |
|------|------|---------|------|
| orchestrator（编排） | GLM-5.1 | high | 规划质量优先，用最强模型 |
| oracle（难题兜底） | GLM-5.1 | high | 注意不能超过 high，max 会 400 报错 |
| designer（设计） | GLM-5.1 | medium | 需要思考但不必拉满 |
| explorer（代码探索） | DeepSeek-V4-Flash | low | 搜索要快，DS 响应最快 |
| librarian（文档查询） | DeepSeek-V4-Flash | low | 查文档类轻任务 |
| fixer（修复执行） | DeepSeek-V4-Flash | medium | 修 bug 需要一定推理；opencode 下 DS 有幻觉 API 风险，但 fixer 场景通常上下文明确，风险较低 |

> ⚠️ opencode 下 DeepSeek-V4-Flash 存在幻觉 API 问题（测评 66/C），fixer 角色仅在修复目标明确、上下文充分时使用；复杂重构仍应走 GLM-5.1。

#### 方案 B：opencode 原生 + 自定义 agent（按具体任务类型配置）

适合在项目的 `.opencode/agents/` 下手写 agent 配置的用户。这是我们项目里实际在用的配置：

| Agent | 模型 | 考量 |
|-------|------|------|
| commit-work（生成 commit message） | GLM-5.1 | 需要理解变更语义、遵循规范，用强模型 |
| code-builder（按方案开发） | GLM-5.1 | 核心编码任务，质量优先 |
| e2e-test-planner（E2E 测试计划） | GLM-5.1 | 规划类任务，需要思考能力 |
| frontend-lint-fixer（修 lint/类型错误） | DeepSeek-V4-Flash | 模式明确的机械修复，DS 响应快（另配 temperature 0.1） |
| unit-test-writer（写单元测试） | DeepSeek-V4-Flash | 结构化产出，速度优先（另配 temperature 0.2） |
| e2e-test-executor（Playwright 执行） | Qwen3-VL-30B-A3B-Instruct | 需要视觉能力理解页面截图 |

---

## 附录

### 1. llm-coding-benchmark 官方模型排行（v2 总榜）

以下为框架官方仓库 `docs/success_report.v2.md` 的 v2 总榜（2026-08-01 更新，Tier 线：A ≥ 83，B = 73-82，C = 51-72，D ≤ 50），可作为 CUCCAI 模型得分的参照系以及配置个人补充AI订阅源的参考。**加粗行**为个人订阅源可用的模型；标 ⚑ 的行为本文 CUCCAI 实测模型，按得分插入对应位置。opencode 行沿用官方 v2 审计流程评分，omp 行基于官方 audit scanner 数据 + rubric 评分（两者不可直接对比，仅作参照）：

| # | 模型 | 得分 | Tier | Harness | 耗时 |
|---:|---|---:|:---:|---|---|
| 1 | Claude Fable 5 | 96 | A | Claude Code | 45m |
| 2 | Claude Sonnet 5 | 95 | A | Claude Code | 58m |
| 2 | Claude Opus 5 | 95 | A | Claude Code | 1h18m |
| 2 | **Kimi K3** | **95** | **A** | Kimi CLI | 1h04m |
| 5 | GPT 5.6 Sol | 93 | A | Codex | 56m |
| 5 | Claude Opus 4.8 | 93 | A | Claude Code | 53m |
| 5 | GPT 5.6 Terra | 93 | A | Codex | 48m |
| 8 | **GLM 5.2** | **92** | **A** | opencode | 2h34m |
| 8 | Grok 4.5 | 92 | A | opencode | 18m |
| 8 | Kimi K2.5 | 92 | A | opencode | 43m |
| 11 | MiniMax M3 | 91 | A | opencode | 1h52m |
| 11 | Kimi K2.6 | 91 | A | opencode | 33m |
| 11 | Claude Opus 4.7 | 91 | A | Claude Code | 43m |
| 11 | GPT 5.6 Luna | 91 | A | Codex | 45m |
| 15 | Nex-N2-Pro | 88 | A | opencode | 8m |
| 15 | GPT 5.5 | 88 | A | Codex | 57m |
| 17 | Claude Sonnet 4.6 | 87 | A | Claude Code | 45m |
| 18 | GPT 5.4 | 86 | A | Codex | 1h06m |
| 18 | Kimi K2.7-Coding | 86 | A | Kimi CLI | 53m |
| 20 | ⚑ **GLM-5.1 (CUCCAI, omp)** | **84** | **A** | **omp** | **3h24m** |
| 20 | ⚑ **GLM-5.1 (CUCCAI, opencode)** | **84** | **A** | opencode | 3h08m |
| 20 | Step 3.7 Flash | 84 | A | opencode | 1h21m |
| 23 | Claude Opus 4.6 | 83 | A | Claude Code | 39m |
| 23 | GLM 5 | 83 | A | opencode | 31m |
| 25 | ⚑ **DeepSeek-V4-Flash (CUCCAI, omp)** | **82** | **B** | **omp** | **3h40m** |
| 25 | DeepSeek V4 Pro | 82 | B | opencode | 56m |
| 27 | **DeepSeek V4 Flash** | **80** | **B** | opencode | 36m |
| 28 | Gemini 3.5 Flash @ high | 79 | B | opencode | 15m |
| 29 | Qwen 3.6 Plus | 76 | B | opencode | 1h15m |
| 30 | MiMo V2.5 Pro | 73 | B | opencode | 22m |
| 31 | ⚑ **DeepSeek-V4-Flash (CUCCAI, opencode)** | **66** | **C** | opencode | 2h50m |
| 33 | Gemini 3.1 Pro | 62 | C | opencode | 7m |
| 34 | ⚑ **MiniMax-M2.5 (CUCCAI, opencode)** | **51** | **C** | opencode | 2h00m |
| 34 | Qwen3.7 Max | 51 | C | opencode | 41m |
| 36 | ⚑ **MiniMax-M2.5 (CUCCAI, omp)** | **37** | **D** | **omp** | **1h21m** |
| 37 | Step 3.5 Flash | 27 | D | opencode | 46m |
| 38 | Grok 4.3 | 18 | D | opencode | 1m |

对照参考：

* CUCCAI 模型有两个 harness 口径：**opencode** 为官方 v2 审计流程评分，**omp** 为 2026-08-22 使用 omp harness 重测 + 官方 audit scanner 数据 + rubric 8 维度评分。两者不可直接对比，但可反映同一模型在不同工具链下的表现差异。
* opencode 口径下 GLM-5.1 得 84 分、DeepSeek-V4-Flash 66 分、MiniMax-M2.5 51 分——DS 和 MiniMax 各有致命运行时 bug，"能完成构建"不等于"应用能用"。
* omp 重测后排名变化显著：**GLM-5.1 以 84 分保持 Tier A**；DeepSeek-V4-Flash 从 66 跃升至 **82 分（Tier B）**，RubyLLM API 使用完全正确（opencode 时的幻觉参数问题在 omp 下未复现），但测试零 mock 被扣分；MiniMax-M2.5 反降至 **37 分（Tier D）**，scanner 确认幻觉 API `RubyLLM::Client.new`（2 处）及 `fetch+innerHTML` 反模式。
* 官方 v1 榜中 Z.ai 版 GLM 5.1 仅 46 分（Tier C），框架官方测试的 GLM 5.1 得分低的原因可能来自原作者测试时 GLM-5.1 与 opencode 的兼容问题；CUCCAI 部署版实测明显更优。
* 国产模型中 Kimi K3 是目前最领先的（95 分，并列第 2），GLM 5.2 保持一贯水准（92 分）。原框架测试的 DeepSeek V4 Flash 可能是 beta 版本。

*测试日期：2026-07-22 / 2026-08-03 / 2026-08-04 / 2026-08-05(v2) / 2026-08-22(omp) | 测试框架：llm-coding-benchmark | 测试环境：CUCCAI 内网服务*

---

### 2. 上下文管理

> 关于上下文管理，推荐优先观看 [【Bilibili】Matt Pocock 演示：AI 辅助编程的高效工作流全流程](https://www.bilibili.com/video/BV1us5r6MEg6/?share_source=copy_web&vd_source=f813adbf3d46bf6eab56a809ba3dfe15) 00:04:30开始
>
> 演讲稿中文转录：[AI Engineer 2026 大会工作坊：Matt Pocock AI 辅助编程的完整生命周期与提示词工程实战](https://mp.weixin.qq.com/s/S5j30YnxqDVYfjAy5q3ViQ)

上下文管理涉及到两个方面：

**a) 上下文压缩（对话历史层面）**

对话变长后，需要把历史压缩成摘要再继续。Claude Code 自带动态上下文窗口管理；opencode 和 omp 都支持配置正确的上下文窗口大小后自动触发 compact。

**关键**：必须为每个模型配置**真实的上下文窗口大小**，否则工具无法正确判断何时触发压缩。CUCCAI 部署的模型实际窗口可能小于官方标称值（如 DeepSeek-V4-Flash 标称 1M 但实际约 128K），**且不可轻信服务端 API 返回的硬限制**——vLLM 等推理框架配置的 `max_total_tokens` 是服务端能接受的请求上限，不代表模型真能有效处理那个长度的上下文。实测案例：

| 模型 | API 返回的硬限制 | 设置的 contextWindow | 实际表现 |
|------|:---------------:|:-------------------:|---------|
| DeepSeek-V4-Flash | `max_total_tokens=204,800` | 200,000 | ~145K (72.8%) 即卡住，回退 128K 后稳定 |
| GLM-5.1 | `max_context_length=202,752` | 200,000 | 概率同上，同步回退 128K 预防 |

建议对每个模型做边界探测：逐步增大 contextWindow，观测模型在上下文膨胀后是否出现停顿、乱码或忘记前后文的现象，取稳定运行的 **75-85% 档位**作为实际配置值。

| 工具     | 配置位置                                                     | 关键字段                 |
| -------- | ------------------------------------------------------------ | ------------------------ |
| opencode | `~/.opencode.json` → `provider.cuccai.models.<model>.limit.context` | `context` 窗口 token 数  |
| omp      | `~/.omp/agent/models.yml` → `providers.cuccai.models[].contextWindow` | `contextWindow` token 数 |

**b) 任务拆分与多智能体调度（工程层面）**

单个会话做完整项目容易撑爆上下文。把任务拆给多个 subagent（每个 agent 独立上下文）是根本解法。

上下文管理的作用不只是让模型表现更稳——**在恰当的任务配置适合的模型，还能同时节省时间和 token 用量**：重活给强模型一次做对，轻活给快模型低成本跑完，避免所有任务都挤在一个超长会话里反复重试。

一旦引入多 agent，就引出了下一个问题：**每个角色该配哪个模型？** 我们在结论与配置参考里将进行推荐

---

### 3. OMP 详细配置

#### 模型角色配置

```yaml
# ~/.omp/agent/config.yml
modelRoles:
  default: kimi-code/kimi-for-coding   # 日常对话默认
  slow: cuccai/GLM-5.1                  # 深度思考/规划
  smol: cuccai/DeepSeek-V4-Flash        # 轻量快速任务
  plan: kimi-code/k3-256k               # 方案设计
  commit: cuccai/DeepSeek-V4-Flash      # commit message 生成
  vision: cuccai/Qwen3-VL-30B-A3B-Instruct  # 视觉理解
  designer: kimi-code/k3-256k           # UI 设计
  tiny: cuccai/DeepSeek-V4-Flash        # 极轻量
  task: cuccai/DeepSeek-V4-Flash        # subagent 执行
  advisor: cuccai/GLM-5.1               # 顾问/难题兜底

task:
  agentModelOverrides:
    task: "@slow"          # task subagent 用 slow 角色（GLM-5.1）
    scout: "@smol"         # scout subagent 用 smol 角色（DS-V4-Flash）

compaction:
  methodOrder:
    - snapcompact          # 优先 snapcompact 压缩
    - remote               # 远端压缩
    - soft                 # 软压缩兜底
```

#### CUCCAI 模型定义

```yaml
# ~/.omp/agent/models.yml
providers:
  cuccai:
    baseUrl: http://10.186.2.176:10010/CUCCAI-llm-hub/
    api: openai-completions
    apiKey: <YOUR-API-KEY>
    models:
      - id: DeepSeek-V4-Flash
        name: DeepSeek-V4-Flash
        contextWindow: 131072     # API 报 204800 但实测 ~145K 卡住，取 128K
        maxTokens: 100000
        input: [text]
      - id: GLM-5.1
        name: GLM-5.1
        contextWindow: 131072     # API 报 202752，同步回退 128K 预防
        maxTokens: 32768
        input: [text]
      - id: MiniMax-M2.5         # ⚠️ v2 测评 Tier C/D，不推荐用于编码任务
        name: MiniMax-M2.5
        contextWindow: 180224
        maxTokens: 24576
        input: [text]
      - id: Qwen3-VL-30B-A3B-Instruct
        name: Qwen3-VL-30B-A3B-Instruct
        input: [text, image]
```

#### 自定义 Agent 示例

```yaml
# ~/.omp/agent/agents/commit-work.md
---
name: commit-work
description: 提交代码。调用时传入变更文件列表和内容摘要，agent 直接生成 commit message 并提交。
model: ["@smol"]
thinkingLevel: medium
tools: [read, bash, grep, edit, yield]
---
```
---

## 关系

- **延伸**：[CUCCAI 编码模型测评 v4](CUCCAI 编码模型测评 v4.md)
- **相关产品**：[OMP](../../10_交互层-Agent 产品与工具/CLI+TUI/OMP/OMP.md)
- **相关产品**：[OpenCode](../../10_交互层-Agent 产品与工具/CLI+TUI/OpenCode/OpenCode.md)
