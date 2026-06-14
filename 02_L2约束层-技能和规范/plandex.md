---
title: plandex
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/plandex
aliases:
  - plandex
  - pdx
date: 2026-04-29
status: active
stars: 5.5K
约束类型: 迭代约束
---

# plandex

> 迭代约束型 · 长任务自动分解执行器 — 基于 Plan-and-Execute 模式的终端原生 AI 代理
>
> GitHub: [plandex-ai/plandex](https://github.com/plandex-ai/plandex) | Stars: **5.5K** | License: MIT
> 实现语言: Go（服务端 + CLI 客户端）

---

## 核心定位

Plandex 是一个**开源的 AI 编码代理**，围绕 **"plan-and-execute"** 方法论构建，而非简单的聊天式代码生成。它将大型多文件编码任务自动分解为可管理的逻辑步骤序列，强调在执行前的透明规划和验证，以及执行后的迭代调整。

核心理念：**"先规划，后执行，不达标就调整重来"** — 将软件开发工作流形式化为显式的 plan → verify → adjust → execute → replan 循环。

---

## 计划-执行-验证-调整循环

```
Tell (提交高层任务描述)
    ↓
Plan (AI 自动分解为步骤序列)
    ↓
Review (开发者验证和调整计划)
    ↓
Build (将计划编译为文件 diff)
    ↓
Apply / Reject (应用或拒绝变更)
    ↓
Debug / Continue (自动调试或继续下一步)
    ↓
Replan (不达标时调整策略重来)
```

### 计划版本控制

Plandex 为每次计划更新提供**内置版本控制**，支持**分支**：
- 可以探索多个实现路径
- 对比不同模型输出
- 在分支间切换选择最佳方案

### 沙盒审查

变更处于待处理状态，开发者可以：
- 以 `git diff` 格式审查 diff
- 在本地浏览器 UI 中可视化审查
- **选择性应用**部分变更
- **完全拒绝**整个计划

---

## 自主性配置

Plandex 提供**可配置自主性级别**，决定代理的验证程度 vs 独立行动程度：

| 自主性级别 | 行为 |
|-----------|------|
| **None** | 逐步执行，无自动化。用户必须批准每个操作 |
| **Basic** | 自动继续计划，但其他决策停止 |
| **Plus** | 自动更新上下文、智能上下文加载、自动提交 |
| **Semi-Auto** | 自动加载相关上下文文件 |
| **Full-Auto** | 自动应用变更、自动执行终端命令、自动调试失败命令（循环运行测试/构建并自动修复） |

从**监督式分解**到**完全自主执行和重新规划**，开发者可根据任务风险级别灵活调整。

---

## Go CLI 技术架构

### 服务端

- **Go Server**: 后端用 Go 编写
- 自托管：克隆仓库后直接 `go run main.go`（默认端口 8099）

### 客户端

```bash
# 安装
curl -sL https://plandex.ai/install.sh | bash

# REPL 模式（交互式）
plandex
# 或别名
pdx

# 直接 CLI（可脚本化）
plandex tell "实现用户认证系统"
plandex continue
plandex build
plandex apply
plandex diff
```

### 核心命令

| 命令 | 用途 |
|------|------|
| `tell` | 提交高层任务描述供 AI 规划 |
| `continue` | 恢复或继续计划的下一步 |
| `build` | 将对话中的待处理变更编译为文件 diff |
| `apply` | 应用待处理变更到项目文件 |
| `reject` | 丢弃待处理变更 |
| `debug` | 自动重新运行失败命令（如测试）并尝试修复 |

---

## 上下文管理

- **项目上下文感知**: 跨多个文件维护项目上下文
- **Tree-sitter 项目映射**: 用于大型代码库的项目映射
- **大上下文支持**: 支持高达 **~200 万令牌** 的上下文
- **多模型切换**: 执行中可切换模型包（如从 "cheap" 包换到 "strong" 或 "reasoning" 包）

### 专用规划模型

支持不同模型处理规划 vs 编码：
- `o3-planner` — OpenAI o3 规划
- `r1-planner` — DeepSeek R1 规划
- `opus-planner` — Claude Opus 规划

---

## 2025–2026 状态演变

| 时间 | 事件 |
|------|------|
| **2025年中** | v2.1.6 发布，集成 Claude Sonnet 4 / Claude Opus 4 |
| **2025年10月3日** | **Plandex Cloud 开始关停**，停止接受新用户 |
| **2025年末–2026年** | 项目转向**自托管/本地模式**，通过 Docker 或直接 Go 部署 |
| **2026年** | 社区持续活跃，Discord 和 GitHub 社区活跃，与 Aider、Claude Code、OpenDevin 频繁对比 |

---

## L2 框架横向对比

| 维度 | plandex | GSD | ralph-wiggum | superpowers | gstack |
|------|---------|-----|--------------|-------------|--------|
| Stars | 5.5K | 59.2K | 1.5K+1.6K | 175K | 71K+ |
| 约束类型 | **迭代约束** | 迭代约束 | 迭代方法论 | 行为规范 | 角色约束 |
| 实现方式 | **Go CLI** | Skills+Subagents | Bash脚本 | Markdown技能 | Slash命令 |
| 计划分解 | **✓ 核心** | ✓ | - | ✓ write-plan | ○ /autoplan |
| 验证循环 | **✓ 沙盒审查** | ✓ Checkpoint | ✓ 人工审查 | ✓ 流水线 | ✓ /qa |
| 自动调整 | **✓ 可配置** | ✓ Reassess | ○ | - | - |
| 分支支持 | **✓** | - | - | - | - |
| 自主性级别 | **5级** | ○ | - | - | - |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **长任务分解** | 自动将大型多文件任务分解为可管理的步骤 |
| **需要人类监督** | 沙盒审查 + 选择性应用，适合关键代码变更 |
| **探索多方案** | 计划分支支持探索多个实现路径 |
| **终端原生用户** | Go CLI + REPL 模式，终端体验流畅 |
| **渐进式自动化** | 5 级自主性，从全监督逐步过渡到全自主 |
| **自托管需求** | Cloud 关停后，本地/自托管是唯一模式 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| plandex + superpowers | plandex 负责任务分解和执行，superpowers 提供 TDD 和代码审查纪律 |
| plandex + GSD | plandex 的计划分解配合 GSD 的六阶段波浪执行 |
| plandex + spec-kit | spec-kit 的规范先行配合 plandex 的计划执行循环 |

---

## 实战记录

（待填充 — 建议记录计划分解的实际效果、不同自主性级别的使用体验、自托管部署经验）

---

> **更新**: 2026-05-02
> **状态**: active
> **注意**: Plandex Cloud 已关停，新用户需使用自托管/本地模式
> **相关**: [[L2_框架对比总览]] | [[选型指南]] | [[迭代控制]]
