---
slug: resources/learn-claude-code
---

# Claude Code 核心能力指南：18 个让你效率翻倍的技巧

> OpenCode + OMO Slim 用户也能对号入座

Claude Code 不只是个能写代码的 AI 终端——它有一套完整的**子代理编排、任务管理、后台监控**系统。掌握这些能力，你才能真正发挥它的上限。

本文按「由核心到进阶」的顺序，带你过一遍最关键的 18 项能力，并标注 OpenCode + OMO Slim 的对应用法。

---

## 一、子代理：让 AI 自己派活

### 1. Agent 子代理系统

Claude Code 可以在**独立上下文窗口**中 spawn 子代理，结果返回主对话。核心用法：

```
# 让 Haiku 做低成本代码搜索（比主模型快 10x）
"用 Explore agent 搜索认证模块"

# 后台并行，不阻塞主对话
"在后台审查 src/auth/ 的代码质量"

# Worktree 隔离，并行改文件不冲突
"在隔离环境重构数据库层"
```

**6 种内置子代理**：Explore（代码搜索）、Plan（规划）、General-purpose（全能）、code-reviewer（审查）、code-architect（架构）、code-explorer（深度分析）。

**自定义子代理**：在 `.claude/agents/` 下创建 `.md` 文件即可。

> **OpenCode 对应**：`@explorer`、`@oracle`、`@reviewer` 等预定义 agent；`variant: "low"`/`"max"` 控制模型层级。

### 2. Workflow 工作流编排

大规模任务（审计 50 个文件、多源研究、批量迁移）需要**脚本化编排**。

```
# 触发方式：加 ultracode 关键词
"ultracode: 审计 src/routes/ 下所有 API 端点"

# 或用内置深度研究
/deep-research React Server Components 的性能影响
```

核心原语只有 4 个：
- **`pipeline(items, stage1, stage2)`** — 项目流水线，A 在 stage3 时 B 可能还在 stage1
- **`parallel([task1, task2])`** — 全部并行，等所有完成
- **`phase('Research')`** — 进度分组
- **`log()`** — 进度消息

约束：最多 16 并发 agent，单次最多 1000 agent。

运行后按 `/workflows` → `s` 可保存为可复用脚本。

> **OpenCode 对应**：Orchestrator 并行派发 specialist（实验性，需环境变量开启）；`/subtask` 做串行子任务链。

### 3. Agent Teams 多代理团队（实验性）

当子代理不够用时——多个 Claude 实例**互相通信、自协调**。

```
// settings.json
{ "env": { "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1" } }
```

**vs 子代理的关键区别**：Teammate 之间可以直接 `SendMessage`，共享任务列表，不全靠主 agent 调度。代价是每个 teammate 都是完整 Claude 实例，token 成本更高。

最佳实践：3-5 个 teammate，每人 5-6 个任务。

> **OpenCode 对应**：OMO Slim 的 Orchestrator 统一协调 7-8 个 specialist，agent 间不直接通信。

---

## 二、任务管理：复杂工作的导航仪

### 4. Task 任务管理

3 步以上的任务，让 Claude 自己建任务列表并追踪依赖：

```
"实现用户认证系统"  → Claude 自动创建：设计 schema → 写 API → 写测试 → 集成
```

状态流转：`pending → in_progress → completed`

支持依赖链：Task 2 依赖 Task 1 完成后才能开始。

> **OpenCode 对应**：Orchestrator 内置 todo 管理，自动 todo continuation。

### 5. Plan 规划模式

编码前先做只读探索，方案写好再动手：

```
/plan 重构认证系统
```

Claude 会：搜索相关代码 → 分析依赖 → 输出方案供你审批 → 方案存入 `.claude/plans/`。

> **OpenCode 对应**：Tab 切换到 Plan agent（只读模式）。

---

## 三、后台能力：离开也不停

### 6. Monitor 后台监控

让 Claude **持续盯住**日志、CI、文件变化：

