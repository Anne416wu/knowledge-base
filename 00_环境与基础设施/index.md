---
slug: l0/environment
title: L0 环境与基础设施
tags:
  - 层/L0
  - 类型/索引
  - 家族/终端
---

# L0 环境与基础设施

> Agent 跑在什么环境里？这一层不直接调用模型，但决定了 CLI/TUI Agent 的启动速度、会话稳定性和通知可达性；自动化调度见实践面。

## 为什么单独有 L0

原来的 L1 产品矩阵里已经有一个“终端环境组”，标签里也写着“基础设施”。把它抽成 L0，不是新增负担，而是让“工具配置/运行环境”和“Agent 产品”分开：

- **L0**：Ghostty、tmux、字体/CJK、Rex 通知
- **L1**：Pi/OMP、OpenCode、Claude Code 等有独立入口的 Agent 产品
- **P**：launchd/cron、my-cron、Vaultwarden 等真实任务与自动化

判定标准：**不直接调用模型、但 Agent 依赖它**，归 L0；**有明确任务目标、需要组合多层能力**，归 P。

## 分区

| 分区 | 解决什么问题 | 入口 |
|---|---|---|
| 终端与 Shell | 渲染性能、scrollback、字体、Shell 集成、通知链路 | [终端工具对比与选型](终端与 Shell/终端工具对比与选型.md) · [Ghostty 配置](终端与 Shell/Ghostty 配置.md) · [字体与 CJK 配置](%E7%BB%88%E7%AB%AF%E4%B8%8E%20Shell/%E5%AD%97%E4%BD%93%E4%B8%8E%20CJK%20%E9%85%8D%E7%BD%AE.md) · [Rex + Bark](终端与 Shell/Rex + Bark.md) · [zoxide + fzf 目录跳转](终端与 Shell/zoxide-fzf-quick-jump.md) |

> 定时任务与后台自动化已归入实践面：[macOS 定时任务排查](../40_%E5%9C%BA%E6%99%AF%E5%AE%9E%E6%88%98/%E8%87%AA%E5%8A%A8%E5%8C%96/macOS%20%E5%AE%9A%E6%97%B6%E4%BB%BB%E5%8A%A1%E6%8E%92%E6%9F%A5.md) · [my-cron](../40_场景实战/自动化/my-cron.md)。

## 与上层的关系

```text
L0 环境与基础设施
  └─ 终端/会话/通知  → 承载 L1 CLI+TUI，把任务状态送到人

P 实践面
  └─ 调度       → 触发工作日志等自动化
```

## 关系

- **上层**：[L1 交互层](../10_交互层-Agent 产品与工具/L1_产品定位矩阵.md)
- **实践**：[工作日志自动汇总](../40_场景实战/案例/工作日志自动汇总.md) · [Rex + Bark](终端与 Shell/Rex + Bark.md)
- **相关**：[知识体系架构](../00-知识体系架构.md)
