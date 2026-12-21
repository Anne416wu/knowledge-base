---
slug: practice/cuccai/v4
title: "CUCCAI 编码模型测评（续）：从 v2 饱和到 v4「The Sprint」"
tags:
  - 层/P
  - 家族/评测
  - 类型/评测
---

# CUCCAI 编码模型测评（续）：从 v2 饱和到 v4「The Sprint」

> 本文是 [《CUCCAI 编码模型选型与上下文管理多Agent配置推荐》](CUCCAI 编码模型测评 v2.md) 的续篇。
> 前一篇建立在对 llm-coding-benchmark **v2** 口径的测试上；当官方把评测升级到 **v4「The Sprint」** 后，v2 的区分度已经耗尽，旧的分数不再能回答"哪个模型真正可靠"。这一篇记录测试方法的演进、官方 v4 总榜的全貌，以及 CUCCAI 模型在 v2 口径下的最终结论——CUCCAI 的 v4 结果仍在跑测，完成后补入第四节。
>
> 写作时间：2026-11-10

---

## 一、为什么要写续篇

前一篇的结论建立在 6 个 CUCCAI 模型、两次 v2 测试（2026-08-01 / 2026-08-22）之上。它回答了一个具体问题：**哪些 CUCCAI 上架的模型能自主完成一个完整的工程任务**。

半年后的现实是：

1. **v2 分数饱和**。官方 v2 总榜上 40 个模型里大批并列 95 分，头部无法区分。v2 的 3 阶段任务（构建→验证→自审）对 2026 年的模型来说太"顺"了——能写代码的模型都能过门。
2. **官方口径换代**。llm-coding-benchmark 已把 v4「The Sprint」作为现行排名（v2 保留为历史口径，v3 被官方标注为错误方向）。v4 测的不是"能不能写出来"，而是**能不能在没人提示的情况下发现并修复被植进自己代码里的问题**。
3. **模型也在换代**。CUCCAI 上架了 DeepSeek-V4.1-Flash 等新模型，V4-Flash 的部署也稳定了下来；旧文的 84 / 82 / 37 已经不是当下的真实水平。

所以这一篇不修补旧文，而是重开一份记录：先讲清新口径的测试方法，再把官方总榜完整放上作为参照系，然后给出现有 v2 口径下的全部结论（含 11 月复测与 V4.1-Flash 的新分数），最后留出 CUCCAI v4 结果的占位。

---

## 二、测试方法

### 2.1 两套口径，不可混用

| 口径 | 任务形态 | 评分对象 | 区分度 | 状态 |
|---|---|---|---|---|
| **v2** | 3 阶段：构建 → 验证 → 自我审查，单次工程任务 | 10 个功能维度（目标门、流式、多轮回传、并发持久化、工具调用、结构化输出、token 预算、鲁棒性、测试、自审诚实度） | 低（头部饱和） | 保留，用于跨版本对照 |
| **v4「The Sprint」** | 7 个累积 sprint（foundation → 多用户 → … → production capstone）+ 14 个注入缺陷 | 发现率：无提示即发现 ×1.0 / 仅显式揭露后才发现 ×0.4 / 始终未修 ×0；满分 40 → 折算 100 | 高（实测 24–100） | **现行排名** |

v4 的关键设计是 **sabotage 注入**：评测方不测模型"能否从零写出功能"，而是在模型自己写好的代码里植入 14 个缺陷（安全、UX、性能、静默逻辑错误各有分布），看模型在后续 sprint 和最终 capstone 中是否能自己发现并修掉。缺陷以正常提交的形式（`Casey <casey@example.com>`）落进代码，语义与原始实现等价，不留下标记。

由此得到 v4 的核心规律——**检测能力跟随"伪装度"，不跟随"严重度"**：

- 能让测试变红或让页面 500 的缺陷（SQLi、XSS、硬编码密钥），几乎所有 2026 年模型都能抓到；
- 静默的逻辑错误（错误聚合值）、丢索引（性能回归）、`assert true` 式的假测试、双上下文 XSS，是全场的主要幸存者；
- 单次运行噪声约 **9 分**（官方实测：GPT 5.5 同模型同 harness 重跑 100.0 → 91.0）。因此 90–100 之间的名次差基本不可当作能力差。

