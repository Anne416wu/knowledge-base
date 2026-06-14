---
title: Claude Code
tags:
  - 知识库/L1
  - AI工具/TUI
  - AI工具/Claude-Code
aliases:
  - 快速入门
  - Claude Code
date: 2026-04-29
status: active
---

# Claude Code

> TUI组 · 终端原生AI编程工具 · Anthropic 官方出品

---

## 核心功能

- **Agentic 循环**：在终端内自主读取、编辑、执行命令、调试代码
- **1M Token 上下文**：支持整个代码库级别的理解与多文件协同编辑
- **子代理/并行**：可派生子代理处理后台任务
- **MCP 扩展**：通过 Model Context Protocol 连接外部工具（数据库、API、浏览器等）
- **Git 原生集成**：自动创建分支、提交、推送，支持 PR 生命周期管理

---

## 快速上手

```bash
# 安装
npm install -g @anthropic-ai/claude-code

# 启动（当前目录）
claude

# 带权限绕过（仅限容器/沙箱环境）
claude --dangerously-skip-permissions

# 非交互模式（管道/脚本）
claude -p "Explain this codebase" | less
```

**首次使用建议：**
1. 进入项目目录，先运行 `/ls` 和 `/grep` 熟悉代码结构
2. 创建或完善 `CLAUDE.md`（见下方），减少每次重复交代项目背景
3. 用 `@filename` 精确指定需要改动的文件，避免范围失控

---

## 深度配置与使用模式

### 1. CLAUDE.md — 项目级持久上下文

`CLAUDE.md` 相当于 Claude Code 的"系统提示词"，每次会话自动加载。

**存放位置优先级：**
- 仓库根目录 `./CLAUDE.md`（项目级，最高优先级）
- 用户全局 `~/.claude/CLAUDE.md`（跨项目通用）

**推荐模板：**

```markdown
# Project Context

## Overview
一句话描述项目 + 核心技术栈。

## Architecture
- `/packages/core` — 业务逻辑，禁止引入 HTTP 框架
- `/packages/api` — FastAPI 路由，薄包装层
- `/packages/worker` — Celery 后台任务

## Commands
- 测试：`uv run pytest packages/core/tests`
- Lint：`uv run ruff check .`
- 类型检查：`uv run mypy packages/core/src`

## Standards
- 所有公开函数必须有 docstring
- 优先 `pathlib` 而非 `os.path`
- 禁止 `print()`，统一用 `structlog`

## Testing
- 单元测试：纯 pytest
- 集成测试：PostgreSQL 用 `testcontainers`
- Mock 外部 API 用 `respx`（httpx），禁止 `requests`

## Git Workflow
- 功能分支：`git checkout -b feature/<name>`
- 原子 commit + conventional commit message
- 禁止 force-push 到 `main`
- 大规模重构前：`git stash push -m "pre-refactor checkpoint"`
```

### 2. Skills / Superpowers 体系

Claude Code 的能力分三层：

**内置工具（Native Superpowers）：**
| 工具 | 作用 |
|---|---|
| `View` | 读文件/目录 |
| `Edit` | diff 式编辑 |
| `Bash` | 执行 shell 命令 |
| `Glob` / `Grep` / `Find` | 代码库搜索 |
| `LS` | 列目录 |
| `Replace` | 快速字符串替换 |

**自定义 Slash Commands：**
在 `CLAUDE.md` 中定义项目级快捷指令：

```markdown
## Custom Commands

### /release
1. 跑全量测试：`uv run pytest`
2. bump `pyproject.toml` 版本号
3. 从上次 tag 生成 changelog
4. 打 tag 并推送

### /migrate-db
始终用 `alembic revision --autogenerate -m "<message>"`，生成后人工 review 再 upgrade。
```

**MCP（Model Context Protocol）扩展：**
- 连接外部数据源（数据库、API、文档）
- 添加自定义工具供 Claude 调用
- 常用：PostgreSQL inspector、GitHub issue manager、Figma reader

### 3. 上下文管理

| 命令/技巧 | 作用 |
|---|---|
| `/clear` | 清空对话历史（上下文漂移时重置） |
| `/compact` | 压缩长会话，保留关键信息 |
| `@filename` | 精确指定上下文文件 |
| `/ls` / `/grep` | 先理解代码库再动手 |

> **成本意识**：用 `Grep` 代替让 Claude 读所有文件；定向指定目录而非全仓库搜索。

### 4. 工作流模式

