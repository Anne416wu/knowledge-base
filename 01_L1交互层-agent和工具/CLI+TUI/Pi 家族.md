---
slug: l1/cli-tui/pi-family
title: Pi 家族
tags:
  - 层/L1
  - 家族/Pi
  - 类型/索引
---

# Pi 家族

> 以 Pi 的极简 harness 为内核，向外延伸出 OMP 发行版和一组工程实践。家族页负责“按工具看全貌”，具体内容仍在各层页面。

## 谱系

```text
Pi（极简内核）
  └─ OMP（发行版/扩展）
       ├─ Magic Keywords
       ├─ Kimi Footer
       ├─ 使用经验
       ├─ 工作日志
       └─ Rex 通知链路
```

## 页面地图

| 页面 | 类型 | 一句话 |
|---|---|---|
| [Pi](Pi.md) | 产品 | 4 工具、200 token prompt、25+ hooks 的可编程平台 |
| [OMP](OMP.md) | 产品 | Pi 生态的工程化发行版 |
| [OMP 魔法关键字](OMP%20魔法关键字.md) | 机制 | ultrathink / orchestrate / workflowz 的触发与选型 |
| [OMP Kimi Footer](OMP%20Kimi%20Footer.md) | 配置 | 在状态栏显示 Kimi Code 剩余配额 |
| [使用经验沉淀](../../04_场景实战/Pi-OMP/使用经验沉淀.md) | 实践 | subagent、memory、advisor、状态栏的长期踩坑 |
| [工作日志自动化](../../04_场景实战/Pi-OMP/工作日志自动化.md) | 实践 | 会话标题 → launchd → 飞书日报 |
| [Rex + Bark](../../L0_环境与基础设施/终端与 Shell/Rex%20+%20Bark.md) | L0 集成 | 电脑端 Rex、手机端 Bark 的通知分工 |

## 怎么读

- **第一次接触**：Pi → OMP → 魔法关键字。
- **准备日常使用**：OMP → Kimi Footer → 使用经验。
- **做自动化**：工作日志 → Rex + Bark → 实践面的 launchd/my-cron。
- **做多 Agent**：魔法关键字 → L3 的[子代理与并行](../../03_L3原子层/L1交互技能/子代理与并行.md) / [多代理编排](../../03_L3原子层/L2约束技能/多代理编排.md)。

## 关系

- **基础**：[Pi](Pi.md)
- **延伸**：[OMP](OMP.md)
- **对比**：[OpenCode 家族](OpenCode%20家族.md)
- **依赖**：[L0 环境与基础设施](../../L0_环境与基础设施/index.md)