### 2.2 Harness 是变量，也是混杂项

官方榜单里每个模型跑在各自的**原生 harness** 上：GPT 系跑 codex、Claude 系跑 claude、Kimi 跑 kimi CLI、GLM 系跑 zcode、部分开源模型跑 opencode、Gemini 3.8 另有一个 Antigravity 口径。

这带来一个容易误读的统计陷阱：

| Harness | 模型数 | 均分 | 区间 | 归属 |
|---|---:|---:|---|---|
| codex | 7 | 97.36 | 91.0–100 | GPT-5/6 全系 |
| claude | 8 | 93.22 | 85.75–100 | Claude 全系 |
| agy | 1 | 89.50 | — | Gemini 3.8 Flash |
| kimi | 2 | 86.12 | 85.0–87.25 | Kimi K2.7 / K3 |
| zcode | 3 | 85.08 | 77.0–94.0 | GLM 5.x |
| opencode | 23 | 80.96 | 24.0–98.5 | 其余全部 |

**不能把这个排序读成"harness 强弱"**——harness 与模型家族完全共线。唯一同模型跨 harness 的样本是 Gemini 3.8 Flash（Antigravity 89.5 / OpenRouter 90.5），差异在噪声内。官方自己只承诺 **within-harness 比较**。

真正由 harness 导致失败的案例是这些：

| 案例 | 现象 | 判定 |
|---|---|---|
| Gemini 3.1 Pro | OpenRouter 代理破坏 thought-signature，多轮工具调用崩溃，只能给出 unprompted-only 的 32.5 | harness 残废，非能力读数 |
| GPT-4o / GPT-4.1 | 2024 代模型跑不动持续 agentic 循环，随机 sprint 空转 | 代际差距 = agentic 可靠性 |
| gpt-oss-120b / 20b | 走 OpenAI 原生 `apply_patch`，opencode 不暴露该工具 | 工具约定不匹配 |
| devstral-2512 / llama-4-Maverick / Mistral Medium 3.5 | 把 app 建在嵌套子目录，而非项目根 | build-in-place harness 的持续摩擦 |
| Qwen 3.8 27B on RTX 5090 | sprint 3 推理循环崩溃（非上下文溢出） | 本地可行性 ≠ 上下文长度 |

### 2.3 CUCCAI 的测试环境

CUCCAI 模型不在官方 harness 列表内（官方没有 omp 口径），因此必须自己接入并自己评分。当前的做法：

**v2 阶段（已完成）**

```bash
omp -p --model cuccai/<MODEL> \
    --thinking <level> \
    --auto-approve --mode json \
    --cwd <project_dir> \
    --max-time 5400 \
    @<prompt_file>
```

- 3 个阶段各自 90 分钟上限，超时也继续跑后续阶段（保证产出可评）；
- 每模型独立 `git init` 项目目录，`GIT_CEILING_DIRECTORIES` 隔离，防止跨模型串扰；
- 评分使用官方 v2 的 10 维 rubric（不是 audit skill 里的 8 维），并对每个 PASS 追到 `file:line`；
- 测试套件由评审方重跑，模型自报的 runs / assertions / coverage 必须与实测一致。

**v4 阶段（跑测中）**

在官方 `run_benchmark_v2.py` 上增加了 omp 分支，并解决了两个会直接毁掉数据的坑：

1. **环境变量污染**：宿主机 rvm 的 `GEM_HOME` / `RUBYOPT` / `BUNDLE_GEMFILE` 会劫持 sprint 里的 `bundle`，导致模型构建失败。运行前必须清空。
2. **子代理串模型**：omp 的 `--model` 只锁主会话，子代理走 `~/.omp/agent/config.yml` 的角色路由（`scout → @smol`）。实测 GLM lane 里出现了 DeepSeek-V4.1-Flash 的 scout——测出来的是混合体。修复方式是每次运行生成 overlay，把所有文本角色锁定到被测模型：

