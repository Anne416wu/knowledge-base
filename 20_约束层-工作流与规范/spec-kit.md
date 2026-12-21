---
slug: l2/spec-kit

title: spec-kit
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/spec-kit
stars: 90.6K
约束类型: 规范约束
---


# spec-kit

> 规范约束型 · GitHub 官方规范驱动开发工具包 — "Intent is Truth"
>
> GitHub: [github/spec-kit](https://github.com/github/spec-kit) | Stars: **90.6K** | License: MIT | 官方: Microsoft / GitHub

---

## 核心定位

Spec Kit 是 GitHub 发布的开源工具包，实现 **Spec-Driven Development (SDD)** — 一种以结构化规范而非原始代码作为主要开发制品的方法论。它翻转了传统的"先写代码后补文档"模式：**先定义清楚要做什么，再让 AI 代理按规范实现**。

核心理念：**"Intent is Truth"（意图即真相）** — 代码是实现细节，规范才是真相来源。

---

## Specify CLI

Spec Kit 的命令行界面，用于引导项目进入 SDD 工作流。

### 安装

```bash
# 推荐：使用 uv 安装（官方仅维护 GitHub 版本，不在 PyPI）
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# 或临时运行
uvx --from git+https://github.com/github/spec-kit.git specify init <PROJECT_NAME>
```

### 核心命令

| 命令 | 用途 |
|------|------|
| `specify init <PROJECT>` | 引导新项目或现有项目进入 SDD 脚手架 |
| `specify check` | 验证安装的工具和环境 |
| `specify extension add <name>` | 添加社区扩展 |
| `specify preset add <name>` | 应用自定义模板/预设 |

### 项目结构

初始化后生成的目录：

```
.github/prompts/              # AI 代理提示模板
  ├── specify.prompt.md
  └── plan.prompt.md
.specify/memory/constitution.md  # 项目原则和全局规则
.specify/templates/            # 规范、计划和任务的核心模板
specs/                         # 功能规范、计划和任务分解
```

---

## SDD 工作流（Slash 命令）

Spec Kit 围绕跨支持的 AI 代理的 slash 命令组织开发：

| 阶段 | 命令 | 产出 |
|------|------|------|
| **Constitution** | `/speckit.constitution` | 项目级规则和原则 |
| **Specify** | `/speckit.specify` | 功能需求和用户故事 |
| **Plan** | `/speckit.plan` | 技术实现计划 |
| **Tasks** | `/speckit.tasks` | 有序的、依赖感知的任务列表 |
| **Implement** | `/speckit.implement` | AI 执行任务 |
| **QA（可选）** | `/speckit.clarify` / `.analyze` / `.checklist` | 歧义消解和一致性检查 |

---

## VS Code 扩展：Spec Kit Assistant

2026年3月发布的专用扩展（作者 `rfsales`，Marketplace ID: `rfsales.speckit-assistant`）。

**特性：**
- **侧边栏可视化工作流编排器** — 引导你完成每个 SDD 阶段
- **审查门禁** — 进入下一阶段前需要显式批准
- **交互式任务检查清单** — 实时状态更新
- **陈旧阶段提醒** — 当规范与实现偏离时提醒
- **DAG 可视化** — 整个项目工作流的有向无环图
- **多后端支持** — 通过设置切换 `claude` / `gemini` / `copilot` / `openai`
- **内联终端反馈** — 直接从侧边栏 UI 回复 AI 提示

---

## 代理支持

Spec Kit **设计上代理无关**，支持 **18+ AI 编码环境**：

- **CLI 代理**: Claude Code、Gemini CLI、Codex CLI、Amazon Q Developer CLI、TabNine CLI、Kimi Code CLI
- **IDE 代理**: GitHub Copilot、Cursor、Windsurf、Roo Code、Kilo Code
- **其他**: Amp、opencode、Qwen Code、IBM Bob、Jules

因为规范是存储在 Git 中的纯 Markdown，你可以**在项目中途切换代理**而不重写规范。

---

## 2025–2026 演变

| 时间 | 里程碑 |
|------|--------|
| **2025年9月** | Microsoft Developer Blog 发布 Spec Kit 基础指南 |
| **2026年初** | AWS 推出 **Kiro** — 专用规范驱动开发 IDE |
| **2026年1月** | 社区扩展和预设系统成熟；作为 vibe coding 替代方案获得关注 |
| **2026年3月** | Spec Kit Assistant（VS Code 扩展）发布 v0.1.12；生态评论强调跨代理可移植性 |
| **2026年4月** | **Claude Code 集成为原生 skill**（v0.4.5+）；v0.5.0 标志 Spec Kit 向平台化转变；添加 `--dry-run` 标志和改进分支命名 |
| **2026年** | 社区扩展涌现：IBM 的 IaC fork、Superpowers Bridge（将 TDD 和深度澄清集成到 Spec Kit） |

---

## 优势与权衡

**优势：**
- 免费、开源、跨平台（Bash + PowerShell）
- 版本控制的 Markdown 制品与 Git 原生协作
- 代理无关：在 Claude、Copilot、Cursor 等之间切换而不改变规范格式
- 通过扩展、预设和项目本地模板覆盖实现可扩展性

**权衡：**
- 生成详细的 Markdown 需要仔细的人工审查
- 没有"活规范"（实现后规范保持静态，除非手动更新）
- 没有内置的语义代码库分析（依赖连接的 AI 代理）
- 对代码优先团队需要范式转变

---

## L2 框架横向对比

| 维度 | spec-kit | OpenSpec | superpowers | gstack | GSD |
|------|----------|----------|-------------|--------|-----|
| Stars | 90.6K | 42.6K | 175K | 71K+ | 59.2K |
| 约束类型 | **规范约束** | 规范约束 | 行为规范 | 角色约束 | 迭代约束 |
| 官方背景 | **✓ GitHub/Microsoft** | Fission AI | obra | Garry Tan | TÂCHES |
| 场景 | **Greenfield 核心** | Brownfield 核心 | - | - | - |
| 规范管理 | **✓ specify CLI** | ✓ 双目录 | ○ | ○ | - |
| VS Code 支持 | **✓ 官方扩展** | - | - | - | - |
| 代理数量 | **18+** | 20+ | 6种 | 10种 | 15+ |
| 活规范 | ○ | - | - | - | - |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **新项目启动** | Greenfield 场景下规范先行的最佳实践 |
| **跨代理团队** | 代理无关设计，团队可自由切换 AI 工具 |
| **VS Code 用户** | 官方 Spec Kit Assistant 扩展提供可视化工作流 |
| **规范驱动转型** | 从 vibe coding 转向结构化开发 |
| **GitHub 生态** | 与 GitHub 工作流深度契合 |
| **企业标准化** | 通过 constitution.md 和模板实现项目级规范统一 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| spec-kit + superpowers | spec-kit 的规范先行 + superpowers 的 TDD 强制 = "规范→测试→实现" 完整闭环 |
| spec-kit + OpenSpec | spec-kit 负责 Greenfield 新项目的规范，OpenSpec 负责 Brownfield 遗留代码的增量规范 |
| spec-kit + gstack | gstack 的 `/autoplan` 审查配合 spec-kit 的规范门禁 |
| spec-kit + ECC | ECC 的跨平台一致性确保 spec-kit 规范在不同工具间一致执行 |

---

## 实战记录

（待填充 — 建议记录 specify init 的项目设置体验、VS Code 扩展的使用感受、跨代理切换的实际效果）

---

> **更新**: 2026-05-02
> **状态**: active
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [OpenSpec](OpenSpec.md) | [实践索引](../40_场景实战/index.md) | [规范管理](../30_原子层-可复用技能/L2约束技能/规范管理.md)
