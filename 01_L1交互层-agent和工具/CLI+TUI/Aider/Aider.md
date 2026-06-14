---
title: Aider
tags:
  - 知识库/L1
  - AI工具/TUI
  - AI工具/Aider
aliases:
  - 快速入门
  - Aider
date: 2026-04-29
status: active
---

# Aider

> TUI组 · 终端原生AI编程工具 · 结对编程模式

## 核心功能

- **Git-First 架构**：每次 AI 编辑自动提交，原子化回滚
- **Architect / Editor 双模型**：规划与实现分离，省钱且可靠
- **Repo Map**：自动构建代码库地图，理解跨文件依赖
- **100+ 编程语言**：覆盖比 OpenCode 更广
- **自动 Lint/Test 循环**：每次提交后自动运行测试，失败则自修复

## 快速上手

```bash
# 安装
pip install aider-chat

# 启动（带项目上下文）
aider --read CONVENTIONS.md --read docs/architecture.md

# Architect 模式（复杂任务）
aider --architect --model claude-sonnet-4-6

# 使用 DeepSeek V4（推荐配置）
aider --model deepseek/deepseek-v4-pro --editor-model deepseek/deepseek-v4-flash

# 使用 Kimi K2.5
aider --model openai/moonshotai/kimi-k2.5
```

## TUI 组横向对比

| 维度 | Aider | Claude Code | OpenCode | Pi |
|------|---------|-------------|-------------|-------------|
| 定价 | 免费（BYOK） | $20-200/月 | 免费（BYOK） | 免费（BYOK） |
| 模型支持 | 75+ 模型 | 仅 Claude | 75+ 提供商 | 15+ 提供商 |
| 上下文窗口 | 模型依赖 | 200K-1M | 模型依赖 | 模型依赖 |
| Git集成深度 | ⭐ 自动提交 | 良好 | 良好（手动） | 基础 |
| 子代理/并行 | ❌ | ✅ Task | ✅ 多会话 | ❌ |
| 沙箱隔离 | ❌ | ❌ | ❌ | ❌ |
| LSP 支持 | ❌ | ❌ | ✅ | ❌ |
| MCP 支持 | ❌（截至 Apr 2026） | ✅ | ✅ | ✅ |

> 详细对比见 [[L1_产品定位矩阵]]

## 适用场景

- **增量重构**：每次一个原子改动，Git 历史清晰可 review
- **代码审计**：自动提交让每次 AI 改动都可追溯
- **双模型省钱场景**：Architect 用强模型，Editor 用快模型
- **Python 项目**：Aider 对 Python 的一等支持最强

## 国产模型配置示例

### DeepSeek V4
```bash
aider --model deepseek/deepseek-v4-pro --editor-model deepseek/deepseek-v4-flash
```

### Kimi K2.5（通过 OpenRouter 或兼容端点）
```bash
# 在 .aider.conf.yml 中配置
model: openai/moonshotai/kimi-k2.5
```

## 使用方法与配置

### 1. 快速上手

```bash
# 安装
pip install aider-chat

# 启动（带项目上下文）
aider --read CONVENTIONS.md --read docs/architecture.md

# Architect 模式（复杂任务）
aider --architect --model claude-sonnet-4-6
```

### 2. Architect 模式（设计-实现分离）

| 命令 | 作用 |
|---|---|
| `/architect` | 进入规划模式，只设计不编码 |
| `/code` | 进入实现模式，执行编码 |
| `/ask` | 只问不修改 |

**典型双步工作流：**
1. `/architect` 描述高层目标 → AI 输出实施计划
2. `/code` 执行计划 → AI 生成代码并自动提交

> 核心价值：把"设计"和"编码"分离，大幅降低大规模重构的错误率。

### 3. 配置层级（`.aider.conf.yml`）