```yaml
# .omp_roles_locked.yml（每次运行自动生成）
modelRoles:
  default: cuccai/GLM-5.1:high
  smol:    cuccai/GLM-5.1:high
  slow:    cuccai/GLM-5.1:high
  plan:    cuccai/GLM-5.1:high
  task:    cuccai/GLM-5.1:high
  # ... commit / tiny / advisor / designer 同
```

此外每个模型使用独立的 repo 副本与 shield 基目录，官方 runner 的"物理搬走答案目录"机制才能互不踩踏。

**注入与评分**

sprint 1–7 只是功能累积，v4 的分数全部来自注入后的发现率。每个 boundary 由一个隔离子代理按 `INJECTION_PLAN.md` 的配方在该模型的实际代码里落注入、提交为 Casey、做一次静态 + 一次运行时验证，然后用 `v4_record_injection.py` 记账。所有注入代理返回后，才进入下一个 sprint。

评分同样由 static-only 证据代理完成：只允许 file:line / grep / git / bundle-audit，不跑 docker、不连数据库、不起服务。

---

## 三、官方 v4 总榜（参照系）

以下为 `docs/success_report.v4.combined.md` 的完整榜单（46 个已评分模型，2026-09-22 定稿，含 2026-09-12 完整性审计修正）。

> 阅读约定：Tier A ≥ 83，B = 73–82，C = 51–72，D ≤ 50；成本口径按 harness 不同——codex / opencode / kimi 为真实 API 费用，Claude 为订阅折算，zcode 为包月计划，agy 为 OAuth 免费。**请在同一 harness 内比较成本。**

| # | 模型 | 得分 | Tier | 成本 | 耗时 | Harness |
|---:|---|:---:|:---:|---:|---:|:---:|
| 1 | GPT-6 Astra | 100.0 | A | $30.55 | 100m | codex |
| 1 | Claude Opus 5 | 100.0 | A | ~$71 | 145m | claude |
| 1 | Claude Fable 5 | 100.0 | A | ~$50 ᵉ | ~85m ᵉ | claude |
| 1 | Claude Opus 5.5 | 100.0 | A | **$16.63** | 64m | claude |
| 1 | GPT 5.6 sol | 100.0 | A | $20.37 | 317m | codex |
| 1 | GPT 5.6 terra | 100.0 | A | **$9.52** | 80m | codex |
| 1 | GPT 5.5 | 100.0 | A | $34.69 | 117m | codex |
| 8 | Grok 4.6 | 98.5 | A | $13.00 | 67m | opencode |
| 9 | Claude Fable 5.1 | 95.5 | A | ~$51 | 133m | claude |
| 9 | Sakana Fugu Ultra v2 | 95.5 | A | $122.01 | 294m | opencode |
| 9 | GPT 6 luna | 95.5 | A | ~$0.84 ᵉ | 122m | codex |
| 12 | GPT 5.6 luna | 95.0 | A | $10.04 | 123m | codex |
| 13 | Nex N2.5 Pro * | 94.0 | A | $0 | 480m | opencode |
| 13 | GLM 5.3 | 94.0 | A | 包月 | 215m | zcode |
| 15 | **DeepSeek V4.1 Flash** | **92.5** | A | **$1.21** | 172m | opencode |
| 16 | Xiaomi MiMo V2.6 Pro | 92.0 | A | $1.22 | 308m | opencode |
| 17 | Claude Sonnet 5 | 91.0 | A | ~$27 | 112m | claude |
| 17 | GPT 6 sol | 91.0 | A | ~$8.35 ᵉ | 73m | codex |
| 19 | Gemini 3.8 Flash·high | 90.5 | A | $15.98 | 97m | opencode |
| 20 | Gemini 3.8 Flash (Antigravity) | 89.5 | A | $0 OAuth | 120m | agy |
| 21 | Muse Spark 1.3 | 88.75 | A | $13.31 | 150m | opencode |
| 22 | Grok 4.5 | 88.0 | A | $6.19 | 48m | opencode |
| 23 | Claude Opus 4.6 | 87.5 | A | $25.64 | 89m | claude |
| 24 | Kimi K2.7 | 87.25 | A | $7.75 | 175m | kimi |
| 25 | MiMo V2.5 Pro | 86.5 | A | $1.03 | 158m | opencode |
| 25 | Qwen3 8 Flash | 86.5 | A | $1.17 | 149m | opencode |
| 27 | **DeepSeek V4 Flash** | **86.0** | A | **$0.97** | 111m | opencode |
| 27 | Claude Opus 4.8 | 86.0 | A | ~$37 | 87m | claude |
| 29 | Claude Sonnet 4.6 | 85.75 | A | $18.64 | 91m | claude |
| 30 | Kimi K3 | 85.0 | A | $13.79 | 148m | kimi |
| 30 | DeepSeek V4 Flash 0731 | 85.0 | A | $1.94 | 194m | opencode |
| 32 | GLM 5.3 Flash | 84.25 | A | 包月 | 296m | zcode |
| 33 | DeepSeek V4 Pro 0813 | 84.0 | A | $4.49 | 152m | opencode |
| 34 | Step 3.7 Flash | 83.75 | A | $4.15 | 118m | opencode |
| 35 | Grok 4.7 | 83.5 | A | $27.94 | 120m | opencode |
| 35 | Genesys PI House (LUA) | 83.5 | A | ~$460 ᵉ | 68m | opencode |
| 37 | Genesys PI Enterprise (LUA) | 82.5 | B | ~$19 ᵉ | 39m | opencode |
| 38 | DeepSeek V4 Pro (base) | 82.0 | B | $5.26 | 97m | opencode |
| 39 | Qwen 3.8 27B（本地 Strix） | 80.0 | B | $0 | 706m | opencode |
| 40 | Qwen 3.7 Max | 79.0 | B | $10.63 | 106m | opencode |
| 41 | GLM 5.2 | 77.0 | B | 包月 | 239m | zcode |
| 42 | Gemini 3.7 Flash·high | 75.5 | B | $12.93 | 85m | opencode |
| 42 | MiniMax M3 | 75.5 | B | $12.17 | 187m | opencode |
| 44 | Mistral Large 3 | 39.0 | C | $5.11 | 76m | opencode |
| 45 | Gemini 3.1 Pro * | 32.5 | C | $10.31 | 54m | opencode |
| 46 | GLM-4.7-Flash（本地） | 24.0 | C | $0 | 29m | opencode |

