---
title: GUI 统一规则模板
tags:
  - 知识库/L1
  - AI工具/GUI
  - 配置模板
aliases:
  - rules_template
  - GUI 规则
  - 统一规则
date: 2026-05-02
status: active
---

# GUI 统一规则模板

> 一份规则，同时服务 Cursor / Cline(RooCode) / Windsurf，避免重复维护。
>
> 来源：[Bhartendu-Kumar/rules_template](https://github.com/Bhartendu-Kumar/rules_template) + [instructa/ai-prompts](https://github.com/instructa/ai-prompts)

---

## 1. 目录结构（项目根目录）

```text
project-root/
├── .cursor/rules/              # Cursor 规则
├── .roo/                       # RooCode 规则 & 自定义模式
├── .clinerules/                # Cline 规则
├── .windsurfrules              # Windsurf 规则（单文件）
├── docs/
│   ├── literature/             # 参考文档
│   ├── architecture.md         # 架构文档
│   ├── technical.md            # 技术规范
│   └── product_requirement_docs.md  # PRD
├── tasks/
│   ├── rfc/                    # 设计 RFC
│   ├── active_context.md       # 当前上下文（Memory Bank）
│   └── tasks_plan.md           # 任务计划（Memory Bank）
├── src/, test/, utils/, config/, data/
└── .github/
    └── copilot-instructions.md # GitHub Copilot 指令
```

**Pro Tip：** 用符号链接让 `.roo/` 和 `.clinerules/` 指向 `.cursor/rules/` 作为唯一真相源，改一次处处生效。

---

## 2. 各工具配置方式对照

| 工具 | 配置方法 | 文件位置 |
|---|---|---|
| **Cursor** | Project Rules | `.cursor/rules/*.mdc` |
| **RooCode** | Project Rules + Custom Modes | `.roo/rules/` + mode 目录 |
| **Cline** | Custom Instructions | `.clinerules/rules/` |
| **Windsurf** | Project Rules | `.windsurfrules`（根目录单文件） |
| **GitHub Copilot** | Repo Instructions | `.github/copilot-instructions.md` |

---

## 3. Memory Bank 模式（跨会话记忆）

Memory Bank 是解决"AI 每次新开窗口就失忆"的核心方案。

**两个核心文件：**

### `tasks/active_context.md`
记录当前会话状态：
```markdown
# Active Context

## 当前任务
- 正在实现用户登录模块的 OAuth 集成

## 已完成的决策
- 选用 Passport.js + Google OAuth 2.0
- Token 存储在 httpOnly cookie

## 下一步
- 写回调路由 `/auth/google/callback`
- 添加用户信息持久化

## 阻塞/风险
- 本地测试需要配置 Google Cloud Console
```

### `tasks/tasks_plan.md`
记录项目整体路线图：
```markdown
# Task Plan

## 里程碑
- [x] M1: 项目脚手架 + 数据库设计
- [ ] M2: 用户认证（OAuth + JWT）
- [ ] M3: 核心功能 CRUD
- [ ] M4: 前端集成
- [ ] M5: 部署

## 当前 Sprint
- M2 的子任务拆解...
```

**使用方法：**
每次启动新会话时，先让 AI 读取这两个文件：
> "Follow Custom Prompt to initialize and document the project in Memory Files. Write everything about the project in Memory Files, build a good context for the project."

---

## 4. 通用 Rules 内容模板

以下是一段可以同时放进 `.cursor/rules/*.mdc` 和 `.windsurfrules` 的通用规则：

```markdown
# Project Rules

## 技术栈
- [填写：React 18 / Next.js 14 / Vue 3 / 其他]
- [填写：TypeScript / JavaScript]
- [填写：Tailwind CSS / Styled Components / 其他]
- [填写：Node.js / Python / Go / 其他]

## 代码规范
- 使用函数组件，优先使用 Server Components（Next.js）
- 导出模式：named export 优先
- 最大行宽：100 字符
- 禁止使用 `any`，必须显式类型

## 错误处理
- 所有异步操作必须 try/catch
- API 错误统一返回 `{ error: string, code: string }`
- 前端错误统一用 toast 展示

## Git
- Commit 用 conventional commits 格式
- 每次改动后跑 `npm run typecheck` 和 `npm run test:unit`
- 禁止提交包含 `console.log` 的代码（用 `console.error` 或 logger 替代）

## 测试
- 新功能必须带单元测试
- 复杂逻辑必须带集成测试
- Mock 外部 API，不要调用真实服务
```

---

## 5. 各工具特有最佳实践

### Cursor
- **Custom Modes：** 按场景限制工具权限，节省 token
  - Chat Mode：只推理，不读写文件
  - Write Mode：只读写文件，不闲聊
  - MCP Mode：专门跑工具调用
- **Model 切换：** Cursor 支持 Claude/GPT/Gemini，一个模型卡住就换
- **Bug Bot：** 后台异步 Agent，适合跑耗时任务

### Cline / RooCode
- **模式切换注意：** 每次切换 RooCode mode，system prompt 会重置，prompt cache 失效。尽量按模式批量操作。
- **Claude Code 集成：** RooCode 可以跑 Claude Code 的 agent 架构，成本比原生 Claude Code 低很多。
- **Boomerang Task Mode：** 跨模式传递上下文，避免重复 prompt。

### Windsurf
- **Project-Scoped Edits：** 擅长跨 HTML/CSS/JS 的结构性编辑
- **Frontend 特化：** React/Vue 组件生成效果最好
- **Cascade 工作流：** 多步生成的连贯性最强

---

## 6. 2026 推荐组合栈

没有单一工具能覆盖全部场景，高生产力组合：

| 场景 | 推荐工具 |
|---|---|
| 日常编码 / IDE | Cursor 或 Windsurf |
| 自动补全 | GitHub Copilot |
| 深度架构重构 | Claude Code（TUI）或 RooCode |
| 终端脚本/快速查询 | Claude Code / Aider |
| 规则管理 | 本模板 + 符号链接 |

---

## 7. 资源链接

- [rules_template 官方仓库](https://github.com/Bhartendu-Kumar/rules_template)
- [ai-prompts 社区提示词合集](https://github.com/instructa/ai-prompts)
