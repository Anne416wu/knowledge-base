---
slug: l1/cli-tui/opencode/agent-command-skill
title: "OpenCode 扩展机制对比：Agent、Command 与 Skill 的使用场景"
tags:
  - 层/L1
  - 家族/OpenCode
  - 类型/对比
---

# OpenCode 扩展机制对比：Agent、Command 与 Skill 的使用场景

## 问题

OpenCode 提供了三种扩展机制：自定义智能体（Agent）、Slash 命令（Command）和技能（Skill）。初学者容易混淆，不知道什么场景该用哪种。

本文通过实际案例，说明三者的核心差异和选择依据。

---

## 三种机制的本质区别

### Agent（自定义智能体）

- **本质** — 独立的 AI 会话，拥有完整的上下文和工具权限
- **触发方式** — 通过 `@agent-name` 显式调用，或主会话通过 `task()` 工具调度
- **上下文** — 独立隔离，不污染主会话；可以指定不同模型
- **典型场景** — 需要隔离上下文的专项任务（如提交代码、代码审查、测试生成）

### Command（Slash 命令）

- **本质** — 预定义的提示词模板，在当前会话中直接执行
- **触发方式** — 输入 `/command-name`
- **上下文** — 共享当前会话上下文，适合需要感知对话历史的操作
- **典型场景** — 快速执行常用操作（如生成日报、格式化代码、查询状态）

### Skill（技能）

- **本质** — 结构化的知识文档，被 Agent 或主会话动态加载
- **触发方式** — Agent 根据描述自动匹配，或手动通过 `skill` 工具加载
- **上下文** — 作为参考文档注入，不直接执行操作
- **典型场景** — 领域知识沉淀（如飞书 API 用法、项目编码规范、调试流程）

---

## 实际案例：三种方式实现"提交代码"

### 方案一：Agent（推荐）

```yaml
# .opencode/agents/commit-work.md
---
description: 提交当前对话涉及的代码变更
mode: subagent
model: cuccai/GLM-5.1  # 用便宜模型隔离成本
---

你是代码提交助手，专门负责生成规范化的 Git Commit Message...
```

- **优势** — 上下文隔离，主会话不被提交细节污染；可锁定便宜模型降低成本
- **劣势** — 需要显式 `@commit-work` 调用

### 方案二：Command

```markdown
# .opencode/commands/commit.md
生成符合以下规范的 commit message：...
```

- **优势** — `/commit` 一键触发，无需切换上下文
- **劣势** — 共享当前会话上下文，长对话时 token 消耗大；无法指定不同模型

### 方案三：Skill（不推荐）

```markdown
# .claude/skills/git-commit/SKILL.md
## Git 提交规范
...
```

- **问题** — Skill 是知识文档，不能直接执行 git 命令；需要配合 Agent 或 Command 使用

---

## 选择决策树

```
是否需要独立上下文/隔离成本？
├── 是 → Agent
└── 否 → 是否需要感知当前对话历史？
    ├── 是 → Command
    └── 否 → 是知识/规范/流程文档？
        ├── 是 → Skill
        └── 否 → 直接用主会话
```

---

## 组合使用示例

```text
用户: @commit-work
     ↓
Agent 加载 Skill: git-commit-message 规范
     ↓
Agent 执行 git 命令，生成 commit message
     ↓
返回结果给主会话（只返回摘要，不暴露细节）
```

---

## 总结

- **Agent** — 隔离上下文 + 成本控制的专项任务
- **Command** — 快速触发的会话内操作
- **Skill** — 可复用的领域知识库

三者不是互斥关系，而是互补关系。合理组合可以构建高效的工作流。
---

## 关系

- **家族**：[OpenCode 家族](../OpenCode 家族.md)
- **基础**：[OpenCode](OpenCode.md)
- **相关**：[开发环境配置](开发环境配置.md)
