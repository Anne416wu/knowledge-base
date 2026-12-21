---
slug: l2/superpowers

title: superpowers
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/superpowers
stars: 175K
约束类型: 行为规范
---


# superpowers

> 行为规范型 · AI 的纪律教官 — 通过可组合的技能文件将编码代理从「快速打字员」转变为「有纪律的工程伙伴」
>
> GitHub: [obra/superpowers](https://github.com/obra/superpowers) | Stars: **175K** | License: MIT | 作者: Jesse Vincent / Prime Radiant

---

## 核心定位

Superpowers 是一个 **agentic 技能框架**，通过纯 Markdown 文件（`SKILL.md`）编码工程纪律，而非依赖微调模型或专有 SDK。它覆盖软件开发的完整生命周期：从头脑风暴、设计文档、实现规划、子代理执行、TDD 强制到代码审查与合并。

核心理念：**"Rigid where it matters, flexible where it does not"** — 在关键环节（TDD、调试）设置刚性约束，在创造性环节（头脑风暴）保持结构化但自适应。

> 用框架自己的比喻：它是 **speed bump（减速带）** 而非 **speed limit sign（限速标志）** — 不是提醒你减速，而是物理上阻止你跳过关键步骤。

---

## 14个核心技能（4大分类）

| 类别 | 技能名 | 触发/调用 | 核心功能 |
|------|--------|-----------|----------|
| **Testing** | test-driven-development | 自动触发 / `/tdd` | **TDD 铁律**：先写失败测试，否则删除代码重来 |
| **Debugging** | systematic-debugging | 自动触发 / `/investigate` | **根因优先**：无根因分析，禁止修症状 |
| **Debugging** | verification-before-completion | 自动触发 | 宣称成功前必须有证据验证 |
| **Collaboration** | brainstorming | `/brainstorm` | 苏格拉底式提问，用户批准设计后才进入实现 |
| **Collaboration** | writing-plans | `/write-plan` | 将设计拆分为 2-5 分钟粒度的具体任务 |
| **Collaboration** | executing-plans | `/execute-plan` | 按规格执行任务，两阶段评审 |
| **Collaboration** | subagent-driven-development | 自动触发 | 子代理执行独立任务，上下文隔离 |
| **Collaboration** | dispatching-parallel-agents | 自动触发 | 并行调度多个独立子代理 |
| **Collaboration** | requesting-code-review | `/review` | 独立子代理按严重度评审代码 |
| **Collaboration** | receiving-code-review | 自动触发 | 接收评审反馈并处理 |
| **Collaboration** | using-git-worktrees | 自动触发 | 创建隔离工作区，验证干净基线 |
| **Collaboration** | finishing-a-development-branch | 自动触发 | 验证测试、清理工作区、完成分支 |
| **Meta** | writing-skills | 手动调用 | 编写新的 SKILL.md 技能文件 |
| **Meta** | using-superpowers | 自动触发 | 技能框架的元说明与接入指南 |

---

## 代表工作流：7步标准流水线

```
┌─────────────────────────────────────────────────────────────────────┐
│ Step 1: brainstorming                                               │
│   └─ 苏格拉底式提问 → 分块展示设计 → 用户批准后才继续                  │
│         ↓                                                           │
│ Step 2: using-git-worktrees                                         │
│   └─ 创建隔离工作区 → 确认干净测试基线                                │
│         ↓                                                           │
│ Step 3: writing-plans                                               │
│   └─ 拆分为 2-5 分钟任务粒度 → 精确到文件路径                         │
│         ↓                                                           │
│ Step 4: subagent-driven-development / executing-plans               │
│   └─ 主代理调度 → 子代理执行（仅接收任务描述，无完整对话历史）          │
│         ↓                                                           │
│ Step 5: test-driven-development                                     │
│   └─ RED → GREEN → REFACTOR（铁律：先测试后代码）                    │
│         ↓                                                           │
│ Step 6: requesting-code-review                                      │
│   └─ 独立子代理评审 → 按严重度过滤 → 阻断严重问题                     │
│         ↓                                                           │
│ Step 7: finishing-a-development-branch                              │
│   └─ 验证全部测试通过 → 清理工作区 → 完成分支                         │
└─────────────────────────────────────────────────────────────────────┘
```

### TDD 强制循环（RED-GREEN-REFACTOR）

Superpowers 最严格的约束：

1. **RED**：编写失败测试，验证失败原因正确
2. **GREEN**：编写最简代码使测试通过
3. **REFACTOR**：重构代码，保持全部测试通过

> **Iron Law（铁律）**: *"Write code before the test? Delete it. Start over. No exceptions."*
>
> 先写代码后补测试？删除代码，重新开始，没有例外。

### 多代理协作机制

- **协调器-执行器分离**：主代理负责调度决策，子代理仅执行单个任务
- **上下文隔离**：子代理只接收任务描述，**不接收完整对话历史**，防止累积上下文污染判断
- **两阶段评审**：先验证规格符合性，再评审代码质量
- **防污染机制**：避免 *"accumulated context degrading judgment"*

---

## 安装与启用

### Claude Code（推荐，集成最深）

```bash
# 方式1：官方插件市场（2026年1月起）
/plugin install superpowers@claude-plugins-official

# 方式2：skills 工具
npx skills add obra/superpowers
```

### 其他平台

| 平台 | 安装命令 |
|------|----------|
| OpenAI Codex CLI | `/plugins` → 搜索 superpowers |
| Cursor | `/add-plugin superpowers` |
| OpenCode | 从 GitHub raw URL 获取 SKILL.md 指令 |
| GitHub Copilot CLI | `copilot plugin install superpowers` |
| Gemini CLI | `gemini extensions install superpowers` |

### 版本信息

- **最新版本**: v5.0.7（2026-03-31）
- **Commits**: 439+
- **Forks**: 15.5K+
- **Watchers**: 709

---

## 适用场景

| 场景 | 为什么选它 | 触发链 |
|------|-----------|--------|
| **复杂功能开发** | 自动驱动 brainstorm → plan → TDD 链，避免跳过设计 | `/brainstorm` → `/write-plan` → `/tdd` |
| **遗留 Bug 修复** | 强制根因分析，禁止症状修补 | `/investigate` → `systematic-debugging` |
| **大规模重构** | 子代理并行处理独立模块，隔离风险 | `dispatching-parallel-agents` + `using-git-worktrees` |
| **团队标准化** | 跨代理兼容，同一套纪律适用于所有工具 | 安装后自动触发 |
| **新人上手** | 内置工程最佳实践，降低个人经验依赖 | 全程自动引导 |

---

## 设计哲学

| 原则 | 含义 |
|------|------|
| **Test-Driven Development** | 测试先行，永远 |
| **Systematic over ad-hoc** | 流程优先于猜测 |
| **Complexity reduction** | 简化是首要目标 |
| **Evidence over claims** | 宣称成功前必须有证据 |

### 纪律 vs 灵活性的边界

- **刚性约束**：TDD 循环、根因分析、代码审查阻断严重问题
- **灵活适应**：头脑风暴的提问方式、计划的任务粒度、重构的具体策略

---

## L2 框架横向对比

| 维度 | superpowers | gstack | GSD | BMAD-METHOD | spec-kit | ECC |
|------|-------------|--------|-----|-------------|----------|-----|
| Stars | 175K | 81.8K | 53.9K | 43K+ | 90.6K | - |
| 约束类型 | **行为规范** | 角色约束 | 迭代约束 | 角色+流程 | 规范约束 | 跨平台优化 |
| TDD 强制 | **✓ 核心** | ○ 隐含 | ○ tdd_mode | ○ TEA | ○ 支持 | - |
| 角色定义 | - | ✓ 23 专家 | - | ✓ 21+ 角色 | - | - |
| 技能数量 | 14 | 23+8 | 86+33 | 21+ 角色 | - | 185+ |
| 兼容工具 | 6 种 | 10 种 | CC 为主 | CC 为主 | CC+VS Code | 6 种+ |
| 子代理深度 | **✓ 原生支持** | ✓ 支持 | ○ 有限 | ○ 有限 | - | ✓ 支持 |
| 代码审查 | **✓ 独立子代理** | ✓ /review | ○ 阶段内 | ○ 角色负责 | - | - |

> 完整对比见 [L2_框架对比总览](L2_框架对比总览.md)

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| superpowers + gstack | superpowers 提供 TDD/调试纪律，gstack 提供角色分工（CEO/设计/工程审查） |
| superpowers + spec-kit | superpowers 的 TDD 强制配合 spec-kit 的 Spec 先行，实现「规范→测试→实现」闭环 |
| superpowers + ECC | ECC 提供跨平台性能优化技能，superpowers 保证优化过程遵循 TDD |

---

## 实战记录

（待填充 — 建议记录每次使用 superpowers 完成的具体任务、遇到的问题和优化心得）

---

> **更新**: 2026-05-02
> **状态**: active（已安装，v5.0.7）
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [TDD强制循环](../30_原子层-可复用技能/L2约束技能/TDD强制循环.md) | [实践索引](../40_场景实战/index.md)
