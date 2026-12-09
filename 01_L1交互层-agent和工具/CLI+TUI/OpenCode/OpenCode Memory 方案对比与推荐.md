---
slug: l1/cli-tui/opencode/memory

title: OpenCode Memory 方案对比与推荐
tags:
  - 知识库/L1
  - AI工具/OpenCode
  - 工具配置/Memory
  - 选型分析
---


# OpenCode Memory 方案对比与推荐

> OpenCode 默认**无状态**——每次新会话从零开始。本文对比所有可用的跨会话记忆方案，并给出针对性推荐。
>
> 关联：[OpenCode](OpenCode.md) | [oh-my-opencode](../../oh-my-opencode/oh-my-opencode.md)

---

## 为什么需要 Memory

OpenCode 的会话隔离设计带来两个痛点：

1. **重复交代上下文**：昨天解释过的项目架构、编码偏好，今天需要重新说一遍
2. **决策丢失**：上周排除过的方案、修复过的 bug 模式，本周又会被重新提出

Claude (claude.ai) 的 Memory 系统解决了这个问题：自动提取对话中的重要信息，跨会话持久化，并在相关新对话中自动注入。

**OpenCode 原生已支持的静态记忆**：
- `AGENTS.md`（项目级）— 手动维护，自动加载
- `~/.config/opencode/AGENTS.md`（用户级）— 全局偏好

**缺失的是**：自动从对话中提取、动态更新、语义检索的能力。

---

## OpenCode 原生状态

| 维度 | 现状 |
|------|------|
| 自动提取记忆 | ❌ 无（GitHub #20322 有人正在做 PR） |
| 跨会话持久化 | ⚠️ SQLite 存会话状态，可恢复**中断的会话**，但不是"记忆" |
| 自动注入上下文 | ❌ 无 |
| 静态项目记忆 | ✅ `AGENTS.md` 自动加载 |
| 用户管理记忆 | ❌ 无 |

---

## 现有方案全面对比

### 1. opencode-brain ⭐ 最轻量

| 维度 | 详情 |
|------|------|
| 安装 | `npm install opencode-brain` + `opencode.json` 加 plugin |
| 存储 | 单文件 `.claude/mind.mv2`（项目根目录） |
| 依赖 | 无数据库、无云、无 API key |
| 捕获内容 | Tool 输出、session 决策、bug 修复、代码模式 |
| 自动注入 | ✅ 新 session 开始时自动读取 |
| 跨工具 | ✅ 兼容 claude-brain |
| 共享 | `git commit` / `scp` / 发给队友 |

**优势**：极简、零配置、纯本地、可版本控制、完全隐私
**劣势**：无语义检索，记忆量大时可能不够精准

---

### 2. mcp-memory ⭐ 纯本地 Markdown

| 维度 | 详情 |
|------|------|
| 安装 | `npm install -g mcp-memory` |
| 存储 | 本地 markdown 文件（YAML frontmatter） |
| 依赖 | 纯本地，无云 |
| 核心工具 | `memory_create/search/get/delete`, `journal_log`, `soul_update`, `user_update` |
| 自动注入 | ✅ `memory://soul`、`memory://user`、`memory://rules` 自动注入 context |
| 跨工具 | ✅ Claude Code / Cursor / Codex / OpenCode 共用 |

**优势**：MCP 标准、跨工具通用、结构化存储、有日志和 persona 管理
**劣势**：需要手动调用工具（非全自动），配置稍多

---

### 3. Hindsight (@vectorize-io/opencode-hindsight)

| 维度 | 详情 |
|------|------|
| 安装 | `npm install @vectorize-io/opencode-hindsight` |
| 模式 | **自动 hooks** + 显式工具 |
| 自动 recall | ✅ Session 开始时自动注入 system prompt |
| 自动 retain | ✅ Session idle 时自动保留对话 |
| 显式工具 | `hindsight_retain` / `recall` / `reflect` |
| 隔离 | Bank ID 支持（静态/动态按项目隔离） |
| 依赖 | 默认走 Hindsight Cloud，可 self-hosted |

**优势**：体验最接近 Claude Memory，全自动，语义检索
**劣势**：Cloud 版有隐私顾虑，self-hosted 需要额外部署

---

### 4. Roampal

| 维度 | 详情 |
|------|------|
| 安装 | `pip install roampal` |
| 机制 | MCP server，自动注入上下文 |
| 特色 | **Outcome scoring** — 好建议 promoted，坏建议 demoted |
| 存储 | 5 个 collection：working(24h), history(30天), patterns(持久), memory_bank(永久), books(文档) |
| 依赖 | 需 MCP 配置 |

**优势**：反馈闭环设计先进，能自我进化
**劣势**：项目较新，成熟度待验证

