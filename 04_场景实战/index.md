---
slug: practice
title: 实践索引
tags:
  - 层/P
  - 类型/索引
---

# 实践索引

> 实践面（P）不是第四层，而是横切 L0–L3 的“真实任务”视图：案例、评测、自动化、团队度量、复盘。每篇实践都应该能回答：用了哪些环境、哪个产品、什么约束、哪些原子能力。

## 按工具/主题

### Pi / OMP

| 页面 | 类型 | 说明 |
|---|---|---|
| [使用经验沉淀](Pi-OMP/使用经验沉淀.md) | 实践 | subagent、memory、advisor、状态栏的长期踩坑与配置 |
| [Agent 项目经理模式](Pi-OMP/pm-subagent-orchestration.md) | 实践 | 个人项目从「事事请示」到「授权主 Agent 当项目经理」，含拆单 SOP 与 OMP 配置核查 |
| [工作日志自动化](Pi-OMP/工作日志自动化.md) | 自动化 | OMP 会话标题 → launchd → 飞书日报 |

### 调度与自动化

| 页面 | 类型 | 说明 |
|---|---|---|
| [macOS 定时任务排查](调度与后台/macOS%20定时任务排查.md) | 排查 | 从 cron 到 launchd 的完整排查路径 |
| [my-cron](调度与后台/my-cron.md) | 工具 | launchd 与 crontab 的统一视图与一键操作 |

### 评测

| 页面 | 类型 | 说明 |
|---|---|---|
| [CUCCAI 编码模型测评 v2](评测/CUCCAI%20编码模型测评%20v2.md) | 评测 | 6 个模型的自主编码能力与 harness 差异 |
| [CUCCAI 编码模型测评 v4](评测/CUCCAI%20编码模型测评%20v4.md) | 评测 | v2 饱和后的 v4「The Sprint」口径 |

### 团队实践

| 页面 | 类型 | 说明 |
|---|---|---|
| [AIGC 代码统计](团队实践/AIGC%20代码统计.md) | 度量 | 用 commit 标记人工代码，反推 AI 编码渗透率 |

### AI 闭环

| 页面 | 类型 | 说明 |
|---|---|---|
| [Vaultwarden 多账号自动填充](AI%20闭环/Vaultwarden/vaultwarden-multi-account-autofill.md) | 案例 | 从自然语言约束到浏览器可用的完整闭环 |
| [完整会话附录](AI%20闭环/Vaultwarden/vaultwarden-multi-account-autofill-appendix.md) | 附录 | 脱敏的对话与工具链路 |

### 归档

| 页面 | 类型 | 说明 |
|---|---|---|
| [OpenCode 工作日志](归档/OpenCode%20工作日志.md) | 归档 | 已被 OMP 版取代的历史实现 |

## 按场景

| 页面 | 说明 |
|---|---|
| [选型指南](选型指南.md) | 按场景选择 L1/L2 组合 |
| [个人开发者效率流](个人开发者效率流.md) | 个人开发者的工具链与流程 |
| [小团队规范引入](小团队规范引入.md) | 团队引入规范与框架 |
| [遗留代码改造](遗留代码改造.md) | 在存量代码上引入 Agent |
| [长周期研究任务](长周期研究任务.md) | 长任务的上下文与检查点 |
| [Claude Code 模型切换方案对比](Claude%20Code%20模型切换方案对比.md) | 模型源切换 |

## 关系

- **环境**：[L0 环境与基础设施](../L0_环境与基础设施/index.md)
- **产品**：[Pi 家族](../01_L1交互层-agent和工具/CLI+TUI/Pi%20家族.md) · [OpenCode 家族](../01_L1交互层-agent和工具/CLI+TUI/OpenCode%20家族.md) · [Claude Code 家族](../01_L1交互层-agent和工具/CLI+TUI/Claude%20Code%20家族.md)
- **约束**：[L2 框架对比总览](../02_L2约束层-技能和规范/L2_框架对比总览.md)
- **原子能力**：[L3 技能速查表](../L3_技能速查表.md)
