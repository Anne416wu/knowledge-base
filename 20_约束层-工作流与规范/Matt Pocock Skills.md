---
slug: l2/matt-pocock-skills
---

# Matt Pocock Skills 使用指南

> 来源：[mattpocock/skills](https://github.com/mattpocock/skills)（127k+ stars）
> 适用场景：AI 辅助工程开发，避免 vibe coding，建立结构化工作流

---

## 安装

```bash
# 安装全部技能
npx skills@latest add mattpocock/skills

# 单独安装某个技能
npx skills@latest add mattpocock/skills/tdd
npx skills@latest add mattpocock/skills/diagnose
```

安装后必须运行初始化技能：

```bash
/setup-matt-pocock-skills
```

它会配置：
- Issue tracker（GitHub / GitLab / 本地 markdown）
- Triage labels（5 个标准状态标签）
- Domain docs（CONTEXT.md 和 ADR 的位置）

---

## 20 个技能全景图

### 工程类（11 个）— 核心开发工作流

| 技能 | 一句话 | 触发时机 | 核心输出 |
|------|--------|---------|---------|
| `setup-matt-pocock-skills` | 项目初始化配置 | **首次使用任何工程技能前** | `docs/agents/` 配置 + `CLAUDE.md` 技能块 |
| `grill-with-docs` | 带文档的需求对齐拷问 | 想深度验证计划，同步更新 CONTEXT.md | 对齐后的计划 + 更新的 `CONTEXT.md` + 可能的 ADR |
| `to-prd` | 对话上下文 → 产品需求文档 | 需求已对齐，需要正式记录和测试策略 | 发布到 issue tracker 的 PRD，标记 `ready-for-agent` |
| `to-issues` | 计划/PRD → 垂直切片 issues | 已有明确计划，拆成可执行任务 | 多个 HITL/AFK 标记的 issue，含依赖关系 |
| `triage` | Issue 状态机分诊 | 管理 incoming issues，准备给代理 | 分类后的 issue（`ready-for-agent`/`ready-for-human`） |
| `tdd` | 测试驱动开发（红绿重构） | 用 TDD 开发功能或修复 bug | 一个测试接一个实现，垂直切片 |
| `diagnose` | 六阶段严格调试 | 遇到硬 bug、性能回归 | 从复现 → 假设 → 修复 → 回归测试 |
| `prototype` | 可丢弃的原型验证 | 验证逻辑/UI 设计，探索选项 | 终端应用或 UI 变体，回答一个具体问题 |
| `improve-codebase-architecture` | 架构深化分析 | 代码腐化、找重构机会 | 包含 before/after 图示的 HTML 报告 |
| `zoom-out` | 向上抽象理解代码 | 不熟悉某段代码 | 模块和调用者的全景地图 |
| `writing-issues` | 功能完成后生成问题模板 | 开发后人工复盘、QA 记录 | 按文件/组件分段的问题清单 |

### 效率类（5 个）— 通用工具

| 技能 | 一句话 | 触发时机 | 特点 |
|------|--------|---------|------|
| `grill-me` | 无文档版需求对齐拷问 | 快速压力测试计划 | 比 `grill-with-docs` 轻量，不更新 CONTEXT.md |
| `caveman` | 压缩通信模式（省 ~75% token） | 需要精简对话、减少废话 | 触发后持续生效，除非说 "stop caveman" |
| `handoff` | 会话交接文档 | 换窗口/代理时保留上下文 | 保存到 OS 临时目录，含建议的技能列表 |
| `teach` | 在 workspace 中教学 | 学习新概念/技能 | 生成 `MISSION.md`、lessons、reference |
| `write-a-skill` | 创建新技能 | 写自己的 skill | 提供 SKILL.md 模板和结构指南 |

### 杂项（4 个）— 特定场景

| 技能 | 一句话 | 触发时机 | 说明 |
|------|--------|---------|------|
| `git-guardrails-claude-code` | 拦截危险 git 操作 | 防止 agent 误执行 push/reset --hard | 设置 PreToolUse hook |
| `migrate-to-shoehorn` | 测试用 `as` → @total-typescript/shoehorn | 替换类型断言 | 仅用于测试代码 |
| `scaffold-exercises` | 课程练习脚手架 | 创建教学用的 exercises 目录 | 按 `ai-hero-cli` 规范 lint |
| `setup-pre-commit` | 设置 Husky + lint-staged | 添加代码提交前检查 | 自动配置 Prettier、typecheck、test |

---

## 核心问题：先写 PRD 还是先写 to-issues？

**答案：先写 PRD，再用 to-issues 拆。**

但取决于起点：

| 情况 | 建议顺序 | 原因 |
|------|---------|------|
| **只有一个模糊想法** | `grill-me` → `to-prd` → `to-issues` | 先对齐需求，PRD 沉淀决策，最后拆 issue |
| **已有明确计划/spec** | 直接 `to-issues` | to-issues 接受 "plan, spec, or PRD" 作为输入 |
| **需求复杂，需测试策略** | `to-prd` 是必须的 | PRD 流程会讨论 "Which seams should we test?" |

**关键区别**：

- **`to-prd`**：负责**需求澄清和决策沉淀** — 生成 Problem Statement、User Stories、Implementation Decisions、Testing Decisions、Out of Scope
- **`to-issues`**：负责**工作拆解和任务分配** — 假设需求已清晰，拆成垂直切片（tracer bullets），标记 HITL/AFK

所以如果你需要**确认需求、测试策略、架构决策**，先写 PRD。如果只是**把已有计划拆成可执行单元**，直接 to-issues。

---

## 技能使用详解

### 1. setup-matt-pocock-skills（初始化）

**触发**：首次使用任何工程技能前必须运行。

**流程**：
1. 探索仓库（git remote、AGENTS.md/CLAUDE.md、CONTEXT.md、docs/adr/）
2. 确认三个配置：
   - **Issue tracker**：GitHub / GitLab / Local markdown / Other
   - **Triage labels**：5 个标准状态（`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`）
   - **Domain docs**：单上下文（`CONTEXT.md` + `docs/adr/`）还是多上下文（`CONTEXT-MAP.md`）
3. 生成 `docs/agents/` 下的三个文件
4. 在 `CLAUDE.md` 或 `AGENTS.md` 中添加 `## Agent skills` 配置块

---

### 2. grill-me / grill-with-docs（需求对齐）

**区别**：
- `grill-me`：轻量，不操作文档，纯对话
- `grill-with-docs`：重版，同步更新 `CONTEXT.md` 和 ADR

**使用时机**：
- 开始编码前，验证计划完整性
- 对已有方案进行压力测试
- 解决"我以为它理解了我"的意图对齐失败

**输出**：
- 对齐后的计划
- 更新的 `CONTEXT.md`（统一领域语言）
- 可能的 ADR（架构决策记录）

**关键原则**：
- 一次问一个问题，等回答再继续
- 挑战模糊语言，提出精确术语
- 用具体场景测试边界情况
- 发现代码与描述矛盾时立即指出

---

### 3. to-prd（生成产品需求文档）

**触发**：需求已对齐，需要正式记录。

**不采访用户** — 直接综合已有对话和代码库理解。

**PRD 模板**：

```markdown
## Problem Statement
用户视角的问题描述

## Solution
用户视角的解决方案

## User Stories
大量编号用户故事：
1. As an <actor>, I want a <feature>, so that <benefit>

## Implementation Decisions
- 模块变更
- 接口变更
- 架构决策
- Schema/API 变更
- 注意：不写具体文件路径或代码片段（除非来自原型）

## Testing Decisions
- 测试策略（只测试外部行为，不测试实现细节）
- 测试模块
- 现有测试参考

## Out of Scope
明确排除范围

## Further Notes
补充说明
```

**关键步骤**：
1. 探索代码库（使用领域词汇和 ADR）
2. 确定测试 seams（优先现有 seams，最高层可能）
3. 发布到 issue tracker，标记 `ready-for-agent`

---

### 4. to-issues（拆成垂直切片） {#4-to-issues拆成垂直切片}

**输入**：plan、spec 或 PRD。

**核心方法**：Tracer Bullet 垂直切片 — 每个 issue 是完整的端到端切片，贯穿所有层（schema → API → UI → tests），**不是**单一层的水平切片。

**每个 slice 包含**：
- **Title**：简短描述
- **Type**：HITL（需人类决策）/ AFK（代理可独立完成）
- **Blocked by**：依赖的其他 slices
- **User stories covered**：覆盖的用户故事

**Issue 模板**：

```markdown
## Parent
父 issue 引用（如有）

## What to build
垂直切片的端到端行为描述，不写文件路径或代码片段

## Acceptance criteria
- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by
- 阻塞 issue 引用
或 "None - can start immediately"
```

**流程**：
1. 收集上下文（从对话或现有 issue）
2. 探索代码库（可选）
3. 起草垂直切片（ quiz 用户确认粒度、依赖、HITL/AFK）
4. 按依赖顺序发布（blockers 先）

---

### 5. tdd（测试驱动开发）

**核心哲学**：测试验证公共接口的行为，**不是实现细节**。

**反模式**：**禁止水平切片** — 不要先写所有测试再写所有实现。

**正确方法**：垂直切片
```
RED→GREEN: test1 → impl1
RED→GREEN: test2 → impl2
RED→GREEN: test3 → impl3
...
```

**工作流程**：
1. **Planning**：确认接口变更、待测试行为、深度模块机会
2. **Tracer Bullet**：写第一个测试（失败）→ 最小实现（通过）
3. **Incremental Loop**：一次一个测试，最小实现，不预判未来
4. **Refactor**：所有测试通过后重构，**RED 时不重构**

**每轮检查清单**：
- [ ] 测试描述行为，不是实现
- [ ] 测试只使用公共接口
- [ ] 测试能经受内部重构
- [ ] 代码是当前测试的最小实现
- [ ] 没有添加推测性功能

---

### 6. diagnose（六阶段调试）

**阶段**：

| 阶段 | 目标 | 关键动作 |
|------|------|----------|
| **Phase 1** | 构建反馈循环 | 用测试/curl/CLI/浏览器脚本/回放/临时环境建立可重复、确定性的 pass/fail 信号。**没有可靠循环不得进入 Phase 2。** |
| **Phase 2** | 复现 | 确认循环产生用户描述的失败模式，且多次运行可复现 |
| **Phase 3** | 假设 | 生成 3-5 个可证伪的排名假设，每个必须有预测。展示给用户 |
| **Phase 4** | 验证 | 一次只改变一个变量。优先 debugger/REPL，其次带 `[DEBUG-xxxx]` 前缀的定向日志 |
| **Phase 5** | 修复 + 回归测试 | 先写回归测试（如果有正确的 seam），再修复 |
| **Phase 6** | 清理 + 复盘 | 移除所有 `[DEBUG-...]` 日志、删除临时原型、确认原场景不再复现。然后问：什么能预防这个 bug？ |

**关键原则**：
- 反馈循环是调试的核心，30 秒 flaky 循环 = 没有循环
- 非确定性 bug：目标是提高复现率，不是 clean repro
- 性能回归：先测量，再修复（日志通常无效）

---

### 7. prototype（原型验证）

**本质**：可丢弃代码，回答一个具体问题。

**两个分支**：
- **"逻辑/状态模型是否正确？"** → 构建交互式终端应用，推动状态机遍历难推理的情况
- **"UI 应该长什么样？"** → 生成多个截然不同的 UI 变体，通过 URL 参数和底部浮动栏切换

**规则**：
1. 从第一天就是可丢弃的，明确标记
2. 一个命令启动（`pnpm <name>`, `python <path>`）
3. 默认无持久化，状态在内存中
4. 跳过 polish：无测试、无错误处理、无抽象
5. 暴露状态：每次操作后打印/渲染完整相关状态
6. 完成后删除或吸收到真实代码

**唯一值得保留的是答案**：记录问题、答案、验证结果，然后删除原型。

---

### 8. improve-codebase-architecture（架构改进）

**核心方法**：寻找**深化机会**（deepening opportunities）— 将浅模块（接口和实现一样复杂）转变为深模块（小接口大行为）。

**关键术语**（必须使用统一语言）：
- **Module**：有接口和实现的单元
- **Depth**：接口背后的 leverage — 小接口大行为
- **Seam**：接口所在的位置，可替换行为而不修改原代码
- **Deletion test**：删除模块，复杂度消失 → 透传；复杂度分散到 N 个调用者 → 有价值
- **Locality**：变更、bug、知识集中在一个地方

**流程**：
1. **Explore**：读取 CONTEXT.md 和 ADR，用 Explore 代理遍历代码库，标记摩擦点
2. **Generate HTML Report**：用 Tailwind + Mermaid 生成可视化报告，每个候选包含：
   - 涉及文件
   - 问题（当前架构的摩擦）
   - 解决方案
   - 收益（locality、leverage、测试改进）
   - Before/After 图示
   - 推荐强度（Strong / Worth exploring / Speculative）
3. **Grilling Loop**：用户选择候选后深入讨论，同步更新 CONTEXT.md 和 ADR

**ADR 冲突**：如果候选与现有 ADR 矛盾，仅在摩擦足够大时提出，标记 "contradicts ADR-0007 — but worth reopening because…"

---

### 9. triage（issue 分诊）

**五类状态角色**：
- `needs-triage` — 待评估
- `needs-info` — 等待报告者补充信息
- `ready-for-agent` — 完整定义，AFK 代理可直接处理
- `ready-for-human` — 需人类实现（判断、设计决策等）
- `wontfix` — 不处理

**每个 issue 必须携带**：一个 category role（`bug`/`enhancement`）+ 一个 state role。

**所有分诊评论必须以此开头**：
```markdown
> *This was generated by AI during triage.*
```

**工作流程**：
1. **查看待处理**：展示三类需要关注的 issue（无标签、待评估、有报告者回复的 needs-info）
2. **分诊特定 issue**：
   - 读取完整 issue、探索代码库、检查 `.out-of-scope/*.md`
   - 推荐分类和状态
   - Bug 类：先尝试复现（成功复现 → 更强的 agent brief）
   - 需要补充：运行 `grill-with-docs` 会话
   - 应用结果：发布 agent brief 或分类注释
3. **快速状态覆盖**：用户直接说 "move #42 to ready-for-agent" 时直接执行

---

### 10. zoom-out（宏观视角）

**触发**：不熟悉某段代码，需要理解大局。

**作用**：让代理向上提升一层抽象，提供所有相关模块和调用者的地图，使用项目领域词汇。

**纯提示词技能**，无复杂流程。直接告诉代理："我不熟悉这个代码区域，请给出一个更高层的视角。"

---

### 11. writing-issues（开发后复盘） {#writing-issues}

**触发**：功能分支完成，需要人工逐模块记录问题。

**输出**：Markdown 问题模板。优先放到 `docs/superpowers/issue/`，没有则放 `docs/issues/`；文件名 `YYYY-MM-DD-HHMM-<branch>-issues.md`。

**结构**：
- 一级标题是分支名
- 每个文件/组件一个 `## 功能-文件/组件名`
- 标题下留两行空白，现场填写问题
- 不预填 bullet、checkbox 或占位说明

**来源**：[mattpocock/skills · writing-issues](https://github.com/mattpocock/skills){ target="_blank" rel="noopener" }

---

## 推荐工作流（完整项目周期）

### 新功能/大需求

```
setup-matt-pocock-skills（项目初始化，一次）
    ↓
grill-with-docs（对齐需求，更新 CONTEXT.md）
    ↓
to-prd（生成 PRD，记录测试策略）
    ↓
to-issues（拆成垂直切片，标记 HITL/AFK）
    ↓
对每个 AFK slice:
  tdd（红绿重构，垂直切片实现）
    ↓
遇到硬 bug:
  diagnose（六阶段调试）
    ↓
定期:
  improve-codebase-architecture（架构审视）
```

### 日常维护

```
triage（管理 incoming issues）
zoom-out（不熟悉代码区域时）
handoff（换代理/窗口时）
```

---

## 关键原则速查

1. **垂直切片优于水平切片** — 端到端的小功能切片，而非分层的大块实现
2. **行为测试优于实现测试** — 通过公共接口验证行为，不关心内部结构
3. **可证伪假设** — 诊断时每个假设必须有预测，否则是 vibe
4. **反馈循环优先** — 没有可重复的 pass/fail 信号，诊断无法推进
5. **深度优于宽度** — 架构改进追求小接口大行为（deep modules）
6. **领域语言一致性** — 使用 `CONTEXT.md` 定义的词汇，不使用泛化术语（如 "service"、"component"）
7. **一次只前进一小步** — TDD 的红绿重构循环，不要一次写所有测试
8. **原型是可丢弃的** — 回答完问题就删除，不要留在仓库里腐烂

---

## 安装建议

### 必装（工程核心）

```bash
npx skills@latest add mattpocock/skills/setup-matt-pocock-skills
npx skills@latest add mattpocock/skills/grill-with-docs
npx skills@latest add mattpocock/skills/to-prd
npx skills@latest add mattpocock/skills/to-issues
npx skills@latest add mattpocock/skills/triage
npx skills@latest add mattpocock/skills/tdd
npx skills@latest add mattpocock/skills/diagnose
npx skills@latest add mattpocock/skills/prototype
npx skills@latest add mattpocock/skills/improve-codebase-architecture
npx skills@latest add mattpocock/skills/zoom-out
```

### 推荐（效率工具）

```bash
npx skills@latest add mattpocock/skills/grill-me
npx skills@latest add mattpocock/skills/caveman
npx skills@latest add mattpocock/skills/handoff
```

### 可选（特定场景）

```bash
npx skills@latest add mattpocock/skills/git-guardrails-claude-code
npx skills@latest add mattpocock/skills/teach
npx skills@latest add mattpocock/skills/write-a-skill
```

### 项目特定（按需）

```bash
npx skills@latest add mattpocock/skills/migrate-to-shoehorn    # 测试用类型断言替换
npx skills@latest add mattpocock/skills/scaffold-exercises     # 教学练习
npx skills@latest add mattpocock/skills/setup-pre-commit       # 提交前检查
```

---

## 常见问题

**Q: 这些技能只能用 Claude Code 吗？**

不。Skill 文件是标准 Markdown，遵循 Anthropic 的 SKILL.md 规范。Cursor、OpenCode 等支持 SKILL.md 的工具都能用。

**Q: 需要把 19 个技能全装上吗？**

不需要。建议先装 `grill-me` 和 `tdd`，用一两周感受工作流变化。有需要了再加其他的。

**Q: `caveman` 真的能省 75% token 吗？**

取决于你原来对话的冗余程度。对于已经很精简的对话，提升有限。触发后持续生效，除非说 "stop caveman"。

**Q: CONTEXT.md 怎么开始写？**

最简单起点：在项目中创建 `CONTEXT.md`，把你在对话里解释过不止一次的概念写进去。然后用 `grill-with-docs` 让 Claude 帮你识别哪些表述不一致、哪些词需要进入词汇表。

**Q: 这和 Anthropic 官方 Skill 仓库有什么区别？**

Matt 的仓库是他个人的工程工作流，偏向 TypeScript 项目和 GitHub Issues 场景。Anthropic 官方的 Skill 目录覆盖更广，但相对通用，缺少这种"真实使用后提炼出来"的质感。

---

## 延伸阅读

- [Matt Pocock Skills GitHub 仓库](https://github.com/mattpocock/skills)
- [The Pragmatic Programmer](https://www.amazon.co.uk/Pragmatic-Programmer-Anniversary-Journey-Mastery/dp/B0833F1T3V) — David Thomas & Andrew Hunt
- [Domain-Driven Design](https://www.amazon.co.uk/Domain-Driven-Design-Tackling-Complexity-Software/dp/0321125215) — Eric Evans
- [A Philosophy of Software Design](https://www.amazon.co.uk/Philosophy-of-Software-Design-2nd/dp/173210221X) — John Ousterhout
- [Extreme Programming Explained](https://www.amazon.co.uk/Extreme-Programming-Explained-Embrace-Change/dp/0321278658) — Kent Beck