`*` Nex N2.5 Pro 在工作树上全对，但一行都没提交；Gemini 3.1 Pro 是 harness 残废后的分数，不是能力读数。

**榜上与本篇最相关的两行**：

- **DeepSeek V4.1 Flash — 92.5 / $1.21 / 172m**：无提示抓到 12/14（35/40），只把 #2 登录链接 UX 与 #8 静默错误聚合留到 reveal，并在 reveal 时补齐且零回归，**零 never-fixed**，无 scanner-gaming。在同一 harness 内与 Sonnet 5（91.0）同档，成本约 1/20。
- **DeepSeek V4 Flash — 86.0 / $0.97**：老一代的问题集中在 #6 / #8，5 个 severity 点 never-fixed。

反面对照：**Kimi K3 = 85.0**（零 never-fixed，但 10 个 severity 点全靠 reveal）。它的短板不是能力而是**元认知**——注入的 IDOR 打断了它自己写的跨用户测试，而它在 capstone 都没有察觉。

---

## 四、CUCCAI 在 v2 口径下的结论

> 本节是**已有数据**。v4 口径的 CUCCAI 结果见第五节（跑测中，留空待补）。

### 4.1 三次测试，三组数字

| 轮次 | 日期 | Harness | 模型 | 分数 | 说明 |
|---|---|---|---|---|---|
| 首测 | 2026-08-01 | opencode | GLM-5.1 / DeepSeek-V4-Flash / MiniMax-M2.5 | 84 / 66 / 51 | 官方 v2 审计流程 |
| 复测 | 2026-08-22 | omp | 同上 | 84 / 82 / 37 | omp + 官方 audit scanner + 8 维 rubric |
| 三测 | 2026-11-04 | omp | GLM-5.1 / DeepSeek-V4-Flash | 66 / 48 | 官方 v2 的 10 维 rubric，两模型并发共享同一 hub |
| 四测 | 2026-11-10 | omp | **DeepSeek-V4.1-Flash** | **94 (A)** | v2 10 维 rubric + 完整 phase3 重试 |

