---
slug: l1/cli-tui/opencode

title: OpenCode
tags:
  - 知识库/L1
  - AI工具/终端
  - AI工具/OpenCode
---


# OpenCode

> Terminal-first AI coding agent · MIT 开源 · 隐私优先
>
> 官网: https://opencode.ai | GitHub: https://github.com/opencode-ai/opencode

---

## 核心定位

OpenCode 是一个**终端原生**的 AI 编程助手，基于 MIT 协议开源。它以 Bubble Tea TUI 为核心界面，主打隐私优先（零代码留存）和极简配置。

与 Kilo Code 的关系：Kilo CLI 1.0 **直接基于 OpenCode 的 MIT 代码构建**，两者共享底层 server 和核心 agent 循环。OpenCode 的改进会 upstream 到 Kilo，但 Kilo 的专有功能（Orchestrator、模型市场、跨设备同步）不会回流。

---

## Kilo Code vs OpenCode 速查

| 维度 | Kilo Code | OpenCode |
|------|-----------|----------|
| GitHub Stars | 16.2K | **116K**（7x）|
| 模型支持 | 500+（内置市场）| 75+（手动配置）|
| 终端体验 | 基于 OpenCode | **原生 Bubble Tea TUI，最佳** |
| IDE 支持 | VS Code / JetBrains **原生扩展** | Zed / Neovim / Emacs **via ACP** |
| 移动端 | ✅ 跨设备同步 | ❌ 无 |
| Agent 架构 | Orchestrator（自动分解）| Build + Plan（手动切换）|
| 隐私 | 云端功能 | **零留存，纯本地** |
| 团队/企业 | SSO / SCIM / 审计日志 | 无 |
| 订阅透传 | ❌ 仅 BYOK / Kilo Pass | ✅ GitHub Copilot / ChatGPT Plus |
| 社区贡献者 | 较少 | **779+** |

**一句话选择**：
- 选 **Kilo**：复杂多文件重构、VS Code/JetBrains 用户、跨设备、团队合规、要最多模型
- 选 **OpenCode**：终端原生、Neovim/Zed/Emacs 用户、隐私敏感、追求上游社区影响力

---

## OpenCode 原生并行能力

OpenCode 并非纯串行，具备以下并行机制：

### 1. Multi-session 并行
同一代码库上可同时运行多个 agent 会话：
- 一个 session 用 **Plan mode** 做架构分析
- 另一个 session 用 **Build mode** 写代码
- 两者互不阻塞

### 2. Batch Tool 批量执行
LLM 可在**单次响应中并行发起多个 tool call**（读多个文件、搜多个目录），减少往返次数。

### 3. Subagent Orchestration
主 agent 可并发 spawn 多个子 agent（每个独立线程），用于：
- 并行文件搜索
- 多目录代码库探索
- 并发 web fetch

### 4. oh-my-opencode Background Tasks（插件）
安装 oh-my-opencode 后，可通过 `delegate_task` 启动**后台并行 AI agent**，实现真正的多代理协作。详见 [oh-my-opencode](../../oh-my-opencode/oh-my-opencode.md)。

---

## 提示词优化技巧（解决串行感）

### 1. 批量操作，不要一步一步问
❌ 低效：
```
> 读一下 user.py
> 再读一下 auth.py
> 好，现在加上类型注解
```

✅ 高效：
```
给 @user.py 和 @auth.py 的所有函数添加类型注解，保持现有逻辑不变。
先读取文件，理解函数签名，然后一次性修改两个文件。
```

### 2. 单条指令包含「目标 + 上下文 + 约束」
❌ 低效：
```
> 这个项目是怎么组织的？
> 好的，那帮我重构一下
```

✅ 高效：
```
扫描项目结构，理解数据流，然后将所有 API 路由的错误处理统一为：
返回标准 HTTP 状态码 + 一致 JSON 格式。
涉及 @users.py @products.py @orders.py，直接修改，不需要逐行解释。
```

### 3. 及时开新 Session 清上下文
Context window 会累积，导致响应变慢、AI 混淆旧任务。

**切换无关任务时按 `Ctrl+X, N` 开新 session**。

### 4. 用 AGENTS.md 减少重复说明
项目根目录放 `AGENTS.md`，自动注入每个 session：
- 项目技术栈和架构
- 编码规范
- 常用命令

### 5. 明确约束 Agent 执行边界
```
修改 utils.py 中的 parse_date 函数，只改这个函数，不要动其他代码。
如果测试失败，最多重试 2 次就停下来报告问题。
```

### 6. 善用 @ 引用和 ! 命令
- `@filename` — 精确引用文件，减少 AI 猜测
- `!npm test` — 在对话中直接执行 shell 命令，结果自动注入上下文
- `/undo` — 批量修改后安全回滚

---

## oh-my-opencode 插件安装

```bash
# 方式一：npm 全局安装
npm install -g oh-my-opencode

# 方式二：bun 交互式安装
bunx oh-my-opencode install

# 方式三：让 AI agent 自动安装（官方推荐）
# 粘贴以下提示到 Claude Code / Cursor 等：
# "请按照 https://raw.githubusercontent.com/code-yeongyu/oh-my-opencode/refs/heads/master/docs/guide/installation.md 安装配置 oh-my-opencode"
```

启用插件：
```bash
# 编辑 ~/.config/opencode/opencode.json
{
  "plugin": ["oh-my-opencode"]
}
```

> 注意：OpenCode 版本需 >= 1.0.150（当前用户版本 1.14.31 满足）。

---

## 进阶工作流

| 场景 | 技巧 |
|------|------|
| 多文件重构 | 单条 prompt + @多文件 + 明确约束 |
| 并行研究 + 编码 | multi-session：Plan 分析 + Build 实现 |
| 复杂任务分解 | oh-my-opencode `delegate_task` 后台并行 |
| 代码审查 | Plan mode 只读分析，避免意外修改 |
| 长会话后变慢 | `Ctrl+X, N` 新开 session |

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [oh-my-opencode](../../oh-my-opencode/oh-my-opencode.md) | [终端工具对比与选型](../../../L0_环境与基础设施/终端与 Shell/终端工具对比与选型.md)
