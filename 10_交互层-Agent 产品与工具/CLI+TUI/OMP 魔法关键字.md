---
slug: l1/cli-tui/omp-magic
title: "Oh My Pi 魔法关键字：ultrathink / orchestrate / workflowz"
tags:
  - 层/L1
  - 家族/Pi
  - 类型/机制
---

# Oh My Pi 魔法关键字：ultrathink / orchestrate / workflowz

> 本系列第一篇。问答式沉淀，记录 omp 日常使用中的真实问题与解法。

---

## 一句话对比

| | ultrathink | orchestrate | workflowz |
|---|---|---|---|
| **解决的问题** | 复杂问题需要 agent 深度推理，而不是读完就交差 | 有明确工作列表但 agent 总自己干，不懂并行扇出给 subagent | subagent 之间不能传数据，需要精确控制上下文和工作流 |
| **底层机制** | 提升 thinking effort + 多步推理提示 | `task` 工具批量扇出，subagent 互不通信 | eval kernel 的 `agent()` / `workpool()` API，变量直接传结果 |
| **生命周期** | 当前回合 | 当前回合 | 当前回合 |
| **依赖** | 无 | 需要 `task` 工具 | 需要 `task` + `eval` |
| **适合场景** | bug 分析、架构设计、数学/逻辑问题 | 多个独立文件并行修改、已知结构的大任务拆分 | 多阶段工作流（调研→规划→实现）、对抗审查、有数据依赖的协作 |
| **社区状态** | 稳定 | 正在评估合并到 workflowz | 推荐使用 |

---

## 解决了什么问题

用 omp 写代码时，你可能会遇到这些情况：

- 派了 subagent，结果它读两行就交差了，没有深入推理
- 问 agent "重构这个模块"，它就真的自己一行一行改，没有拆成并行任务
- 派了多个 subagent 各自调查，结果它们的结果没法组合，main agent 得自己拼

魔法关键字就是解决这些问题的——**一句词告诉 agent 这次要用什么风格干活**。

不是关掉某个能力，而是在 system prompt 里注入一段隐藏指令，引导 agent 的行为方向。

---

## 三个关键字

### ultrathink

**触发场景**：需要 agent 深入推理。bug 分析、架构设计、复杂逻辑判断。

在 prompt 里写入 `ultrathink`，agent 会花更多 token 思考，减少过早行动的倾向。

```
ultrathink 分析这个内存泄漏的根因
```

---

### orchestrate

> 注意：根据社区讨论（#7963），orchestrate 和 workflowz 正在评估合并。对于新用户，优先推荐 workflowz。

**触发场景**：有一个明确的任务列表需要并行执行。

orchestrate 的核心规则：

- 最大化并行，绝不一次只派一个 subagent
- 每个 task 必须自包含，subagent 之间不共享上下文
- 拆解 → 并行派发 → 验证 → 推进，严格按这个流程走
- 反模式：自己做，而不是扇出

```
orchestrate 对 src/auth.ts 做安全审查，关注认证和鉴权
```

orchestrate 适合已知结构、可以独立切分的并行任务。但它的限制也很明确——subagent 之间无法直接交流数据，context 传递全靠主 agent 写的字符串字段。

---

### workflowz

**触发场景**：需要多阶段协作，subagent 之间有数据依赖。

workflowz 是三个关键字中最灵活的一个。它引导 agent 使用 eval 内核的 Python/JS API 来编排 subagent：

```python
# 调研阶段
h1 = agent("调研方案 A 的可行性")
h2 = agent("调研方案 B 的可行性")
results = wait([h1, h2])

# 规划阶段 —— results 变量直接传递
plan = agent(f"基于调研结果制定方案: {results}")
```

workflowz 内置了多种编排模式：

- **对抗验证**：每个断言一个 REFUTE 任务，保留有证据支持的
- **多视角审查**：正确性 / 安全 / 性能分拆独立项
- **评审团**：pool 提案，再 pool 打分
- **循环至干涸**：pool 运行时持续推入新发现

```
workflowz 做对抗审查，关注认证、鉴权、数据校验
```

对于实现任务，workflowz 同样适用：用 `workpool()` 派 subagent 写代码，主 agent 只做拆解和验证。

---

## 选型建议

**对简单任务或普通模型**：

如果只有 `ultrathink` 和 `orchestrate`，选 `ultrathink` 让模型深入思考就够了，它能自己做 delegate。

**复杂任务的编排实现，对强模型（kimi k3、GLM 5.3）用户**：

优先 workflowz。它比 orchestrate 更灵活，eval kernel 路径在上下文传递、结果整合、编排灵活性上都更好。`orchestrate` 的规则对强模型来说是约束。

**整体简化规则**：

- 深入分析 → `ultrathink`
- 多 agent 协作（审查/调研/实现） → `workflowz`
- `orchestrate` 暂时保留，但社区已经在讨论合并到 workflowz

---

## 配置

所有关键字默认开启。如果需要关闭：

```bash
omp config set magicKeywords.workflow false
omp config set magicKeywords.ultrathink false
omp config set magicKeywords.orchestrate false
```

每个关键字在当前回合生效，不会影响后续对话。

---

## 注意事项

- 关键字必须小写，`Orchestrate` 不触发
- 必须是独立单词，`orchestrated` 不触发
- 关键字高亮提示仅在你输入时可见，发送后不显示

---

## 参考

- [omp magic-keywords.md](https://github.com/can1357/oh-my-pi/blob/main/docs/magic-keywords.md)
- [Issue #7963 — 合并 orchestrate、workflowz、vibe 评估](https://github.com/can1357/oh-my-pi/issues/7963)
- [learnspace 源码解析](https://learnspace.work/posts/omp/10-magic-keywords/)
---

## 关系

- **家族**：[Pi 家族](Pi 家族.md)
- **基础**：[OMP](OMP.md)
- **相关实践**：[使用经验沉淀](../../40_场景实战/工具/OMP/使用经验沉淀.md)
- **依赖**：[子代理与并行](../../30_原子层-可复用技能/L1交互技能/子代理与并行.md)
- **依赖**：[多代理编排](../../30_原子层-可复用技能/L2约束技能/多代理编排.md)
