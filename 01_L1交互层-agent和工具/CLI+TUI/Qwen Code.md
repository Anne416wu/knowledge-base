---
slug: l1/cli-tui/qwen

title: Qwen Code
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - AI工具/Qwen-Code
---


# Qwen Code

> CLI+TUI组 · 阿里官方终端 Agent · Qwen Coder 模型专用
>
> GitHub: 24.1K Stars | Apache 2.0

---

## 一句话定位

阿里巴巴通义千问团队出品的开源终端编码 Agent，专为 **Qwen Coder 系列模型**优化，国产模型生态的重要拼图。

---

## 核心机制

| 特性 | 说明 |
|------|------|
| **模型专用优化** | 针对 Qwen 2.5/3 Coder 的 tool calling 和代码生成调优 |
| **Workflow 工具** | 内置代码审查、文档生成、测试生成等工作流 |
| **Repo 操作** | 仓库理解、变更分析、diff 生成 |
| **多模型切换** | 支持 Qwen 系列不同尺寸模型（0.5B 到 72B+） |
| **本地友好** | 小尺寸模型可在消费级硬件本地运行 |

---

## 快速上手

```bash
# 安装
pip install qwen-code

# 配置模型（支持阿里云百炼、本地 Ollama、Hugging Face 等）
qwen config set model qwen2.5-coder-32b
qwen config set api_key YOUR_DASHSCOPE_KEY

# 启动交互模式
qwen

# 单次任务
qwen "为这个项目生成单元测试" --path ./src
```

---

## 代表工作流

**本地小模型快速编码（零成本）：**
```bash
# 配置 7B 本地模型，CPU 即可运行
qwen config set model qwen2.5-coder-7b-instruct
qwen config set provider ollama

qwen "写一个 Python 脚本，将 CSV 转为 JSONL"
```

**阿里云百炼高能力模式：**
```bash
qwen config set model qwen3-coder-240b
qwen config set provider dashscope

qwen "重构这个微服务的错误处理逻辑，统一返回格式" --path ./services
```

---

## 适用场景

- **国产模型优先策略**：团队要求使用国内模型，数据不出境
- **本地/离线开发**：7B/14B 模型可在笔记本本地运行
- **阿里云生态**：已有阿里云账号，百炼平台一体化
- **中文语境编码**：Qwen 在中文注释、变量命名理解上有优势

## 不适用场景

- ** frontier 模型需求**：Qwen Coder 能力与 Claude Opus/GPT-5 仍有差距
- **多模型灵活切换**：锁定 Qwen 生态，跨模型对比不便
- **非中文团队**：英文语境下优势不明显

---

## TUI 组横向对比

| 维度 | Qwen Code | OpenCode | DeepSeek-TUI | Gemini CLI |
|------|:--:|:--:|:--:|:--:|
| 定价 | 免费（BYOK/本地） | 免费（BYOK） | 免费（BYOK） | ⭐ 免费（1K/天） |
| 模型 | Qwen 系列专用 | 75+ 提供商 | 仅 DeepSeek | Gemini 3.1 Pro |
| 本地运行 | ⭐ 7B 可本地 | ✅ Ollama | ❌ 需 API | ❌ 需联网 |
| 中文优化 | ⭐ 原生 | 一般 | 一般 | 一般 |
| 开源 | ✅ Apache 2.0 | ✅ MIT | ✅ MIT | ✅ Apache 2.0 |

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [CLI+TUI Agent 选型总览](../CLI+TUI Agent 选型总览.md) | [OpenCode](OpenCode/OpenCode.md) | [DeepSeek-TUI](DeepSeek-TUI.md)
