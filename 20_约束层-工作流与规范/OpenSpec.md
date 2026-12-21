---
slug: l2/openspec

title: OpenSpec
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/OpenSpec
stars: 42.6K
约束类型: 规范约束
---


# OpenSpec

> 规范约束型 · 遗留代码库的规范救生艇 — Brownfield 场景的首选规范驱动方案
>
> GitHub: [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | Stars: **42.6K** | License: MIT | 作者: Fission AI
> 最新版本: v1.0（2026年1月26日发布）

---

## 核心定位

OpenSpec 是一个开源的 TypeScript CLI 框架，用于 **spec-driven development (SDD)**。它与 GitHub Spec Kit 等框架的核心区别在于：**专为 Brownfield（现有代码库）设计**，而非仅面向 Greenfield（新项目）。通过 Delta（增量）标记和双目录结构，OpenSpec 让遗留代码也能逐步补上规范，增量式推进而非推倒重来。

核心理念：**"现有代码也能逐步补规范"** — 不是只有新项目才能做规范驱动。

---

## Brownfield-First 设计

### Delta Specs（增量规范）

OpenSpec 使用显式的增量标记来追踪变更：

| 标记 | 含义 |
|------|------|
| **ADDED** | 新增功能 |
| **MODIFIED** | 修改现有功能 |
| **REMOVED** | 移除功能 |

**优势：**
- **冲突避免**: 多个并行变更可以触及同一规范文件，只要修改的是不同需求就不会冲突
- **审查效率**: 审查者只看到 delta（变更），而非重复未变更的上下文
- **精确追踪**: 清楚知道相对于现有功能改变了什么

### Explore 工作流

专门针对 Brownfield 项目的增量式 SDD 引入流程，通过自定义 profile 和 explore 工作流逐步将规范驱动开发应用到现有项目。

---

## 双目录结构

```
openspec/
├── project.md          # 项目概述
├── specs/              # 真相来源：当前状态规范
│   ├── module-a.md
│   └── module-b.md
└── changes/            # 活跃提案
    └── <feature-name>/
        ├── proposal.md # 为什么改、改什么
        ├── specs/      # Delta specs（ADDED/MODIFIED/REMOVED）
        ├── design.md   # 技术方案
        └── tasks.md    # 实现检查清单
```

- **当前状态** (`specs/`) 是单一真相来源
- **提案变更** (`changes/`) 在子目录中隔离
- 完成后变更被**归档**到 `openspec/changes/archive/`，并合并回主 `specs/` 目录

---

## 核心工作流：Propose → Apply → Archive

三阶段状态机：

| 阶段 | 命令 | 用途 |
|------|------|------|
| **Propose** | `/opsx:propose` 或 `/opsx:new` | 创建变更目录，包含 proposal、specs、design、tasks |
| **Plan** | `/opsx:ff` (fast-forward) | 一次性生成所有规划文档 |
| **Apply** | `/opsx:apply` | AI 按规范实现任务 |
| **Archive** | `/opsx:archive` | 将 delta 合并回主 specs 并归档变更 |

### 扩展工作流

可配置 profile 支持额外命令：
- `/opsx:verify` — 验证实现是否符合规范
- `/opsx:sync` — 同步规范与代码
- `/opsx:bulk-archive` — 批量归档
- `/opsx:onboard` — 项目入门引导（2025年末新增）

---

## 2025–2026 重要更新

| 时间 | 更新 |
|------|------|
| **2025年末** | Artifact-guided 工作流重建，`/opsx:onboard` 入门命令 |
| **2026年1月26日** | **OpenSpec 1.0 正式发布** |
| **2026年1月** | Linear MCP 集成 — 工作流连接 Linear、Jira、Azure DevOps |
| **2026年2月** | Custom Schemas — 支持为特定领域定制规范工作流 |
| **2026年3月** | Brownfield SDD 指南发布 — 使用自定义 profile 和 explore 工作流 |
| **2026年4月** | Git WorkTrees + OpenSpec — 主分支提案，隔离 worktree 中应用 |

---

## CI/CD 集成

- **遥测**: 收集匿名使用统计（仅命令名称和版本），**CI 环境自动禁用**
- **退出**: `OPENSPEC_TELEMETRY=0` 或 `DO_NOT_TRACK=1`
- **VCS 原生**: 所有规范是存储在 `openspec/` 目录的纯 Markdown，天然 Git 版本控制
- **验证**: `openspec validate --strict` 强制执行结构要求（如缺失的 GIVEN/WHEN/THEN 场景），可接入 CI 门禁

---

## 工具支持

支持 **20+ AI 编程助手**：

- **CLI**: Claude Code、Cursor、GitHub Copilot、Cline、Windsurf、Amazon Q、RooCode
- **其他**: 对于没有原生支持的工具，`AGENTS.md` 文件作为机器人的 "README" 使用

---

## 安装与使用

```bash
# npm
npm install -g @fission-ai/openspec

# 或 npx
npx @fission-ai/openspec init
```

---

## L2 框架横向对比

| 维度 | OpenSpec | spec-kit | superpowers | gstack | GSD |
|------|----------|----------|-------------|--------|-----|
| Stars | 42.6K | 90.6K | 175K | 71K+ | 59.2K |
| 约束类型 | **规范约束** | 规范约束 | 行为规范 | 角色约束 | 迭代约束 |
| 场景 | **Brownfield 核心** | Greenfield 核心 | - | - | - |
| 规范管理 | **✓ 双目录+Delta** | ✓ specify CLI | ○ design-md | ○ 规划产出 | - |
| Delta 标记 | **✓** | - | - | - | - |
| CI/CD 集成 | **✓** | ○ | - | ✓ /ship | ✓ |
| 兼容工具 | 20+ | CC+VS Code | 6种 | 10种 | 15+ |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **遗留代码库** | Brownfield-first 设计，逐步补规范 |
| **增量式改进** | Delta specs 精确追踪变更，不影响现有规范 |
| **多团队并行** | 多个变更可以并行提案，冲突最小化 |
| **规范审查** | Reviewer 只看 delta，效率更高 |
| **CI/CD 验证** | `openspec validate --strict` 可接入构建门禁 |
| **需求追踪** | ADDED/MODIFIED/REMOVED 标记清晰追踪需求生命周期 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| OpenSpec + spec-kit | spec-kit 负责 Greenfield 新项目的规范，OpenSpec 负责 Brownfield 遗留代码的增量规范 |
| OpenSpec + superpowers | OpenSpec 管理规范变更，superpowers 确保实现过程遵循 TDD |
| OpenSpec + gstack | gstack 的 `/ship` 流程配合 OpenSpec 的规范验收 |

---

## 实战记录

（待填充 — 建议记录 Brownfield 项目引入 OpenSpec 的过程、delta specs 的实际使用体验）

---

> **更新**: 2026-05-02
> **状态**: active
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [spec-kit](spec-kit.md) | [实践索引](../40_场景实战/index.md) | [规范管理](../30_原子层-可复用技能/L2约束技能/规范管理.md)
