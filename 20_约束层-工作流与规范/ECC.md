---
slug: l2/ecc

title: ECC (Everything Claude Code)
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/ECC
stars: 100K+
约束类型: 跨平台优化
---


# ECC (Everything Claude Code)

> 跨平台优化型 · AI 编码代理的 ".editorconfig" — 一套配置适配多个工具
>
> GitHub: [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | Stars: **100K+** | Forks: 13K | Commits: 768 | Contributors: 113 | License: MIT
> 作者: Affaan Mustafa | 起源: Anthropic x Forum Ventures Hackathon 获奖项目（2025年9月）

---

## 核心定位

ECC 是一个**开源的代理 harness 性能优化系统**，被社区称为 **"AI 编码工具的 .editorconfig"**。它不只复制 Claude Code，而是将其重建为**专业代理集群**，具备持久记忆、安全强制执行和跨平台一致性。核心解决两个问题：**会话间记忆丢失** 和 **多工具行为不一致**。

核心理念：**从随意提示转向工程化的代理基础设施** — 通过专业化代理、钩子强制执行、持久学习和跨平台适配器，解决长周期AI编码工作流中的一致性和记忆问题。

---

## 五大子系统

### 1. AGENTS — 28 个专业子代理

ECC 用 **28 个目的明确的子代理** 替代单一助手，每个都有精细调优的提示和受限的工具权限：

| 代理 | 职责 |
|------|------|
| `planner` | 编写任何代码前构建执行树 |
| `tdd-guide` | 强制执行测试优先工作流（存在失败测试前阻止实现） |
| `security-reviewer` | OWASP 审计 + 自动扫描硬编码密钥（`sk-`、`ghp_`、`AKIA` 等） |
| `typescript-reviewer` | TypeScript/JS 专用审查 |
| `python-reviewer` | Python/Django 专用审查 |
| `go-reviewer` | Go 专用审查 |
| `rust-reviewer` | Rust 专用审查 |
| `java-reviewer` | Java/Kotlin 专用审查 |
| `cpp-reviewer` | C++ 专用审查 |
| `swift-reviewer` | Swift 专用审查 |
| `php-reviewer` | PHP 专用审查 |
| *(共28个)* | *(更多语言专用和职能代理)* |

### 2. SKILLS — 182+ 技能

技能是直接调用或自动建议的主要工作面：

| 类别 | 代表技能 |
|------|----------|
| 开发工作流 | TDD workflows, frontend-slides |
| 内容创作 | article-writing, content-engine |
| 商业分析 | market-research, investor-materials |
| 工程策略 | search-first, cost-aware-llm-pipeline |

技能以 `SKILL.md` 文件（YAML frontmatter）存储，可跨代理复用。

### 3. HOOKS — 确定性控制层

ECC 将 Claude Code 的 **hook 系统** 用作概率性 LLM 行为周围的确定性中间件：

| 事件 | 时机 | 可阻断？ | 用途 |
|------|------|----------|------|
| **PreToolUse** | 工具执行前 | **是** | 安全门禁、文件保护、命令阻断 |
| **PostToolUse** | 工具完成后 | 否 | 自动格式化、lint、日志 |
| **Stop** | 代理尝试结束时 | 是（exit code 2） | 完成门禁 — 阻止过早胜利 |
| **SessionStart** | 会话开始时 | 否 | 注入前会话上下文 |
| **SessionEnd** | 会话终止时 | 否 | 保存进度、生成摘要 |
| **PreCompact** | 上下文压缩前 | 否 | 监控丢失信息 |
| **SubagentStart/Stop** | 子代理生命周期 | 否 | 多代理协调 |
| **UserPromptSubmit** | 用户发送消息时 | 否 | 提示中的密钥扫描 |

**生产模式示例：**
- **安全层**: 阻断破坏性命令（`rm -rf`、`DROP TABLE`、`> /dev/sda`）
- **文件所有权**: 按代理强制执行目录边界（frontend-dev 不能写入 `src/server/`）
- **配置保护**: 阻止编辑 `.eslintrc`、`biome.json`、`.ruff.toml`
- **密钥检测**: 拦截包含 `sk-`、`ghp_`、`AKIA` 模式的提示
- **完成门禁**: 测试失败或功能不完整时阻断会话结束

**性能优化**: Hook 分派器从缓存 stdin 顺序运行 hook（95个hook约200ms总开销），避免并发写入损坏。

运行时控制：`ECC_HOOK_PROFILE=minimal|standard|strict` 和 `ECC_DISABLED_HOOKS=...`

### 4. RULES — 34 条规则体系

规则按层次组织而非扁平文件：

```
rules/
├── common/       # 通用原则（始终安装）— 9条
├── typescript/   # TS/JS 模式
├── python/       # Python/Django 模式
├── golang/       # Go 模式
├── swift/
└── php/          # 共25条语言专用规则
```

通过 `install-plan.js` / `install-apply.js` 选择性安装管道。

### 5. 生态工具

| 工具 | 说明 |
|------|------|
| **AgentShield** | 安全审计工具（Cerebral Valley x Anthropic Hackathon 2026年2月获奖） |
| **Continuous Learning v2** | 持久学习系统 |
| **Eval Harness** | 评估框架 |

**AgentShield 详情：**
- 1,282 测试，98% 覆盖率，102 条静态分析规则
- 扫描 `CLAUDE.md`、`settings.json`、MCP 配置、hook、代理和技能
- `--opus` 标志：三个 Claude Opus 4.6 代理执行红队/蓝队/审计师对抗分析
- 输出：终端（A-F评分）、JSON（CI）、Markdown、HTML
- 发现严重问题时 exit code 2，可接入构建门禁

---

## 持久学习系统（Continuous Learning v2）

与基础 Claude Code（会话间遗忘）不同：

1. **Pre/Post-tool hooks** 在每个工具调用后提取知识
2. 模式转化为 **"instincts"**（直觉），按置信度评分（0.3–0.9）
3. 当某个类别累积 3+ 条直觉时，系统提示 **`/evolve`** 将其锁定为永久 **"skill"** 模块

命令：`/instinct-status`、`/instinct-import`、`/instinct-export`、`/evolve`

---

## 跨平台适配器（DRY Adapter）

ECC 的核心差异化：**同一套配置在多个工具间一致运行**。

| 平台 | 代理 | Hooks | 规则 | 配置文件 | 状态 |
|------|------|-------|------|----------|------|
| **Claude Code** | 48 | 8事件，20+脚本 | 34 | `settings.json` | 原生目标 |
| **Cursor IDE** | 48（共享） | 15事件，16脚本 | 34（YAML） | `hooks.json` + rules/ | 完整插件 |
| **OpenCode** | 12 | 11事件 | 13指令 | `opencode.json` | 完整插件 |
| **Codex (OpenAI)** | AGENTS.md共享 | 暂无 | 指令式 | `config.toml` / `codex.md` | 参考配置 |
| **Gemini CLI** | 实验性 | — | — | `.gemini/GEMINI.md` | 实验性 |
| **Antigravity** | 扁平化 | — | `.agent/` | `.agent/` | 集成 |

**关键架构决策：**
- `AGENTS.md` 放在仓库根目录是**通用跨工具上下文文件**（4大工具都读取）
- **DRY Adapter** 让 Cursor 复用 Claude Code 的 hook 脚本而不重复
- **Skills 格式**（YAML frontmatter）跨 Claude Code、Codex、OpenCode 通用
- Codex 缺少 hooks，通过 `AGENTS.md`、`model_instructions_file` 和沙箱权限补偿

---

## 版本时间线（2026）

| 版本 | 日期 | 关键特性 |
|------|------|----------|
| v1.9.0 | 2026年3月 | 212 commits，选择性安装，6新代理，15+技能，12语言生态 |
| v1.8.0 | 2026年3月 | Harness-first架构，hook可靠性大修，运行时控制，NanoClaw v2，跨harness对等，997测试 |
| v1.7.0 | 2026年2月 | Codex app+CLI支持，`frontend-slides`技能，5商业技能，992测试 |
| v1.6.0 | 2026年2月 | Codex CLI支持，AgentShield集成，GitHub Marketplace app，978测试 |
| v1.4.0 | 2026年2月 | 交互式安装向导，PM2多代理编排，多语言规则，中文翻译 |

---

## L2 框架横向对比

| 维度 | ECC | superpowers | gstack | GSD | BMAD-METHOD |
|------|-----|-------------|--------|-----|-------------|
| Stars | 100K+ | 175K | 71K+ | 59.2K | 37K+ |
| 约束类型 | **跨平台优化** | 行为规范 | 角色约束 | 迭代约束 | 角色+流程 |
| 技能数量 | **182+** | 14 | 23+8 | 59 | 50+工作流 |
| 代理数量 | **28** | - | ○ Conductor | 33 | 21+ |
| Hooks事件 | **✓ 8+** | - | - | - | - |
| 规则体系 | **✓ 34** | ✓ 流水线 | ✓ 专家 | ○ | ✓ 角色 |
| 安全审计 | **✓ AgentShield** | ○ | ✓ /cso | ○ | ○ |
| 持久记忆 | **✓ instincts→skills** | - | - | ○ STATE.md | ○ 文件制品 |
| 兼容工具 | **6种+** | 6种 | 10种 | 15+ | CC为主 |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **多工具团队** | 同一套配置在 Claude Code / Cursor / Codex / OpenCode 间一致运行 |
| **长周期项目** | 持久学习系统解决会话间记忆丢失 |
| **安全敏感** | AgentShield 提供 102 条静态分析规则 + 对抗审计 |
| **企业合规** | Hook 门禁阻止破坏性操作和配置绕过 |
| **多语言项目** | 28个代理覆盖 TS/Python/Go/Rust/Java/Swift/PHP 等 |
| **CI/CD集成** | AgentShield JSON 输出 + exit code 2 可接入构建门禁 |

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| ECC + superpowers | ECC 提供跨平台一致性和安全层，superpowers 提供 TDD 纪律 |
| ECC + gstack | gstack 提供角色工作流，ECC 提供跨平台适配和持久记忆 |
| ECC + BMAD | BMAD 提供角色敏捷流程，ECC 提供 hook 强制执行和 AgentShield |

---

## 实战记录

（待填充 — 建议记录跨平台配置经验、hook 定制、instinct 进化过程）

---

> **更新**: 2026-05-02
> **状态**: active
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [实践索引](../40_场景实战/index.md) | [记忆与上下文](../30_原子层-可复用技能/L1交互技能/记忆与上下文.md)