```
"监控 deploy.log 中的 ERROR"
"监控 PR #123 的 CI 检查完成情况"
```

`persistent: true` 可在整个会话生命周期运行。匹配到条件时自动通知。

注意：grep 要加 `--line-buffered`，覆盖成功和失败两种状态。

> **OpenCode 对应**：无直接对应，需外部 tmux/zellij 面板。

### 7. CronCreate 定时任务

```
"3 点提醒我推分支"                    → 一次性
"every morning around 9, run smoke test" → 周期性
/loop 5m check if deploy finished         → 快速循环
```

`durable: true` 可持久化到 `.claude/scheduled_tasks.json`，重启后仍在。重复任务 7 天自动过期。

> **OpenCode 对应**：无直接对应，需外部 cron + CLI。

### 8. PushNotification 推送通知

长任务完成时推到桌面甚至手机（需连接 Remote Control）：

```
PushNotification({ message: "构建完成，3 个测试失败", status: "proactive" })
```

原则：只在用户可能离开时发，不为常规进度打扰。

> **OpenCode 对应**：无直接对应。

---

## 四、隔离与安全：不怕搞坏

### 9. Worktree 隔离工作区

在独立 git worktree 中工作，不影响主分支：

```bash
claude --worktree feature-auth     # 指定名称
claude --worktree                  # 随机名称
```

子代理也能设 `isolation: "worktree"` 获得临时隔离。无变更自动清理。

> **OpenCode 对应**：无直接对应，需手动 `git worktree add`。

### 10. Permission 权限模式

6 种模式从松到严：

| 模式 | 说明 |
|------|------|
| `default` | 首次每个工具提示 |
| `acceptEdits` | 自动接受文件编辑 |
| `plan` | 只读，不允许编辑 |
| `auto` | 全自动（后台安全分类器） |
| `bypassPermissions` | 跳过所有提示 |

规则语法支持 glob 通配：`Bash(npm run *)`、`Read(src/api/**)`。

评估顺序：**deny → ask → allow**。

> **OpenCode 对应**：Agent 的 `permission` 配置（allow/ask/deny），评估顺序相反（last-match-wins）。

---

## 五、技能与配置：可复用的指令

### 11. Skill 技能系统

按需加载的指令集——不调用不占上下文：

```
.claude/skills/pr-review/
├── SKILL.md           # 主指令
├── template.md        # 模板（可选）
└── examples/          # 示例（可选）
```

调用：`/pr-review` 或自然语言匹配。

亮点功能：**动态上下文注入**——用 `` !`gh pr diff` `` 在 skill 加载时自动执行命令注入结果。

> **OpenCode 对应**：`.opencode/skills/*/SKILL.md` 格式兼容，调用方式相同。

### 12. CLAUDE.md 项目配置

四层加载（从广到窄）：企业管理 → 用户全局 `~/.claude/CLAUDE.md` → 项目 `./CLAUDE.md` → 本地 `CLAUDE.local.md`。

关键：**不超过 200 行**，具体化写规则（"2 空格缩进" 而非 "格式化代码"）。

支持路径条件规则（`.claude/rules/`）和 `@import` 导入。

> **OpenCode 对应**：项目配置 + `~/.config/opencode/` 全局配置；无路径条件规则和 import。

### 13. Hooks 钩子系统

