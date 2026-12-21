---
slug: practice
title: 实践索引
tags:
  - 层/P
  - 类型/索引
---

# 实践索引

> 实践面（P）不是第四层，而是横切 L0–L3 的“真实任务”视图：案例、评测、自动化、团队度量、复盘。每篇实践都应该能回答：用了哪些环境、哪个产品、什么约束、哪些原子能力。

## 工作流与角色

| 页面 | 说明 |
|---|---|
| [Agent 项目经理模式](工作流与角色/Agent 项目经理模式.md) | 个人项目从「事事请示」到「授权主 Agent 当项目经理」，含拆单 SOP 与配置核查 |

## 评测与度量

| 页面 | 类型 | 说明 |
|---|---|---|
| [评测与度量总览](评测与度量/index.md) | 索引 | 模型评测与团队度量的入口 |
| [CUCCAI 编码模型测评 v2](评测与度量/CUCCAI 编码模型测评 v2.md) | 评测 | 6 个模型的自主编码能力与 harness 差异 |
| [CUCCAI 编码模型测评 v4](评测与度量/CUCCAI 编码模型测评 v4.md) | 评测 | v2 饱和后的 v4「The Sprint」口径 |
| [AIGC 代码统计](评测与度量/AIGC 代码统计.md) | 度量 | 用 commit 标记人工代码，反推 AI 编码渗透率 |

## 自动化

| 页面 | 类型 | 说明 |
|---|---|---|
| [工作日志自动汇总](自动化/工作日志自动汇总.md) | 自动化 | 会话标题 → launchd → 飞书日报，一类重复工作整体交给 Agent |
| [macOS 定时任务排查](自动化/macOS 定时任务排查.md) | 排查 | 从 cron 到 launchd 的完整排查路径 |
| [my-cron](自动化/my-cron.md) | 工具 | launchd 与 crontab 的统一视图与一键操作 |

## 完整案例

| 页面 | 类型 | 说明 |
|---|---|---|
| [Vaultwarden 多账号自动填充](完整案例/Vaultwarden/vaultwarden-multi-account-autofill.md) | 案例 | 从自然语言约束到浏览器可用的完整闭环 |
| [完整会话附录](完整案例/Vaultwarden/vaultwarden-multi-account-autofill-appendix.md) | 附录 | 脱敏的对话与工具链路 |

## 关系

- **环境**：[L0 环境与基础设施](../00_环境与基础设施/index.md)
- **产品**：[Pi 家族](../10_交互层-Agent 产品与工具/CLI+TUI/Pi 家族.md) · [OpenCode 家族](../10_交互层-Agent 产品与工具/CLI+TUI/OpenCode 家族.md) · [Claude Code 家族](../10_交互层-Agent 产品与工具/CLI+TUI/Claude Code 家族.md)
- **产品实践**：[OMP 使用经验](../10_交互层-Agent 产品与工具/CLI+TUI/OMP/使用经验沉淀.md) · [Claude Code 模型切换](../10_交互层-Agent 产品与工具/CLI+TUI/Claude Code/模型切换方案对比.md)
- **约束**：[L2 框架对比总览](../20_约束层-工作流与规范/L2_框架对比总览.md)
- **原子能力**：[L3 技能速查表](../L3_技能速查表.md)
