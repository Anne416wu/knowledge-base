---
slug: practice
title: 实践索引
tags:
  - 层/P
  - 类型/索引
---

# 实践索引

> 实践面（P）不是第四层，而是横切 L0–L3 的“真实任务”视图：案例、评测、自动化、团队度量、复盘。每篇实践都应该能回答：用了哪些环境、哪个产品、什么约束、哪些原子能力。

## Agent 工程

| 页面 | 说明 |
|---|---|
| [Agent 项目经理模式](Agent%20%E5%B7%A5%E7%A8%8B/Agent%20%E9%A1%B9%E7%9B%AE%E7%BB%8F%E7%90%86%E6%A8%A1%E5%BC%8F.md) | 个人项目从「事事请示」到「授权主 Agent 当项目经理」，含拆单 SOP 与配置核查 |

## 工具实践

| 页面 | 类型 | 说明 |
|---|---|---|
| [OMP 使用经验沉淀](工具/OMP/使用经验沉淀.md) | 实践 | subagent、memory、advisor、状态栏的长期踩坑与配置 |
| [Claude Code 模型切换方案对比](%E5%B7%A5%E5%85%B7/Claude%20Code/%E6%A8%A1%E5%9E%8B%E5%88%87%E6%8D%A2%E6%96%B9%E6%A1%88%E5%AF%B9%E6%AF%94.md) | 对比 | 模型源切换 |

## 评测与度量

| 页面 | 类型 | 说明 |
|---|---|---|
| [评测与度量总览](评测与度量/index.md) | 索引 | 模型评测与团队度量的入口 |
| [CUCCAI 编码模型测评 v2](%E8%AF%84%E6%B5%8B%E4%B8%8E%E5%BA%A6%E9%87%8F/CUCCAI%20%E7%BC%96%E7%A0%81%E6%A8%A1%E5%9E%8B%E6%B5%8B%E8%AF%84%20v2.md) | 评测 | 6 个模型的自主编码能力与 harness 差异 |
| [CUCCAI 编码模型测评 v4](%E8%AF%84%E6%B5%8B%E4%B8%8E%E5%BA%A6%E9%87%8F/CUCCAI%20%E7%BC%96%E7%A0%81%E6%A8%A1%E5%9E%8B%E6%B5%8B%E8%AF%84%20v4.md) | 评测 | v2 饱和后的 v4「The Sprint」口径 |
| [AIGC 代码统计](%E8%AF%84%E6%B5%8B%E4%B8%8E%E5%BA%A6%E9%87%8F/AIGC%20%E4%BB%A3%E7%A0%81%E7%BB%9F%E8%AE%A1.md) | 度量 | 用 commit 标记人工代码，反推 AI 编码渗透率 |

## 自动化

| 页面 | 类型 | 说明 |
|---|---|---|
| [macOS 定时任务排查](%E8%87%AA%E5%8A%A8%E5%8C%96/macOS%20%E5%AE%9A%E6%97%B6%E4%BB%BB%E5%8A%A1%E6%8E%92%E6%9F%A5.md) | 排查 | 从 cron 到 launchd 的完整排查路径 |
| [my-cron](自动化/my-cron.md) | 工具 | launchd 与 crontab 的统一视图与一键操作 |

## 案例

| 页面 | 类型 | 说明 |
|---|---|---|
| [工作日志自动汇总](案例/工作日志自动汇总.md) | 案例 | 会话标题 → launchd → 飞书日报，一类重复工作整体交给 Agent |
| [Vaultwarden 多账号自动填充](案例/Vaultwarden/vaultwarden-multi-account-autofill.md) | 案例 | 从自然语言约束到浏览器可用的完整闭环 |
| [完整会话附录](案例/Vaultwarden/vaultwarden-multi-account-autofill-appendix.md) | 附录 | 脱敏的对话与工具链路 |

## 关系

- **环境**：[L0 环境与基础设施](../00_环境与基础设施/index.md)
- **产品**：[Pi 家族](../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/Pi%20%E5%AE%B6%E6%97%8F.md) · [OpenCode 家族](../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/OpenCode%20%E5%AE%B6%E6%97%8F.md) · [Claude Code 家族](../10_%E4%BA%A4%E4%BA%92%E5%B1%82-Agent%20%E4%BA%A7%E5%93%81%E4%B8%8E%E5%B7%A5%E5%85%B7/CLI%2BTUI/Claude%20Code%20%E5%AE%B6%E6%97%8F.md)
- **约束**：[L2 框架对比总览](../20_约束层-工作流与规范/L2_框架对比总览.md)
- **原子能力**：[L3 技能速查表](../L3_技能速查表.md)
