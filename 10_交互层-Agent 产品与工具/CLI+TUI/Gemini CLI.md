---
slug: l1/cli-tui/gemini

title: Gemini CLI
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - AI工具/Gemini-CLI
---


# Gemini CLI

> CLI+TUI组 · Google 官方终端 AI Agent · 免费 tier 最慷慨
>
> GitHub: 103K Stars | Apache 2.0 | 官网: github.com/google-gemini/gemini-cli

---

## 一句话定位

Google 出品的开源终端 AI Agent，以 **1,000 次/天免费额度 + 1M token 上下文** 成为预算敏感开发者的首选入口。

---

## 核心机制

| 特性 | 说明 |
|------|------|
| **免费 tier** | 个人 Google 账号：60 req/min，1,000 req/天，零信用卡 |
| **1M 上下文** | Gemini 3.1 Pro 原生支持，比 Claude Code 订阅版 200K 大 5 倍 |
| **Google Search grounding** | 实时搜索最新文档、Stack Overflow，查 API 用法极快 |
| **多模态** | `@filename.pdf` / `@screenshot.png` 直接读取 |
| **MCP 支持** | 生态快速增长中 |
| **PTY shell** | 支持交互式命令执行 |

---

## 快速上手

```bash
# 安装
npm install -g @google/gemini-cli

# 首次启动（自动引导登录）
gemini

# 查看当前配额和模型
/stats model

# 使用本地文件作为上下文
gemini "分析这张架构图" @diagram.png
```

---

## 代表工作流

**免费探索大型代码库：**
```bash
# 将整个仓库丢给 Gemini（1M 上下文容纳 5-10 万行代码）
gemini "解释这个项目的数据流，从用户请求到数据库写入的完整路径"
```

**实时查文档 + 编码：**
```bash
# Google Search grounding 自动补充最新 API 信息
gemini "React 19 use() hook 的最新用法是什么？给我一个完整示例"
```

---

## 适用场景

- **学生 / 开源贡献者 / 预算敏感**：免费 tier 足够日常轻度开发
- **大型代码库探索**：1M 上下文无需手动筛选文件
- **快速原型**：免费额度适合 spike 和实验
- **多模态任务**：需要同时处理 PDF、截图、代码的场景

## 不适用场景

- **生产级复杂重构**：深度推理弱于 Claude Opus，容易过度自信
- **子 Agent 并行**：单 Agent 架构，复杂多步任务需手动拆分
- **离线环境**：必须联网（Google 账号 + Gemini API）

---

## TUI 组横向对比

| 维度 | Gemini CLI | Claude Code | OpenCode | Aider |
|------|:--:|:--:|:--:|:--:|
| 定价 | ⭐ 免费（1K req/天） | $20-200/月 | 免费（BYOK） | 免费（BYOK） |
| 模型 | Gemini 3.1 Pro | 仅 Claude | 75+ 提供商 | 75+ 模型 |
| 上下文 | ⭐ 1M | 200K-1M | 模型依赖 | 模型依赖 |
| Git 集成 | 基础 | 良好 | 良好 | ⭐ 自动提交 |
| 子代理 | ❌ | ✅ | ✅ | ❌ |
| Search | ⭐ Google 原生 | ❌ | ❌ | ❌ |
| 开源 | ✅ Apache 2.0 | ❌ | ✅ MIT | ✅ Apache 2.0 |

---

## 注意事项

1. **免费版 vs 付费版差异**：Workspace 账号若无 Code Assist license，限制为 250 req/天且仅 Flash 模型。用 `/stats model` 确认当前 tier。
2. **输出过度自信**：Gemini 会流利地产出代码并自信陈述，但可能包含过时库版本或细微逻辑错误。生产代码必须人工 review。
3. **长上下文可靠性**：虽然标称 1M，但实际复杂推理的有效可靠上下文约为 200K-300K。

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [CLI+TUI Agent 选型总览](../CLI+TUI Agent 选型总览.md) | [Claude Code](Claude Code/Claude Code.md) | [OpenCode](OpenCode/OpenCode.md)