---

### 5. AIDE

| 维度 | 详情 |
|------|------|
| 安装 | `bunx @jmylchreest/aide-plugin install` |
| 功能 | Memory + Decisions + Code Index + Swarm + 34 MCP tools |
| 跨平台 | Claude Code / OpenCode / Codex CLI |

**优势**：功能最全，一站式解决
**劣势**：**太重**，和 OMO 类似的心智负担

---

### 6. Mem0 MCP

| 维度 | 详情 |
|------|------|
| 安装 | `pip install mem0-mcp-server` |
| 免费版 | 10,000 记忆 + 1,000 检索/月 |
| Pro | Graph memory（关系追踪），$249/月 |

**优势**：Semantic search + Graph memory，功能最强
**劣势**：云服务依赖，不符合隐私优先场景

---

## 推荐矩阵

| 你的情况 | 推荐方案 | 理由 |
|---------|---------|------|
| **极简主义、零配置、纯本地** | **opencode-brain** | 单文件、无依赖、自动注入、可 git 管理 |
| **跨工具通用**（OpenCode + Claude Code + Cursor） | **mcp-memory** | MCP 标准、纯本地 markdown、结构化存储 |
| **全自动体验**（最接近 Claude Memory） | **Hindsight (self-hosted)** | 自动 recall/retain、语义检索、Bank 隔离 |
| **反馈闭环**（希望记忆自我进化） | Roampal | Outcome scoring，好坏自筛选 |
| **功能全都要** | AIDE | Memory + Code Index + Swarm，但很重 |
| **云优先、预算充足** | Mem0 | 最强功能，但有云服务依赖 |

---

## 针对当前用户的推荐

> 用户画像：OpenCode + Kimi/MiMo provider、隐私敏感、觉得 OMO 太重、追求终端原生体验

**首选：opencode-brain**

理由：
1. **最轻量**：安装只需一行，配置只需改一个 JSON 字段
2. **最隐私**：单文件本地存储，无网络请求，无云服务
3. **最透明**：`.claude/mind.mv2` 是人类可读的文件，可随时查看、编辑、删除
4. **可版本控制**：`git diff` 能看到记忆的变更历史

**次选：mcp-memory**

如果需要：
- 跨多个 AI 工具共享同一套记忆
- 更结构化的存储（分类、journal、soul/persona）
- 手动精确控制哪些信息存入记忆

---

## 快速上手

### opencode-brain（1 分钟）

```bash
# 1. 安装
npm install opencode-brain

# 2. 编辑 ~/.config/opencode/opencode.json
{
  "plugin": ["opencode-brain"]
}

# 3. 重启 OpenCode，完成
```

记忆文件位置：`your-project/.claude/mind.mv2`

---

### mcp-memory（5 分钟）

```bash
# 1. 安装
npm install -g mcp-memory

# 2. 在 ~/.config/opencode/opencode.json 中添加 MCP server
{
  "mcpServers": {
    "memory": {
      "command": "mcp-memory",
      "args": []
    }
  }
}

# 3. 在 AGENTS.md 或规则中添加使用指令：
# "Use the mcp-memory MCP tools for ALL persistent memory..."
```

---

## 手动轻量方案（不装任何插件）

如果暂时不想引入任何外部依赖，可以用 OpenCode 原生机制：

**项目级记忆**：
```bash
# 项目根目录
cat > AGENTS.md << 'EOF'
# 项目记忆

## 技术栈
- TypeScript + Node.js
- 测试框架：Vitest

## 编码规范
- 使用箭头函数
- 显式返回类型
- 2 空格缩进

## 已知陷阱
- auth/refresh.ts：token 在活跃请求期间过期会导致刷新失败
EOF
```

**用户级记忆**：
```bash
# 全局
cat > ~/.config/opencode/AGENTS.md << 'EOF'
# 个人偏好

- 优先使用 pnpm，不是 npm
- 不喜欢 lodash，优先原生方法
- 调试时喜欢先打日志而不是直接断点
EOF
```

OpenCode 会自动加载这两级 `AGENTS.md`。

> 缺点：纯手动维护，不会自动从对话中提取新信息。

---

## 未来关注

- **OpenCode 原生 auto-memory**：GitHub issue #20322 正在开发 PR，计划实现从 session 事件自动提取模式 → SQLite → 生成 `.opencode/MEMORY.md` → 自动注入 system prompt
- **Claude Code Session Memory**：Claude Code 已推出原生 session memory，OpenCode 可能跟进类似机制

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [OpenCode](OpenCode.md) | [oh-my-opencode](../../oh-my-opencode/oh-my-opencode.md) | AGENTS.md 最佳实践
