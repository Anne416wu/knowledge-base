---

title: AI 协作开发知识库
tags:
  - 层/元
  - 类型/索引
---


# AI 协作开发知识库

> 以「人和 AI 协作开发」为主题，L0–L3 分层 + 实践面 + 工具家族轴的参考型知识库。

---

## 知识库结构

```
知识库/
├── 00_核心地图/              ← 总纲：速查手册
├── L0_环境与基础设施/        ← 终端、字体/CJK、通知
├── 01_L1交互层-agent和工具/  ← 产品：Pi/OMP、OpenCode、Claude Code…
├── 02_L2约束层-技能和规范/   ← 框架：行为规则、插件、方法论
├── 03_L3原子层/              ← 技能：原子能力的跨产品对比
├── 04_场景实战/              ← P 实践面：案例、评测、自动化、复盘
├── 05_资源与素材/            ← 素材与外部资源
└── 99_Templates/             ← 笔记模板
```

详见 [00-知识体系架构](00-知识体系架构.md)

---

## 快速入口

### 总纲与架构

- [知识体系架构（v2）](00-知识体系架构.md) — L0–L3 + 实践面 + 家族轴
- [AI 编程工具速查手册：从界面到原子技能](00_核心地图/AI 编程工具速查手册：从界面到原子技能.md) — 全景速查

### 按工具看

- [Pi 家族](01_L1交互层-agent和工具/CLI+TUI/Pi%20家族.md) — Pi → OMP
- [OpenCode 家族](01_L1交互层-agent和工具/CLI+TUI/OpenCode%20家族.md) — OpenCode → OMO
- [Claude Code 家族](01_L1交互层-agent和工具/CLI+TUI/Claude%20Code%20家族.md)

### L0 环境

[L0 环境与基础设施](L0_环境与基础设施/index.md) — Ghostty、字体/CJK、Rex + Bark

### 实践

[实践索引](04_场景实战/index.md) — OMP 经验、CUCCAI 评测、AIGC 统计、Vaultwarden 闭环

### L2 框架速查

| 框架 | 一句话 | 状态 |
|------|--------|------|
| [gstack](02_L2约束层-技能和规范/gstack/gstack.md) | 虚拟工程团队（23个角色 + 8 Power Tools） | ✅ 已安装 |
| [superpowers](02_L2约束层-技能和规范/superpowers.md) | AI 的纪律教官（强制TDD） | ✅ 已安装 |
| [ECC](02_L2约束层-技能和规范/ECC.md) | 跨平台性能优化系统（185+ Skills） | ✅ 已安装 |
| [GSD](02_L2约束层-技能和规范/GSD.md) | 上下文工程师（六阶段对抗衰减） | ❌ 未安装 |
| [spec-kit](02_L2约束层-技能和规范/spec-kit.md) | 规格驱动开发（GitHub官方） | ⚠️ 空目录 |
| [BMAD-METHOD](02_L2约束层-技能和规范/BMAD-METHOD.md) | 完整敏捷AI方法论（21+角色） | ❌ 未安装 |
| [OpenSpec](02_L2约束层-技能和规范/OpenSpec.md) | 遗留代码规范救生艇 | ❌ 未安装 |
| [oh-my-opencode](01_L1交互层-agent和工具/oh-my-opencode/oh-my-opencode.md) | OpenCode 多代理团队增强 | ❌ 未安装 |
| [plandex](02_L2约束层-技能和规范/plandex.md) | 长任务自动分解执行器 | ❌ 未安装 |
| [ralph-wiggum](02_L2约束层-技能和规范/ralph-wiggum.md) | 迭代循环方法论开创者 | ❌ 未安装 |

### 最新更新

[最新更新](latest.md) — 按最近 Git 提交时间倒序浏览页面

### Skill 分享

[Skill 分享](skills-annewqx/skills-annewqx-index.md) — 自建与常用 Agent Skills 的用法、触发词和获取方式

### L3 技能矩阵

[L3_技能速查表](L3_技能速查表.md) — 所有原子技能一览

### 场景选型

[选型指南](04_场景实战/选型指南.md) — 按需求选 L1 + L2 + L3 组合

---

## 常用命令速查

> 基于已安装框架

- 遇到 Bug → `/investigate`
- 测试功能 → `/qa`
- 代码审查 → `/review`
- 发版/PR → `/ship`
- 安全检查 → `/cso`

---

## 新建笔记

- `99_Templates/框架笔记模板.md` — 记录新框架
- `99_Templates/实践笔记模板.md` — 记录真实任务与复盘
- `99_Templates/每日实践记录.md` — 记录当日实践
- `99_Templates/命令速查卡片.md` — 记录常用命令

---

> **更新**: 2026-12-02 | 当前结构: **L0–L3 + P + 家族轴** | 当前管理框架: **gstack + Superpowers + ECC**
