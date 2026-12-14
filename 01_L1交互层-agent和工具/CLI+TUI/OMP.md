---
slug: l1/cli-tui/omp
title: OMP（Oh My Pi）
tags:
  - 层/L1
  - 家族/Pi
  - 类型/产品
---

# OMP（Oh My Pi）

> OMP 不是与 Pi 并列的新产品，而是 **Pi 生态的发行版/扩展**：保留 Pi 的极简内核与 hooks，在其上补齐 subagent、memory、skills、编排、状态栏和通知等工程能力。

## 谱系

```text
Pi（极简 harness）
  ├─ 4 工具核心：read / write / edit / bash
  ├─ ~200 token system prompt
  └─ 25+ TypeScript hooks
        │
        ▼
OMP（oh-my-pi）
  ├─ 独立 `omp` CLI
  ├─ Agent Hub / task / eval kernel
  ├─ memory + autolearn + advisor
  ├─ magic keywords / statusline / 日志与通知
  └─ 面向日常工程任务的发行版配置
```

## 与 Pi 的差异

| 能力 | Pi | OMP |
|---|---|---|
| 定位 | 可编程的极简平台 | 可直接用于日常工程的发行版 |
| 多 Agent | 需自行用 hooks 构建 | Agent Hub、`task`、`eval` kernel |
| 记忆 | 由用户扩展 | `memory.backend` + `autolearn` |
| 审查 | 自行编排 | advisor / reviewer / security-reviewer |
| 状态栏 | hooks 自定义 | `statusLine` 配置 |
| 通知/日志 | 自行扩展 | 内置通知、会话标题、工作日志链路 |

## 日常入口

- `omp`：启动主会话；模型/agent 可用 `@slow`、`@smol` 等别名。
- `Alt+A`：打开 Agent Hub，查看/steer/kill/park 子代理。
- `task`：批量扇出子代理；`context` 是子代理能看到的全部父会话信息。
- `eval` kernel：用 `agent()` / `workpool()` 写确定性编排。
- `local://`：跨会话/子代理传文件与上下文。

## 关键配置主题

| 主题 | 常用项 | 说明 |
|---|---|---|
| 编辑 | `edit.mode=replace` | 减少补丁式编辑的匹配失败 |
| 工具格式 | `tools.format=xml` | 与部分模型的 tool call 稳定性相关 |
| 压缩 | `compaction.methodOrder` | snapcompact → shake → soft 的空闲压缩顺序 |
| 记忆 | `memory.backend=local` + `autolearn` | 本地记忆 + 自动沉淀 |
| 审查 | advisor（如 GLM 5.1） | 重要变更的第二双眼睛 |
| 状态栏 | `statusLine` | 左模型/模式/路径/Git，右上下文/token/成本/状态 |

## 读法

1. 先看 [Pi](Pi.md) 的极简内核和 hooks。
2. 再看本页的能力边界。
3. 机制深潜：[OMP 魔法关键字](OMP%20魔法关键字.md)、[Kimi 配额 Footer](OMP%20Kimi%20Footer.md)。
4. 长期实践：[使用经验沉淀](../../04_场景实战/Pi-OMP/使用经验沉淀.md)。
5. 自动化案例：[工作日志自动化](../../04_场景实战/Pi-OMP/工作日志自动化.md)。
6. 通知链路：[Rex + Bark](../../L0_环境与基础设施/终端与 Shell/Rex%20+%20Bark.md)。

## 关系

- **家族**：[Pi 家族](Pi%20家族.md)
- **基础**：[Pi](Pi.md)
- **延伸**：[OMP 魔法关键字](OMP%20魔法关键字.md) · [OMP Kimi Footer](OMP%20Kimi%20Footer.md)
- **实践**：[使用经验沉淀](../../04_场景实战/Pi-OMP/使用经验沉淀.md) · [工作日志自动化](../../04_场景实战/Pi-OMP/工作日志自动化.md) · [Agent 项目经理模式](../../04_场景实战/Pi-OMP/pm-subagent-orchestration.md)
- **依赖**：[子代理与并行](../../03_L3原子层/L1交互技能/子代理与并行.md) · [记忆与上下文](../../03_L3原子层/L1交互技能/记忆与上下文.md)
