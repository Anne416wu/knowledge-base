---
slug: l1/oh-my-opencode

title: oh-my-opencode
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/oh-my-opencode
stars: 32K+
约束类型: 编排插件
---


# oh-my-opencode (Oh My OpenAgent)

> 编排插件型 · OpenCode 多模型智能体编排系统 — 单代理升级为多代理团队
>
> GitHub: [code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)（原 oh-my-opencode）| Stars: **32K+** | License: MIT
>
> ✅ 官方发布: https://github.com/code-yeongyu/oh-my-opencode/releases
> 📄 安装指南: https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/refs/heads/master/docs/guide/installation.md
> 🔧 配置 Schema: https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/master/assets/oh-my-opencode.schema.json
> ⚠️ **警告**: `ohmyopencode.com` 是仿冒网站，与项目无关，请勿下载或付费

---

## 核心定位

oh-my-opencode（后 rebranded 为 **Oh My OpenAgent / OmO**）是一个为 [OpenCode](https://opencode.ai/) 设计的多模型智能体编排插件。它将单一的 AI 会话转变为**协调的专业代理团队**，核心能力是让多个不同模型的代理**并行执行**独立任务，从而将单代理升级为多代理开发团队。

核心理念：**"发射 5+ 代理并行作为后台工作者"** — 一个代理写代码时，另一个研究模式，另一个检查文档，像真实开发团队一样协作。

> 🪄 **魔法词**: 在 prompt 中加入 `ultrawork` 或 `ulw`，自动激活全部功能（并行 agent、后台任务、深度探索、 relentless execution），无需手动配置。

---

## 11 个专业代理

| 代理 | 角色 | 默认模型 | 职责 |
|------|------|----------|------|
| **Sisyphus** | 主编排器 | Claude Opus | 计划 + 委派，核心协调者 |
| **Atlas** | 任务执行指挥 | Claude Sonnet | 待办列表执行协调 |
| **Prometheus** | 战略规划 | Claude Opus | 通过交互式访谈进行战略规划 |
| **Hephaestus** | 自主深度工作者 | GPT-5.3 Codex | GPT原生，端到端探索与执行 |
| **Oracle** | 架构咨询 | GPT-5.2 | 只读架构咨询 |
| **Librarian** | 外部文档搜索 | Gemini Flash | 外部文档和代码搜索 |
| **Explore** | 代码库搜索 | Grok Code Fast | 快速代码库 grep/搜索 |
| **Multimodal-Looker** | 多模态分析 | Gemini Flash | PDF/图片/截图分析 |
| **Metis** | 预规划缺口分析 | Claude Opus | 规划前的差距分析 |
| **Momus** | 计划审查验证 | GPT-5.2 | 计划审查和验证 |
| **Sisyphus-Junior** | 分类任务执行器 | Claude Sonnet | 按类别生成的任务执行 |

### 多模型策略

每个代理根据任务类型分配**最适合的模型**：
- 视觉工程任务 → Gemini（多模态优势）
- 深度推理任务 → GPT-5.4 / Claude Opus
- 快速搜索任务 → Grok Code Fast
- 轻量快速任务 → GPT-5.4 Mini

---

## 并行执行架构

### 核心机制

- **意图分类系统**: 任务通过意图分类路由到合适的代理
- **类别模型选择**: 例如 `visual-engineering` → Gemini, `ultrabrain` → GPT-5.4
- **后台并行**: 用户可"发射 5+ 代理并行作为后台工作者"
- **Sisyphus 激进委派**: 主编排器像真实团队经理一样并行委派给专家
- ** Boulder 状态持久化**: 计划进度通过 `.sisyphus/boulder.json` 在会话中断后存活

### Categories & Skills (v3.0)

动态组合模型抽象和专业知识，创建专业子代理。

**默认 Categories：**

| Category | 默认模型 | 用途 |
|----------|----------|------|
| `visual` | `google/gemini-3-pro` | 前端、UI/UX、设计类任务（temp 0.7）|
| `business-logic` | `openai/gpt-5.2` | 后端逻辑、架构、策略推理（temp 0.1）|

自定义 category 可在配置中添加，通过 `delegate_task(category="xxx")` 调用。

### Background Tasks（后台并行任务）

oh-my-opencode 的核心差异化能力。通过 `delegate_task` 工具启动多个 AI agent 在**独立 session 中并行执行**。

**使用方式：**
```
# 启动后台任务
delegate_task(agent="explore", prompt="查找 src/auth 下的认证实现")
delegate_task(agent="librarian", prompt="研究 OAuth2 最佳实践")
delegate_task(agent="oracle", prompt="审查当前架构设计")

# 查看状态
background_output(task_id="bg_xxx")

# 取消任务
background_cancel(task_id="bg_xxx")
```

**并发控制（三级优先级）：**
```jsonc
// ~/.config/opencode/oh-my-opencode.json
{
  "background_task": {
    "providerConcurrency": { "anthropic": 3, "openai": 2 },
    "modelConcurrency": { "claude-opus-4-5": 2, "gpt-5.2": 2 },
    "defaultConcurrency": 5
  }
}
```
优先级：`modelConcurrency` > `providerConcurrency` > `defaultConcurrency`

**任务完成检测：**
- Session idle 事件
- 连续 3 次轮询消息数不变（稳定性检测）
- TODO list 为空
- **超时**: 30 分钟自动取消

### 验证强制

所有委派工作**必须在完成前经过验证**。

---

## 历史与演变

### 2025 高峰期

- 插件获得显著关注，文档和教程广泛传播
- 集成 **32 个生命周期 hooks** 和 **20+ 开发工具**（LSP、AST-Grep、MCP 扩展）
- 成功将 OpenCode 转变为 11 代理开发团队

### 2026 年初危机：Anthropic 限制

- **2026年初**，Anthropic 通过认证限制阻止了第三方工具（如 OpenCode）使用 Claude Code Max 订阅（$200/月计划）
- 这打破了 oh-my-opencode 对 Claude Code Max 用户的支持，因为它此前通过模拟官方 Claude Code 客户端访问 Anthropic 模型

### Fork: oh-my-claude（2026年1月）

- 社区创建了原生移植 **[oh-my-claude](https://github.com/stefandevo/oh-my-claude)**
- 使用 Claude Code 原生机制重新实现编排系统：
  - **Hooks**（shell 脚本）替代 OpenCode 插件 SDK
  - **MCP servers** 替代插件工具
  - Claude Code 原生 **Task 工具** 替代自定义会话管理
- 保留了相同的 10-11 代理理念和 Boulder 状态持久化，但无需 API key 变通方案

---

## 技术架构

| 特性 | 实现 |
|------|------|
| 多模型支持 | Claude、GPT、Gemini、Grok 等 10+ 模型统一管理 |
| 生命周期 hooks | **32 个** |
| 开发工具 | **LSP、AST-Grep、MCP 扩展等 20+** |
| 状态持久化 | `.sisyphus/boulder.json` |
| 完整 Claude Code 兼容 | 支持 Commands、Skills、Agents、MCPs、Hooks 配置 |
| 后台并行 | `delegate_task` + 并发控制 |
| 领域分类 | `visual` / `business-logic` / 自定义 Categories |

### 内置 MCP Servers

- **websearch** (Exa) — 实时网络搜索
- **context7** — 技术文档检索
- **grep_app** — GitHub 代码搜索

### LSP & AST 工具

- 重构、重命名、诊断
- AST-aware 代码搜索
- 语言服务器自动加载

### Skills 系统

内置 Skills（按需加载）：
- `playwright` — 浏览器自动化
- `git-master` — 原子提交、rebase 手术
- `frontend-ui-ux` — 设计优先的 UI 开发

自定义 Skills：放在 `.opencode/skills/*/SKILL.md` 或 `~/.config/opencode/skills/*/SKILL.md`

### Prometheus 规划模式 (`/start-work`)

复杂任务不要"prompt and pray"。`/start-work` 调用 Prometheus：
1. **像真实工程师一样访谈你** — 识别范围和模糊点
2. 构建**经验证的计划**再碰代码
3. Agent 在开始前就知道要构建什么

### 25+ Hooks

完整 hook 系统覆盖 agent 生命周期各阶段，全部可通过 `disabled_hooks` 配置关闭。

---

## 安装与使用

### 前提条件

- OpenCode >= 1.0.150（推荐最新版）
- 至少一个 AI Provider（Claude / OpenAI / Gemini / GitHub Copilot）

### 安装方式

**方式一：npm 全局安装**
```bash
npm install -g oh-my-opencode
```

**方式二：bun 交互式安装（推荐）**
```bash
bunx oh-my-opencode install
# 自动询问 provider 配置并生成最优配置
```

**方式三：让 AI Agent 自动安装（官方最推荐）**
```
请按照以下指南安装配置 oh-my-opencode：
https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/refs/heads/master/docs/guide/installation.md
```

### 启用插件

编辑 `~/.config/opencode/opencode.json`（或 `.jsonc`）：
```json
{
  "plugin": ["oh-my-opencode"]
}
```

> 注：项目也在向 `oh-my-openagent` 过渡，插件名兼容两者。npm 包名目前仍为 `oh-my-opencode`。

### 验证安装

```bash
# 检查版本
oh-my-opencode --version

# 健康诊断
bunx oh-my-opencode doctor

# 查看配置是否生成
cat ~/.config/opencode/oh-my-opencode.json
```

### Claude Code 移植（oh-my-claude）

```bash
# 安装 oh-my-claude（原生 Claude Code 版本）
git clone https://github.com/stefandevo/oh-my-claude.git ~/.claude/skills/oh-my-claude
cd ~/.claude/skills/oh-my-claude
./install
```

---

## L2 框架横向对比

| 维度 | oh-my-opencode | GSD | gstack | BMAD-METHOD | ECC |
|------|----------------|-----|--------|-------------|-----|
| Stars | 32K+ | 59.2K | 71K+ | 37K+ | 100K+ |
| 约束类型 | **编排插件** | 迭代约束 | 角色约束 | 角色+流程 | 跨平台优化 |
| Agent数量 | **11** | 33 | ○ Conductor | ✓ 角色接力 | 28 |
| 多模型 | **✓ 核心** | ○ | ○ | - | ○ |
| 并行执行 | **✓ 核心** | ✓ 波浪 | ○ | ○ | ○ |
| 兼容工具 | OpenCode为主 | 15+ | 10种 | CC为主 | 6种+ |
| 状态持久 | **✓ Boulder** | ✓ 文件制品 | - | ○ 文件 | ✓ instincts |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **OpenCode 用户** | 原生插件，深度集成 |
| **多模型策略** | 不同任务用最适合的模型（视觉→Gemini，推理→GPT/Claude） |
| **并行任务处理** | 研究、编码、文档检查同时进行 |
| **Claude Code 用户** | 使用 oh-my-claude 移植版本 |
| **探索性开发** | Hephaestus 自主深度工作者支持端到端探索 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| oh-my-opencode + superpowers | 多模型编排 + TDD 纪律 |
| oh-my-opencode + gstack | 11 代理并行 + gstack 专家审查流水线 |
| oh-my-opencode + ECC | ECC 的跨平台一致性 + 多模型编排 |

---

## 实战记录

（待填充 — 建议记录多模型选择的经验、并行代理的实际效果、Boulder 状态恢复体验）

---

> **更新**: 2026-05-02
> **状态**: active
> **注意**: 原 oh-my-opencode 已 rebranded 为 oh-my-openagent；Claude Code 用户建议使用 oh-my-claude 移植版
> **相关**: [L2_框架对比总览](../../20_约束层-工作流与规范/L2_框架对比总览.md) | [实践索引](../../40_场景实战/index.md) | [多代理编排](../../30_原子层-可复用技能/L2约束技能/多代理编排.md)
