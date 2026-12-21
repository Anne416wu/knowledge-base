---
slug: l1/cli-tui/opencode-family
title: OpenCode 家族
tags:
  - 层/L1
  - 家族/OpenCode
  - 类型/索引
---

# OpenCode 家族

> OpenCode 是开箱即用的终端 Agent，向外延伸出 OMO 编排发行版、Memory 方案和一套配置/对比实践。

## 谱系

```text
OpenCode（开箱即用的 TUI Agent）
  ├─ oh-my-opencode（多 Agent 编排发行版）
  ├─ Memory 方案（OpenCode Memory 对比）
  ├─ 开发环境配置（Agent / Plugin / MCP）
  └─ 扩展机制对比（Agent / Command / Skill）
```

## 页面地图

| 页面 | 类型 | 一句话 |
|---|---|---|
| [OpenCode](OpenCode/OpenCode.md) | 产品 | 75+ 模型、多会话并行的开源 TUI Agent |
| [开发环境配置](OpenCode/开发环境配置.md) | 配置 | 4 个自定义 Agent、3 个插件、公司模型接入 |
| [Agent-Command-Skill 对比](OpenCode/Agent-Command-Skill%20%E5%AF%B9%E6%AF%94.md) | 对比 | 三种扩展机制的本质差异与选型 |
| [Memory 方案对比](OpenCode/OpenCode%20Memory%20%E6%96%B9%E6%A1%88%E5%AF%B9%E6%AF%94%E4%B8%8E%E6%8E%A8%E8%8D%90.md) | 对比 | OpenCode 记忆后端的选择 |
| [oh-my-opencode](../oh-my-opencode/oh-my-opencode.md) | 扩展 | 11 Agent 并行编排；作用层为 L2，但保留在 OpenCode 家族 |
| [superpowers](../../20_约束层-工作流与规范/superpowers.md) | L2 框架 | TDD 强制流水线，可与 OpenCode 组合 |

## 怎么读

- **搭环境**：OpenCode → 开发环境配置。
- **理解扩展**：Agent-Command-Skill 对比 → Memory 对比。
- **上多 Agent**：oh-my-opencode → superpowers。
- **看同类实践**：[工作日志自动汇总](../../40_场景实战/案例/工作日志自动汇总.md)，OMP 版已替代早期 OpenCode 流水线。

## 关系

- **基础**：[OpenCode](OpenCode/OpenCode.md)
- **延伸**：[oh-my-opencode](../oh-my-opencode/oh-my-opencode.md)
- **对比**：[Pi 家族](Pi%20%E5%AE%B6%E6%97%8F.md)
- **实践**：[工作日志自动汇总](../../40_场景实战/案例/工作日志自动汇总.md)