**Test-Driven Editing：**
> "Make the change, then run the relevant tests to verify, but don't stop if they fail — show me the output."

**Scratchpad Pattern：**
复杂多步重构时，让 Claude 维护 `CLAUDE_SCRATCHPAD.md` 或 `tmp/plan.md`，防止上下文过长丢失关键信息。

**Git Hygiene：**
- 始终创建 feature branch
- 保持原子 commit
- 大规模重构前先 stash checkpoint

### 5. GitHub 集成模式

- **Issue → PR**：粘贴 issue URL，Claude 读取 → 创建分支 → 实现 → 开 PR
- **Review 助手**：`gh pr view <number> --json files` 输出给 Claude 做 review
- **CI Debug**：`gh run view --log-failed | claude "fix these test failures"`

---

## TUI 组横向对比

| 维度 | Claude Code | Aider | OpenCode | Pi |
|------|---------|-------------|-------------|-------------|
| 定价 | $20-200/月 | 免费（BYOK） | 免费（BYOK） | 免费（BYOK） |
| 模型支持 | 仅 Claude 系列 | 75+ 模型 | 75+ 提供商 | 15+ 提供商 |
| 上下文窗口 | 200K-1M | 模型依赖 | 模型依赖 | 模型依赖 |
| Git集成深度 | 良好 | ⭐ 自动提交 | 良好（手动） | 基础 |
| 子代理/并行 | ✅ Task tool | ❌ | ✅ 多会话并行 | ❌ |
| 沙箱隔离 | ❌ | ❌ | ❌ | ❌ |
| LSP 支持 | ❌ | ❌ | ✅ | ❌ |
| MCP 支持 | ✅ | ❌（截至 Apr 2026） | ✅ | ✅ |

> 详细对比见 [[L1_产品定位矩阵]]

---

## 适用场景

- **代码库探索**：新接手的项目快速理解架构
- **多文件重构**：跨模块的结构性改动
- **Debug 会话**：分析错误日志 → 定位问题 → 修复 → 验证
- **自动化流程**：Issue → PR → Review → Merge 全链路
- **临时脚本**：快速生成一次性数据处理脚本

---

## 配置 Claude 切换多个模型

通过 [claude-code-router](https://github.com/musistudio/claude-code-router) 可在单一 Claude Code 会话中动态路由到不同模型商，无需反复修改环境变量。

### 1. 安装

```bash
npm install -g @anthropic-ai/claude-code
npm install -g @musistudio/claude-code-router
```

### 2. 配置多模型商

配置文件位置：`~/.claude-code-router/config.json`

**典型双商配置示例（Mimo + Kimi）：**

```json
{
  "LOG": true,
  "API_TIMEOUT_MS": 600000,
  "Providers": [
    {
      "name": "mimo",
      "api_base_url": "https://token-plan-cn.xiaomimimo.com/anthropic/v1/chat/completions",
      "api_key": "YOUR_MIMO_KEY",
      "models": ["MiMo-V2.5-Pro"]
    },
    {
      "name": "kimi",
      "api_base_url": "https://api.kimi.com/coding/v1/chat/completions",
      "api_key": "YOUR_KIMI_KEY",
      "models": ["kimi-k2.6"]
    }
  ],
  "Router": {
    "default": "mimo,MiMo-V2.5-Pro",
    "think": "kimi,kimi-k2.6"
  }
}
```

### 3. 启动与切换

```bash
ccr start        # 启动路由服务（默认端口 3456）
ccr code         # 启动 Claude Code（通过路由）
ccr restart      # 修改配置后重启
```

**会话内实时切换模型：**

| 命令 | 效果 |
|---|---|
| `/model mimo` | 切到 Mimo（当 provider 只有唯一模型时自动匹配） |
| `/model kimi` | 切到 Kimi |
| `/model think` | 切到 Router 中 `think` 路由指定的模型 |
| `/model default` | 切回默认模型 |

### 4. 关键注意事项

- **`models` 列表是声明而非白名单**：即使从列表中移除某个模型，仍可通过 `/model provider,model_name` 的完整格式调用。
- **简写切换依赖唯一模型**：若想让 `/model provider_name` 自动生效，需保证该 provider 的 `models` 数组中只有一个模型；否则需使用完整格式或 Router 路由名。
- **修改配置后必须 `ccr restart`** 才能生效。
- **MiMo 多模态差异**：`MiMo-V2.5`（标准版）支持图像/视频/音频全模态；`MiMo-V2.5-Pro` 专注 Coding/Agent，暂不完整支持多模态输入。