在生命周期事件时自动执行脚本：

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Write|Edit",
      "hooks": [{ "type": "command", "command": "npx prettier --write $CLAUDE_FILE_PATHS" }]
    }]
  }
}
```

20+ 事件类型：`PreToolUse`（可拦截）、`Stop`、`FileChanged`、`SubagentStart`...

Exit Code 语义：`0` 成功、`2` 阻止操作（stderr 反馈给 Claude）。

> **OpenCode 对应**：无直接对应。

---

## 六、代码智能：不只是补全

### 14. LSP 代码智能

通过语言服务器获取 9 种分析操作：

```
goToDefinition / findReferences / hover / documentSymbol
workspaceSymbol / goToImplementation / incomingCalls / outgoingCalls
```

无需权限，前提是装了对应语言的 LSP 插件。

> **OpenCode 对应**：OpenCode 原生 LSP 集成，同样支持。

### 15. MCP Server 集成

通过 Model Context Protocol 扩展能力：

```bash
claude mcp add --transport http notion https://mcp.notion.com
claude mcp add --transport stdio filesystem -- npx @anthropic/mcp-filesystem
```

三个亮点：
- **Tool Search**：MCP 工具按需发现，不加载全部节省上下文
- **OAuth 2.0** 认证自动发现
- **`claude mcp serve`**：让 Claude Code 自己当 MCP 服务器

> **OpenCode 对应**：原生 MCP 支持，但无 Tool Search 和 `mcp serve`。

---

## 七、上下文管理：别让窗口爆了

### 16. Context 上下文管理

```
/context          # 彩色网格显示上下文使用 + 优化建议
/compact 只关注认证模块  # 带聚焦的压缩
```

**节省上下文的 5 个技巧**：
1. `/btw <问题>` — 侧问题不进对话历史
2. 子代理 — 研究在隔离上下文中跑，只返回摘要
3. Explore 子代理用 Haiku — 快且便宜
4. `/compact` — 定期压缩
5. `/batch` — worktree 隔离子任务

**Auto Memory**（默认启用）：Claude 自动把构建命令、调试经验、架构认知存到 `~/.claude/projects/<项目>/memory/`，下次对话自动加载。

> **OpenCode 对应**：Orchestrator 自动 compaction；无 Auto Memory 和 `/btw`。

---

## 八、远程与云端：笔记本关了也能跑

### 17. Remote Control & Routines

**Remote Control**：把终端会话接到 claude.ai，或把 web 会话拉到终端。

**Routines**（Pro/Max/Team）：保存的 Claude Code 配置，在 Anthropic 云端运行。

三种触发方式：
- **Schedule** — cron 定时，最小间隔 1 小时
- **API** — HTTP POST + Bearer token
- **GitHub** — PR/Release 事件触发

> **OpenCode 对应**：无对应。这是 Claude Code 的独占优势。

---

## 九、速查：常用命令

| 类别 | 命令 | 说明 |
|------|------|------|
| **设置** | `/init` `/config` `/permissions` `/mcp` | 项目初始化和配置 |
| **执行** | `/plan` `/model` `/effort` `/compact` `/fast` | 规划、模型切换、努力级别 |
| **审查** | `/diff` `/code-review --fix` `/simplify` `/review` | 代码审查和简化 |
| **并行** | `/bg` `/batch` `/tasks` `/loop` `/workflows` | 后台和并行管理 |
| **会话** | `/clear` `/resume` `/rename` `/export` | 会话管理 |
| **诊断** | `/usage` `/doctor` `/context` `/skills` | 状态查看 |

---

## 总结：Claude Code vs OpenCode + OMO Slim

| 维度 | Claude Code 更强 | OpenCode + OMO 更强 |
|------|------------------|---------------------|
| 并行编排 | Workflow pipeline/parallel（成熟） | — |
| 结构化输出 | schema 强制 JSON | — |
| Worktree 隔离 | 原生 + 子代理自动 | — |
| 定时/后台 | Cron + Monitor + Push | — |
| 持久记忆 | Auto Memory | — |
| 钩子系统 | 20+ 事件 | — |
| 云端自动化 | Routines | — |
| 模型灵活性 | — | 多 provider 混用 |
| 成本控制 | — | 多模型 tier 路由 |
| 多模型共识 | — | Council agent 独有 |

**一句话**：Claude Code 在编排深度和平台集成上领先，OpenCode + OMO Slim 在模型灵活性和成本优化上有独到之处。两者不是替代关系，按场景选型即可。
