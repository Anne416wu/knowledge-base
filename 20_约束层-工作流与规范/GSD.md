---
slug: l2/gsd

title: GSD
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/GSD
stars: 59.2K
约束类型: 迭代约束
---


# GSD (Get Shit Done)

> 迭代约束型 · 专治长任务上下文衰减 — 轻量化且强大的元提示工程系统
>
> GitHub: [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | Stars: **59.2K** | Forks: 5K | License: MIT
> 作者: TÂCHES — "a solo developer. I don't write code — Claude Code does."

---

## 核心定位

GSD 是一个**轻量级但强大的元提示工程、上下文工程和规范驱动开发系统**。它专门解决 **context rot（上下文腐烂）** —— 随着 Claude 的上下文窗口被填满，AI 输出质量逐渐下降的问题。通过六阶段流程、原子任务和波浪式执行，GSD 让长周期项目保持一致的卓越输出。

核心理念：**"200k tokens purely for implementation, zero accumulated garbage"** — 每次执行都有 20 万令牌纯用于实现，零累积垃圾。

---

## 六阶段工作流

| 阶段 | 命令 | 用途 |
|------|------|------|
| **1. Initialize** | `/gsd-new-project` | 提问 → 研究 → 需求 → 路线图 |
| **2. Discuss** | `/gsd-discuss-phase [N]` | 在规划前捕获实现决策 |
| **3. Plan** | `/gsd-plan-phase [N]` | 研究 + 规划 + 验证 |
| **4. Execute** | `/gsd-execute-phase <N>` | 以并行波浪运行计划 |
| **5. Verify** | `/gsd-verify-work [N]` | 手动用户验收测试 |
| **6. Ship/Complete** | `/gsd-ship`, `/gsd-complete-milestone` | 创建PR、归档、标签发布 |

### 核心循环：Checkpoint + Reassess + Iterate

```
Discuss → Plan → Execute → Verify → Ship → Archive
   ↑        ↓        ↓         ↓
   └── Checkpoint ── Reassess ── Iterate (循环)
```

每个阶段结束时：
1. **Checkpoint** — 保存当前状态到制品文件
2. **Reassess** — 评估是否需要调整方向
3. **Iterate** — 如有需要，循环改进

---

## Context Decay（上下文腐烂）对抗机制

GSD 的核心设计目标是对抗长任务中的上下文质量衰减：

| 机制 | 实现方式 |
|------|----------|
| **每次计划新鲜上下文** | "20万令牌纯用于实现，零累积垃圾" |
| **原子任务** | 小到能在新鲜上下文窗口内执行 |
| **波浪执行** | 独立计划并行运行，依赖项顺序执行 |
| **XML 提示格式化** | 结构化的 `<task>` 元素，内置验证 |
| **多代理编排** | 编排器生成代理，"主上下文窗口保持 30-40%" |
| **文件大小限制** | "保持在限制下，获得一致的卓越" |

### 波浪执行（Wave Execution）

计划按依赖关系分组为"波浪"：
- **波浪内**: 独立计划并行执行
- **波浪间**: 依赖项按顺序执行
- 主代理的上下文窗口始终保持低密度

---

## 59 个技能（从 86 合并而来）

v1.39.0 将技能从 86 合并为 59，通过四个新的分组技能：

| 分组技能 | 吸收的内容 |
|----------|-----------|
| `capture` | 微技能 |
| `phase` | 阶段操作 |
| `config` | 配置管理 |
| `workspace` | 工作区操作 |

### 最小安装 vs 完整安装

**最小安装**（`--minimal` / `--core-only`）— 94% Token 缩减（~12K → ~700 tokens）：
1. `new-project`
2. `discuss-phase`
3. `plan-phase`
4. `execute-phase`
5. `help`
6. `update`

**完整安装**（59 技能）：包含 `autonomous`、`ship`、`debug`、`code-review`、`spike`、`sketch`、`ui-phase`、`secure-phase`、`forensics`、`health`、`stats` 等。

### 33 个子代理

完整安装包含 33 个专门的 `gsd-*` 子代理；最小安装包含 **0** 个。

示例：research agents、planner、checker、executor、verifier、debugger、doc-writer、doc-verifier。

---

## 检查点制品系统

GSD 通过一系列文件制品保存状态，实现跨会话记忆：

| 制品文件 | 用途 |
|----------|------|
| `PROJECT.md` | "项目愿景，始终加载" |
| `REQUIREMENTS.md` | "带阶段可追溯性的 v1/v2 需求" |
| `ROADMAP.md` | "你要去哪，已完成什么" |
| `STATE.md` | "决策、阻塞、位置 — 跨会话记忆" |
| `{phase}-CONTEXT.md` | 实现决策 |
| `{phase}-RESEARCH.md` | 生态知识 |
| `{phase}-{N}-PLAN.md` | 原子任务计划 |
| `{phase}-{N}-SUMMARY.md` | "发生了什么，改变了什么" |
| `{phase}-VERIFICATION.md` | 自动验证结果 |
| `{phase}-UAT.md` | 用户验收测试 |
| `HANDOFF.json` | 会话暂停/恢复状态 |

---

## 安装与使用

### 安装

```bash
# 主要安装方式
npx get-shit-done-cc@latest

# 开发安装
git clone https://github.com/gsd-build/get-shit-done.git
cd get-shit-done
npm run build:hooks
node bin/install.js --claude --local
```

### 安装标志

| 标志 | 说明 |
|------|------|
| `--global` / `--local` | 安装范围 |
| `--minimal` / `--core-only` | 最小安装（94% Token 缩减） |
| `--claude`, `--opencode`, `--gemini`, etc. | 运行时专用 |
| `--no-sdk` / `--sdk` | 控制 SDK 安装 |

### 支持运行时

Claude Code、OpenCode、Gemini CLI、Kilo、Codex、Copilot、Cursor、Windsurf、Antigravity、Augment、Trae、Qwen Code、Hermes Agent、Cline、CodeBuddy — **共 15+ 种**。

---

## 代表工作流

```
/gsd-new-project        # 初始化项目，生成 PROJECT.md + REQUIREMENTS.md + ROADMAP.md
    ↓
/gsd-discuss-phase 1    # 讨论 Phase 1 的实现决策 → {phase}-CONTEXT.md
    ↓
/gsd-plan-phase 1       # 研究 + 规划 → {phase}-{N}-PLAN.md
    ↓
/gsd-execute-phase 1    # 波浪执行计划 → 原子提交
    ↓
/gsd-verify-work 1      # 自动验证 + 手动 UAT
    ↓
/gsd-ship               # PR 创建、归档、标签发布
```

---

## 关键技术特性

- **波浪执行图**: 按依赖关系分组计划，波浪内并行
- **原子 Git 提交**: "每个任务完成后立即获得自己的提交"
- **工作流配置继承**: 根目录 `.planning/config.json` 与工作流配置深度合并
- **合并后构建与测试门禁**: 自动检测构建命令，Xcode 项目自动运行 `xcodebuild build` + `xcodebuild test`
- **运行时专用审查模型选择**: 每个外部 CLI 选择自己的模型

---

## L2 框架横向对比

| 维度 | GSD | superpowers | gstack | BMAD-METHOD | plandex |
|------|-----|-------------|--------|-------------|---------|
| Stars | 59.2K | 175K | 71K+ | 37K+ | 5.5K |
| 约束类型 | **迭代约束** | 行为规范 | 角色约束 | 角色+流程 | 迭代约束 |
| 阶段数 | **6** | 7(流水线) | 按命令 | 敏捷迭代 | 计划循环 |
| 子代理 | **✓ 33个** | ○ 并行 | ○ Conductor | ✓ 角色接力 | - |
| Checkpoint | **✓ 核心** | - | - | - | ✓ |
| Context对抗 | **✓ 核心** | - | - | - | - |
| 技能数量 | **59** | 14 | 23+8 | 50+工作流 | - |
| 兼容工具 | **15+** | 6种 | 10种 | CC为主 | CC为主 |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **长周期项目** | 专门的上下文衰减对抗机制 |
| **大型代码库** | 波浪执行 + 原子任务保持上下文清洁 |
| **多会话协作** | 文件制品系统实现跨会话记忆 |
| **个人开发者** | 轻量级，最小安装仅6个核心技能 |
| **资源敏感环境** | `--minimal` 模式 94% Token 缩减 |
| **快速原型** | `spike`、`sketch` 技能支持快速探索 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| GSD + superpowers | GSD 提供六阶段迭代框架，superpowers 提供 TDD 纪律和代码审查 |
| GSD + gstack | gstack 提供专家角色审查，GSD 提供长任务上下文管理 |
| GSD + spec-kit | spec-kit 的规范先行配合 GSD 的原子执行波浪 |

---

## 实战记录

（待填充 — 建议记录波浪执行的经验、context decay 的实际改善效果、最小安装 vs 完整安装的对比）

---

> **更新**: 2026-05-02
> **状态**: active
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [实践索引](../40_场景实战/index.md) | [迭代控制](../30_原子层-可复用技能/L1交互技能/迭代控制.md)
