---
slug: l1/cli-tui/codex

title: Codex CLI
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - AI工具/Codex-CLI
---


# Codex CLI

> CLI+TUI组 · OpenAI 官方终端 Agent · 云端沙箱 + 异步并行
>
> GitHub: 79.9K Stars | Apache 2.0 | 官网: github.com/openai/codex

---

## 一句话定位

OpenAI 的开源终端编码 Agent，以 **云端沙箱执行 + 异步并行 + GPT-5 系列模型** 为核心，适合批量任务和团队协作。

---

## 核心机制

| 特性 | 说明 |
|------|------|
| **云端沙箱** | 任务在隔离容器中运行，默认断网，blast radius 可控 |
| **异步执行** | 提交任务后离线，完成后通过 PR/Slack 通知 |
| **Token 效率** | 同等任务比 Claude Code 省 ~3-4x token |
| **多代理编排** | 显式子 Agent 工作流，结构化 orchestration |
| **GitHub 原生** | 自动生成 PR、代码审查、CI 集成 |
| **三级权限** | suggest（只读建议）/ auto-edit（自动改文件）/ full-auto（全自主） |

---

## 快速上手

```bash
# macOS
brew install openai-codex-cli

# 或下载二进制
curl -L https://github.com/openai/codex/releases/latest/download/codex-$(uname -m)-apple-darwin.tar.gz | tar -xz

# 配置 API Key
export OPENAI_API_KEY=sk-...

# 启动
codex

# 非交互模式
codex -p "Fix the failing tests in auth/"
```

---

## 代表工作流

**批量 Issue 修复（云端异步）：**
```bash
# 提交一批任务到云端队列，AI 在后台处理
codex --async "Fix all TypeScript strict mode errors in packages/ui"
# → 完成后收到 GitHub PR 通知
```

**安全沙箱测试：**
```bash
# full-auto 模式下仍受沙箱保护
codex --approval-mode full-auto "Refactor the database migration scripts"
# 容器内执行，不影响本地数据库
```

---

## 适用场景

- **批量重复任务**：格式化、类型修复、文档更新等可并行化工作
- **团队 PR 审查**：自动审查并提交修复 PR
- **不可信代码实验**：沙箱隔离保证本地环境安全
- **OpenAI 生态用户**：已有 ChatGPT Plus/Pro 订阅，无缝衔接

## 不适用场景

- **深度架构设计**：GPT-5 系列推理深度弱于 Claude Opus
- **本地隐私敏感**：代码需上传到 OpenAI 云端容器
- **实时交互调试**：异步模式反馈延迟高，不如本地 Agent 即时

---

## TUI 组横向对比

| 维度 | Codex CLI | Claude Code | OpenCode | Gemini CLI |
|------|:--:|:--:|:--:|:--:|
| 定价 | $20-200/月（ChatGPT） | $20-200/月 | 免费（BYOK） | ⭐ 免费（1K/天） |
| 模型 | 仅 GPT-5 系列 | 仅 Claude | 75+ 提供商 | Gemini 3.1 Pro |
| 执行环境 | ⭐ 云端沙箱 | 本地 | 本地 | 本地 |
| 异步/并行 | ⭐ 原生支持 | 子 Agent | 多会话并行 | ❌ |
| Token 效率 | ⭐ 高（省 3-4x） | 较低 | 一般 | 一般 |
| GitHub 集成 | ⭐ PR 原生 | 通过 git | 手动/插件 | 基础 |
| 开源 | ✅ Apache 2.0 | ❌ | ✅ MIT | ✅ Apache 2.0 |

---

## 与 Claude Code 的核心差异

| 维度 | Codex CLI | Claude Code |
|------|-----------|-------------|
| 哲学 | 可配置的运行时 / 平台 | 结对编程伙伴 |
| 启动感受 | 先配置权限、沙箱、策略 | 直接进入代码，边做边规划 |
| 安全模型 | OS 内核级沙箱（Seatbelt/Landlock） | 应用层权限提示 |
| 记忆 | AGENTS.md + Explicit Memories | CLAUDE.md + Auto-memory |
| 适合用户 | 喜欢设计系统、管理编排的开发者 | 喜欢 momentum、被引导的开发者 |

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [CLI+TUI Agent 选型总览](../CLI+TUI Agent 选型总览.md) | [Claude Code](Claude Code/Claude Code.md) | [Gemini CLI](Gemini CLI.md)