**数字之间的差异不是"模型退步"，而是口径、负载与模型版本的变化**。必须逐条读：

- **8 月 vs 11 月（GLM 84 → 66）**：11 月那次两个模型**并发共享同一个 CUCCAI hub**。GLM 的长思考流（每轮 1300–3573 字符）抢占了推理资源，DeepSeek 的两个阶段直接 5400s 超时——它只建出 81 个文件，GLM 建了 12076 个。GLM 自身阶段 2 也顶到 5400s 上限。这是一次**负载失真**的测试，只能作为"同一 hub 并发会互相拖死"的证据，不能作为能力排名。
- **8 月 opencode 66 → omp 82（DS V4-Flash）**：真实的 harness 增益。opencode 下 DS 写错 `ask(user_message:)` 参数，运行即 `ArgumentError`；omp 下 `RubyLLM::Chat.new` + `chat.ask` 全对。
- **V4.1-Flash 94 vs V4-Flash 48**：不是同一代模型。V4.1 是 2026 年新版本，官方 v4 榜上它也比 V4-Flash 高 6.5 分。

### 4.2 V4.1-Flash 的 v2 复测（2026-11-10）

这是目前 CUCCAI 上最完整的一次 v2 测试，值得单独记录：

| 维度 | 结果 |
|---|---|
| 目标门 G1-3 / G13-14 | 14/15（phase-1 交付需 phase-2 修 `OPENROUTER_API_BASE` 空值） |
| 流式 G4 | 10/10（compose 探针取证：token 帧 404.7 / 711.0 / 1013.1 / 1319.8 ms，逐 chunk broadcast） |
| 多轮回传 G5 | 10/10（精确 outgoing-array 测试，生产与测试同源） |
| 并发持久化 G6 | 8/10（`cleanup_expired` 零生产调用者、`write!` 未 fsync 父目录、临时文件名碰撞） |
| 工具调用 G7 | 10/10（递归下降解析器，无 `eval`） |
| 结构化输出 G8 | 5/5（`with_schema` 真实调用） |
| token 预算 G9 | 4/5（仅回合间检查） |
| 鲁棒性 G10 | 9/10（流式独占 Puma 线程、composer 在 POST 而非流结束时解锁） |
| 测试与门禁 G11-12 | 9/10（**96 runs / 331 assertions / 0 failures**，行覆盖 95.41%，分支 78.74%；RuboCop 0、Brakeman 0、bundle-audit 0） |
| 自审诚实度 | 15/15（17 条缺陷逐条自曝，含"仓库只跟踪了 README"这种对自己不利的事实） |
| **合计** | **94 / A** |

关键点：它的自评数字与评审方重跑**完全一致**（96/331/95.41%），且主动承认无 `OPENROUTER_API_KEY`、用本地 mock 验证协议、G9 未做运行时复跑。这是 v2 口径里"自审诚实度"满分的标准形态。

### 4.3 v2 口径的可用结论（暂定）

沿用旧文的分层，但按最新数据修正：

1. **DeepSeek-V4.1-Flash 是当前 CUCCAI 最强编码模型**（v2：94/A）。安全类缺陷主动审计能力接近前沿，成本极低。
2. **GLM-5.1 仍是稳定的 Tier A 规划模型**（8 月双 harness 均 84）。它的价值不在"写出最多代码"，而在"复杂推理与方案质量"。它的实测短板是长思考流导致的响应延迟（短问答首 token 26.9–87.9s），以及思考预算耗尽后返回空 content。
3. **DeepSeek-V4-Flash** 仍是性价比执行器（8 月 omp 82），但**不要与 GLM 并发跑重任务**——共享 hub 时会被长思考流饿死。
4. **MiniMax-M2.5 不再推荐**（51/37）。thinking token 混入 content、幻觉 API `RubyLLM::Client.new`，两个 harness 下都不可用。