加载优先级（后覆盖前）：
1. `~/.aider.conf.yml` — 个人全局默认
2. `.aider.conf.yml`（git 根目录）— 项目级
3. `.aider.conf.yml`（当前目录）— 子目录级
4. CLI flags — 会话级
5. 环境变量 — Shell 级

**推荐项目级配置模板：**

```yaml
# 模型
model: claude-sonnet-4-6
weak-model: claude-haiku-4-5
editor-model: claude-sonnet-4-6

# Git
auto-commits: true
dirty-commits: true
attribute-author: true

# 质量门禁
auto-lint: true
auto-test: false
lint-cmd:
  - "typescript: npm run typecheck"
  - "python: flake8 --select=E,W"
test-cmd: npm test

# 上下文
read:
  - CONVENTIONS.md
  - docs/architecture.md
map-tokens: 1024
```

### 4. 文件上下文管理

**黄金法则：Aider 只编辑你显式添加的文件，保持范围紧凑。**

| 命令 | 作用 |
|---|---|
| `/add <file>` | 加入可编辑上下文 |
| `/read <file>` | 加入只读上下文（能看到但不修改） |
| `/drop <file>` | 移除上下文 |
| `/ls` | 列出当前激活的文件 |

**Pro Tips：**
- 用 `/read` 给 AI 看类型定义、API 契约、架构文档
- 做完立即 `/drop`，保持上下文窗口干净
- 一次只加当前改动涉及的文件

### 5. Prompting 最佳实践

**原子化提问：** 每个 prompt 对应一个 concern，每个 prompt 会变成一次 git commit。

✅ Good:
> "把 `api/fetch.ts` 第 80-95 行的缓存 key 构造逻辑提取成 `buildCacheKey` 辅助函数，不要改变行为。"

❌ Bad:
> "重构 auth 模块。"（太宽泛，导致不可 review 的 messy commit）

**先给上下文再给指令：**
```bash
aider --read CONVENTIONS.md --read src/types/api.ts
```

**用 `/ask` 做方案讨论：**
```
/ask 如何用现有的 EmailService 实现密码重置流程最合适？
```
满意后输入 `go ahead`（不加 `/ask`）执行。

### 6. 会话内命令速查

| 命令 | 说明 |
|---|---|
| `/add <file>` | 添加可编辑文件 |
| `/read <file>` | 添加只读文件 |
| `/drop <file>` | 移除文件 |
| `/model <name>` | 中途切换模型 |
| `/commit` | AI 自动生成 commit message |
| `/diff` | 显示未提交变更 |
| `/undo` | 回滚最后一次 Aider 提交 |
| `/clear` | 清空聊天记录（保留文件） |
| `/reset` | 清空记录 + 移除所有文件 |
| `/run <cmd>` | 执行 shell 命令（别名 `!`） |
| `/lint` | 运行配置的 linter |
| `/test` | 运行测试命令 |
| `/tokens` | 报告 token 用量 |
| `/voice` | 语音输入 |

### 7. CONVENTIONS.md 模板

在仓库根目录创建 `CONVENTIONS.md`，启动时 `--read` 加载：

```markdown
# Conventions — [技术栈]

## 环境
- Runtime、框架版本、包管理器

## 结构
- 目录约定
- 业务逻辑 vs 路由/控制器的存放位置

## 代码风格
- 最大行宽
- 导出模式（named vs default）
- 函数组件 vs 类组件

## 错误处理
- 返回模式、异常规则

## Git
- 构建/测试命令（改动后必跑）
- console.log 策略（禁用或统一用 logger）
```

### 8. 常见反模式

| 反模式 | 修正 |
|---|---|
| 一个 prompt 做大规模重构 | 拆成 3–5 个原子 prompt |
| `/add` 太多文件"以防万一" | 保持最小集合，按需添加 |
| 忽略 commit 历史 | 每几步 `git log --oneline` 检查 |
| 模糊跟进（"再优化一下"） | 指名文件、符号、期望状态 |
| 跳过测试 | 始终运行测试，Aider 很自信但可能错 |
