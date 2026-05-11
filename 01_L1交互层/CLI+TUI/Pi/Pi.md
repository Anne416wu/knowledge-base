---
title: Pi
tags:
  - 知识库/L1
  - AI工具/CLI+TUI
  - AI工具/Pi
aliases:
  - Pi Agent
  - Pi Coding Agent
date: 2026-05-11
status: active
---

# Pi

> CLI+TUI组 · 极简可编程终端编码框架 · 200 token 核心
>
> 官网: https://pi.dev | GitHub: 44K+ Stars

---

## 核心定位

Pi 是一个**极简终端编码 harness**，不是封装的完整产品。它提供 4 个核心工具（read / write / edit / bash）和一个 200 token 的极简 system prompt，其余一切由用户通过 TypeScript extensions 自行构建。

**与 OpenCode 的核心差异**：
- OpenCode 是"开箱即用的产品"，通过 JSON 配置和插件扩展
- Pi 是"可编程平台"，通过 25+ in-process TypeScript hooks 在运行时拦截、修改任何 agent 行为

---

## 核心特性

| 特性 | 说明 |
|------|------|
| **4 工具核心** | read / write / edit / bash，无多余工具 |
| **~200 token prompt** | 极简系统提示，让模型自由发挥 |
| **25+ TypeScript hooks** | 可拦截、替换、修改任何事件 |
| **树状会话历史** | `/tree` 导航到任意历史节点继续，可分支 |
| **15+ 提供商** | Anthropic / OpenAI / Google / Azure / Kimi / MiniMax / OpenRouter / Ollama 等 |
| **4 种运行模式** | interactive / print(JSON) / RPC / SDK |

---

## 快速上手

```bash
# 安装
npm install -g @pi/agent

# 启动
pi

# 切换模型
/model claude-sonnet-4-6
/model openai/gpt-4o

# 树状历史
/tree

# 导出会话
/export
/share  # 上传到 GitHub gist，获得分享链接
```

---

## 定制能力（核心卖点）

Pi 的 hooks 系统允许你：

- **替换整个 UI**：自定义 TUI 渲染
- **覆盖任何工具**：修改 read / write / edit / bash 的行为
- **注入自定义 system prompt**：每轮对话动态调整
- **构建多 agent 管道**：用 extensions 编排多个 agent
- **开发完整应用**：有人在 Pi 里跑过 Doom 和 Space Invaders

```typescript
// 示例：自定义 hook
export default async function () {
  return {
    "chat.params": async (input, output) => {
      // 修改每次 LLM 调用的参数
      output.temperature = 0.7;
    },
    "tool.before": async (tool, args) => {
      // 在工具执行前拦截
      if (tool === "bash" && args.includes("rm -rf")) {
        throw new Error("禁止递归删除");
      }
    },
  };
}
```

---

## TUI 组横向对比

| 维度 | Pi | Claude Code | Aider | OpenCode |
|------|---------|-------------|-------------|-------------|
| 定价 | 免费（BYOK） | $20-200/月 | 免费（BYOK） | 免费（BYOK） |
| 模型支持 | 15+ 提供商 | 仅 Claude | 75+ 模型 | 75+ 提供商 |
| 上下文窗口 | 模型依赖 | 200K-1M | 模型依赖 | 模型依赖 |
| Git集成深度 | 基础 | 良好 | ⭐ 自动提交 | 良好（手动） |
| 子代理/并行 | ❌ | ✅ Task | ❌ | ✅ 多会话 |
| 沙箱隔离 | ❌ | ❌ | ❌ | ❌ |
| 定制天花板 | ⭐ 无限 | 有限 | 有限 | 中等（JSON+插件） |
| 开箱即用 | ❌ 需 DIY | ✅ | ✅ | ✅ |

---

## 适用场景

- **高级用户 DIY**：想完全控制 agent 行为，不满足于配置文件的限制
- **企业内网特殊工作流**：需要自定义工具、认证、审批流程
- **实验性项目**：快速验证新的 agent 交互模式
- **轻量快速任务**：4 工具 + 极简 prompt，启动和运行都快

---

## 国产模型配置

Pi 通过 `models.json` 或 extensions 添加自定义 provider：

```json
{
  "providers": [
    {
      "id": "deepseek",
      "baseURL": "https://api.deepseek.com/v1",
      "apiKey": "${DEEPSEEK_API_KEY}"
    },
    {
      "id": "kimi",
      "baseURL": "https://api.moonshot.ai/v1",
      "apiKey": "${KIMI_API_KEY}"
    }
  ]
}
```

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [[CLI+TUI Agent 选型总览]] | [[OpenCode]] | [[Aider]]
