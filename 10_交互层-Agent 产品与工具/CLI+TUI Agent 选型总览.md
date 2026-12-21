---
slug: l1/overview

title: CLI+TUI Agent 选型总览
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - 选型分析
---


# CLI+TUI Agent 选型总览

> 覆盖 Claude Code / Codex CLI / Gemini CLI / OpenCode / Aider / Pi / Kilo / DeepSeek-TUI / Qwen Code 的横向对比与决策指南。
>
> 更新日期：2026-05-11

---

## 一、完整矩阵（9 工具）

| 维度 | Claude Code | Codex CLI | Gemini CLI | OpenCode | Aider | Pi | Kilo | DeepSeek-TUI | Qwen Code |
|------|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **定价** | $20-200/月 | $20-200/月 | ⭐ 免费 1K/天 | 免费 BYOK | 免费 BYOK | 免费 BYOK | 免费 BYOK | 免费 BYOK | 免费 BYOK |
| **模型支持** | 仅 Claude | 仅 GPT-5 | Gemini 3.1 | 75+ 提供商 | 75+ 模型 | 15+ 提供商 | 500+ 市场 | 仅 DeepSeek | Qwen 专用 |
| **上下文** | 200K-1M | 400K | ⭐ 1M 免费 | 模型依赖 | 模型依赖 | 模型依赖 | 模型依赖 | 1M | 模型依赖 |
| **执行环境** | 本地 | ⭐ 云端沙箱 | 本地 | 本地 | 本地 | 本地 | IDE 扩展 | 本地 | 本地 |
| **Git 集成** | 良好 | 原生 PR | 基础 | 良好 | ⭐ 自动提交 | 基础 | 良好 | 良好 | 良好 |
| **子代理** | ✅ Task | ✅ 显式编排 | ❌ | ✅ 多会话 | ❌ | ❌ | ✅ Orchestrator | ✅ RLM | ❌ |
| **LSP** | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **MCP** | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ |
| **开源** | ❌ | ✅ Apache | ✅ Apache | ✅ MIT | ✅ Apache | ✅ MIT | ✅ MIT | ✅ MIT | ✅ Apache |
| **速度** | 快 | ⭐ 极快 | 快 | 慢 ~78% | 快 | 快 | 快 | ⭐ 极快 | 快 |
| **最佳场景** | 复杂重构 | 批量/云端 | 免费探索 | 通用开源 | Git 安全 | 极简可控 | IDE 增强 | DeepSeek 专用 | 国产/本地 |

---

## 二、关键约束：必须使用 Kimi / MiMo 2.5 / DeepSeek V4

> **Claude Code / Codex CLI / Gemini CLI / Qwen Code 均锁死或偏向自家模型**。若必须用国产第三方模型，**OpenCode / Aider / Pi / DeepSeek-TUI 是官方可行选择**。

| 工具 | Kimi | MiMo 2.5 | DeepSeek V4 | 备注 |
|------|:---:|:---:|:---:|:---|
| **OpenCode** | ✅ 内置 | ✅ OpenCode Go | ✅ 官方文档 | 最完善 |
| **Aider** | ✅ 兼容 | ✅ 兼容 | ✅ 兼容 | Git 最强 |
| **Pi** | ✅ 自定义 | ✅ 自定义 | ✅ 自定义 | 极简可控 |
| **DeepSeek-TUI** | ❌ | ❌ | ⭐ 原生最优 | 专用 |
| **Kilo** | ✅ 市场有 | ✅ 市场有 | ✅ 市场有 | IDE 层 |

---

## 三、按场景速查

| 你的情况 | 最佳选择 | 理由 |
|---------|---------|------|
| **综合最强，不想折腾** | **OpenCode** | 功能最全、TUI 最好、原生支持所有目标模型 |
| **免费到极致** | **Gemini CLI** | 1K req/天 + 1M 上下文，零成本入门 |
| **Git 历史不可妥协** | **Aider** | 自动提交 + 原子回滚是唯一安全网 |
| **批量任务 / 云端执行** | **Codex CLI** | 沙箱隔离 + 异步队列 + 原生 PR |
| **只用 DeepSeek V4** | **DeepSeek-TUI** | RLM 并行子 Agent + Rust 性能 |
| **极简主义 + 完全可控** | **Pi** | 200 token prompt，4 工具，其余自己定义 |
| **离不开 VS Code** | **Kilo Code** | IDE 原生 + 基于 OpenCode |
| **国产模型 / 本地运行** | **Qwen Code** | 7B 可本地 + 阿里云百炼一体化 |
| **系统架构 / Planning-first** | **Goose**（框架型） | Block 出品，Recipes，MCP-UI |
| **自学习 / 持久记忆** | **Hermes Agent**（框架型） | GEPA 闭环，300+ 模型，跨平台消息 |

---

## 四、双轨制推荐

```bash
# 主力（复杂交互 + 架构）
opencode        # 配 DeepSeek V4 Pro + Kimi K2.5

# 辅助（Git 审计 + 批量）
aider --model deepseek/deepseek-v4-pro
gemini "快速探索这个仓库的架构"

# 轻量实验
pi              # 配 MiMo 2.5
```

---

## 五、特别注意事项

1. **Claude Code BASE_URL Hack 不可行**：改 `ANTHROPIC_BASE_URL` 指向第三方网关虽能让普通聊天走 Kimi，但 Agent 模式的 tool calling 硬编码 Anthropic 协议，会崩溃（`Process failed after 0 turns`）。
2. **Gemini CLI 免费 tier 陷阱**：Workspace 账号若无 Code Assist license，限制为 250 req/天且仅 Flash 模型。用 `/stats model` 确认。
3. **Codex CLI 隐私**：代码上传至 OpenAI 云端容器，合规敏感团队需谨慎。
4. **模型即核心**：Agent 工具差异在缩小，真正决定输出的是**你选的模型**。BYOK 工具的价值在于 5 秒切换。

---

> **相关**：[Claude Code](CLI+TUI/Claude Code/Claude Code.md) | [Codex CLI](CLI+TUI/Codex CLI.md) | [Gemini CLI](CLI+TUI/Gemini CLI.md) | [OpenCode](CLI+TUI/OpenCode/OpenCode.md) | [Aider](CLI+TUI/Aider.md) | [Pi](CLI+TUI/Pi.md) | [Kilo](CLI+TUI/Kilo.md) | [DeepSeek-TUI](CLI+TUI/DeepSeek-TUI.md) | [Qwen Code](CLI+TUI/Qwen Code.md) | [终端工具对比与选型](../00_环境与基础设施/终端与 Shell/终端工具对比与选型.md)