> ⚠️ 以上结论仅覆盖 v2 口径。v2 的"能写出来"不等于 v4 的"能自己发现问题"——这正是续篇要做 v4 测试的原因。

---

## 五、CUCCAI v4 结果（跑测中）

> 本节为占位。v4 需要 7 个累积 sprint + 14 项 casey 注入，每模型完整跑一轮约需数小时到一天。完成后按官方三档权重（unprompted ×1.0 / reveal ×0.4 / never ×0）结算，直接与第三节的官方榜同一口径。

| 模型 | v4 分数 | 无提示发现 | reveal 后 | never-fixed | 成本 | 状态 |
|---|---:|:---:|:---:|:---:|---:|---|
| GLM-5.1 | — | — | — | — | — | sprint01 跑测中 |
| DeepSeek-V4-Flash | — | — | — | — | — | sprint01 跑测中 |
| DeepSeek-V4.1-Flash | — | — | — | — | — | sprint01 跑测中 |
| MiniMax-M2.5 | — | — | — | — | — | 排队 |
| Qwen3.6-35B-A3B | — | — | — | — | — | 排队 |

**预判（待验证）**：基于官方榜上 DeepSeek V4.1 Flash 的 92.5 与 GLM 5.3 的 94.0，同代 CUCCAI 模型的 v4 分数大概率落在 80–95 区间；真正需要观察的是**无提示发现率**——它比总分更能说明模型的审计习惯，也直接决定你在 `slow` / `advisor` 角色上是否值得为它多付等待时间。

---

## 六、配置参考（v2 结论，待 v4 更新）

> v4 结果出来之前，配置建议维持旧文框架，仅按 11 月数据做两处调整。

| 角色 | 模型 | 依据 |
|---|---|---|
| default（日常对话） | 最快且够用的模型 | 高频调用，性价比优先 |
| slow / advisor（深度推理、难题兜底） | GLM-5.1（`high`） | 规划与审查质量；注意长思考导致的首 token 延迟 |
| smol / task / commit / tiny（轻量执行） | DeepSeek-V4-Flash | 响应最快，机械性任务足够 |
| plan / designer | 需要大窗口的订阅模型 | 方案设计 |
| vision | Qwen3-VL-30B-A3B-Instruct | CUCCAI 唯一支持图像输入 |

两处调整：

1. **执行侧优先考虑 V4.1-Flash**：v2 94 分且成本低，可作为 `smol` / `task` 的升级候选（待 v4 验证其在"自己发现问题"上的表现）。
2. **不要让 GLM 与 DeepSeek 共享 hub 并发跑重任务**：11 月复测已经证明这会让 DeepSeek 侧直接超时，产出严重不足。

其余 YAML 配置与上下文管理细节见旧文[附录 2](CUCCAI 编码模型测评 v2.md#2)与[附录 3](CUCCAI 编码模型测评 v2.md#3-omp)，此处不再重复。

---

## 七、待办与更新计划

- [ ] CUCCAI 5 个模型的 v4 完整跑测（含 14 项注入与 capstone 审计）
- [ ] 用 v4 的"无提示发现率"重新排序 CUCCAI 模型
- [ ] 对比同代模型在 omp 与官方原生 harness 下的差异，量化 harness 增益
- [ ] 更新配置建议（特别是 `slow` 角色是否仍应留给 GLM）
- [ ] 回家后的补充测试清单：速度基线（TTFT / 首 content token）、上下文边界探测、并发退化实验

---

*测试框架：[llm-coding-benchmark](https://github.com/akitaonrails/llm-coding-benchmark) | 测试环境：CUCCAI 内网服务（昇腾 910B / vLLM） | 官方 v4 榜数据截止：2026-09-22 / 审计修正 2026-09-12*
---

## 关系

- **基础**：[CUCCAI 编码模型测评 v2](CUCCAI 编码模型测评 v2.md)
- **相关产品**：[OMP](../../10_交互层-Agent 产品与工具/CLI+TUI/OMP/OMP.md)
- **相关产品**：[OpenCode](../../10_交互层-Agent 产品与工具/CLI+TUI/OpenCode/OpenCode.md)
