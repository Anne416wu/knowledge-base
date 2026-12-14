---
title: 首页
description: 以「人和 AI 协作开发」为主题，L0–L3 分层 + 实践面 + 工具家族轴的参考型知识库。
tags:
  - 层/元
  - 类型/索引
---

# AI 协作开发知识库

> 以「人和 AI 协作开发」为主题：L0 环境、L1 产品、L2 约束、L3 原子能力，外加横切实战的经验面。

<div class="grid cards" markdown>

-   **先看全貌**

    ---

    分层逻辑、判定规则和家族轴，先建立地图再看单篇。

    [知识体系架构 →](00-知识体系架构.md) · [速查手册 →](00_核心地图/AI%20编程工具速查手册：从界面到原子技能.md)

-   **最近写了什么**

    ---

    按页面创建时间倒序，新文章和新 Skill 都会出现在这里。

    [最新更新 →](latest.md)

-   **Skill 分享**

    ---

    自建 Skill 与常用 Skill 的用法、触发词和获取方式。

    [Skill 分享 →](skills-annewqx/skills-annewqx-index.md)

-   **按场景选型**

    ---

    从需求出发，组合 L1 产品、L2 约束和 L3 原子能力。

    [实践索引 →](04_场景实战/index.md)

</div>

## 按层浏览

| 层 | 回答的问题 | 入口 |
|---|---|---|
| **L0 环境与基础设施** | Agent 跑在什么环境里？ | [L0 总览](L0_环境与基础设施/index.md) · [终端工具对比](L0_环境与基础设施/终端与%20Shell/终端工具对比与选型.md) |
| **L1 交互层** | 用户直接操作什么产品？ | [产品定位矩阵](01_L1交互层-agent和工具/L1_产品定位矩阵.md) · [CLI+TUI 选型总览](01_L1交互层-agent和工具/CLI+TUI%20Agent%20选型总览.md) |
| **L2 约束层** | 用什么规则约束 Agent？ | [框架对比总览](02_L2约束层-技能和规范/L2_框架对比总览.md) |
| **L3 原子层** | 由哪些原子能力组成？ | [L3 技能速查表](L3_技能速查表.md) |
| **P 实践面** | 真实任务怎么组合？ | [实践索引](04_场景实战/index.md) |
| **Skill 分享** | 哪些 `SKILL.md` 值得复用？ | [Skill 总览](skills-annewqx/skills-annewqx-index.md) |

## 按工具家族

| 家族 | 主线 | 入口 |
|---|---|---|
| **Pi 家族** | Pi → OMP | [Pi 家族](01_L1交互层-agent和工具/CLI+TUI/Pi%20家族.md) |
| **OpenCode 家族** | OpenCode → OMO | [OpenCode 家族](01_L1交互层-agent和工具/CLI+TUI/OpenCode%20家族.md) |
| **Claude Code 家族** | Claude Code + 周边生态 | [Claude Code 家族](01_L1交互层-agent和工具/CLI+TUI/Claude%20Code%20家族.md) |
| **终端环境** | Ghostty、字体/CJK、Rex + Bark | [L0 终端与 Shell](L0_环境与基础设施/index.md) |

## 当前常用框架

| 框架 | 一句话 | 状态 |
|---|---|---|
| [Matt Pocock Skills](02_L2约束层-技能和规范/Matt%20Pocock%20Skills.md) | 20 个工程技能：需求拷问 → PRD → issue → TDD | ✅ 已安装 |
| [gstack](02_L2约束层-技能和规范/gstack/gstack.md) | 虚拟工程团队（23 个角色 + 8 Power Tools） | ✅ 已安装 |
| [superpowers](02_L2约束层-技能和规范/superpowers.md) | AI 的纪律教官（强制 TDD） | ✅ 已安装 |
| [ECC](02_L2约束层-技能和规范/ECC.md) | 跨平台性能优化系统（185+ Skills） | ✅ 已安装 |

> 其他框架（GSD、spec-kit、BMAD-METHOD、OpenSpec、plandex、ralph-wiggum）见 [L2 框架对比总览](02_L2约束层-技能和规范/L2_框架对比总览.md)。

## 常用命令

> gstack 的日常工作流。

| 场景 | 命令 |
|---|---|
| 遇到 Bug | `/investigate` |
| 测试功能 | `/qa` |
| 代码审查 | `/review` |
| 发版 / PR | `/ship` |
| 安全检查 | `/cso` |

## 维护约定

- 新框架用 `99_Templates/框架笔记模板.md`
- 真实任务与复盘用 `99_Templates/实践笔记模板.md`
- 每天记录用 `99_Templates/每日实践记录.md`
- 新文章尽量补 `slug`，并在 frontmatter 用 `created` 指定创建时间（不写则用首次 Git 提交时间）
- Skill 介绍页放在 `skills-annewqx/`，总览页在 [Skill 分享](skills-annewqx/skills-annewqx-index.md)

---

> **更新**：2026-12-10 | **结构**：L0–L3 + P + 家族轴 | **当前关注**：gstack + Superpowers + ECC + Matt Pocock Skills
