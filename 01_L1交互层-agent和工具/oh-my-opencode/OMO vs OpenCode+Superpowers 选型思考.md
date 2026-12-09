---
slug: l1/oh-my-opencode/omo-vs-superpowers

title: OMO vs OpenCode+Superpowers 选型思考
tags:
  - 知识库/L2
  - AI工具/oh-my-opencode
  - AI工具/OpenCode
  - 选型分析
  - 思考痕迹
---


# OMO vs OpenCode+Superpowers 选型思考

> 本文件记录 2026-05-11 对 oh-my-opencode 与普通 OpenCode + superpowers skills 的优劣分析完整思考过程。
> 触发场景：用户已掌握 OpenCode + multi-session + worktree，觉得 OMO "太重"，任务常有"串行执行"感。

---

## 一、问题定义

用户的真实问题不是"选哪个工具"，而是：

> **当前 OpenCode 的"串行感"是提示词技巧问题，还是架构能力问题？**
> **是否需要升级到 OMO 来解决？**

经过信息检索和分析，结论是：**主要是提示词技巧和流程纪律问题，不是编排能力不足问题。**

---

## 二、核心发现：两者根本不是同一层面

这是本次思考最关键的洞察：

| 层面 | OMO | Superpowers |
|------|-----|-------------|
| **本质** | 编排层（Orchestration） | 纪律层（Discipline） |
| **解决什么** | "谁来做、用什么模型、怎么并行" | "怎么做才对、不能跳过什么、怎么验证" |
| **比喻** | 雇佣一个 11 人团队帮你干活 | 把你现有的助手训练成资深工程师 |
| **控制方式** | Agent 自己决定分解和路由（黑盒） | 用户明确知道当前在执行哪个 skill 的哪一步（白盒） |

**关键洞察**：
- OMO 让 Agent **更有能力**（多模型、并行、工具集成）
- Superpowers 让 Agent **更守规矩**（TDD、验证、根因分析、代码审查）

两者功能**几乎不重叠**，不是互斥替代关系，而是**互补叠加关系**。

---

## 三、逐项对比的详细发现

### 3.1 并行与编排：OMO 完胜，但 Superpowers 也有

- **OMO**：`delegate_task` + 后台并行 + 三级并发控制 + 30 分钟超时 + 状态轮询。这是系统级并行。
- **Superpowers**：`dispatching-parallel-agents` skill 仅支持独立调试/测试场景的并行，无并发控制、无超时管理。这是场景级并行。

**判断**：如果用户的主要痛点是"串行执行"，OMO 确实能系统性解决。但 OpenCode 本身也有 multi-session 和 batch tool 能力，加上 superpowers 的并行 skill，可以覆盖 60-70% 的场景。

### 3.2 流程纪律：Superpowers 完胜，OMO 完全没有

这是本次思考中**最意外的发现**：

| 纪律 | Superpowers | OMO |
|------|-------------|-----|
| TDD 铁律 | ✅ `test-driven-development`：RED→GREEN→REFACTOR，违反删代码 | ❌ 无约束，Agent 可能直接写实现 |
| 根因分析 | ✅ `systematic-debugging`：4 阶段，3 次失败质疑架构 | ❌ 无固定流程 |
| 验证闭环 | ✅ `verification-before-completion`：跑命令→读输出→确认 exit code | ⚠️ 只有"验证强制"声明，无具体 skill |
| 代码审查 | ✅ `requesting-code-review`：独立 reviewer，两阶段审查 | ❌ 无 review agent |
| 完成仪式 | ✅ `finishing-a-development-branch`：4 选项 + 清理 worktree | ❌ 无 |

**关键洞察**：OMO 的 Agent 能力更强，但**没有任何机制防止它瞎搞**。Superpowers 的 Agent 能力单一，但**每一步都有硬门禁**。

> 这解释了为什么有些用户觉得 OMO "看着很炫但实际产出不靠谱"——它解决了"快"的问题，没解决"对"的问题。

### 3.3 规划与设计：各有侧重

- **OMO Prometheus `/start-work`**：交互式访谈，像真实工程师一样澄清需求。优点是自动化，缺点是访谈后无显式用户批准门。
- **Superpowers `brainstorming` + `writing-plans`**：设计文档→用户批准→精确到文件路径的计划→严格执行。优点是结构化可追溯，缺点是需要手动参与。

**判断**：对于资深用户（如当前用户），Superpowers 的规划流程更可控；OMO 的自动规划适合不想深入参与的新手。

### 3.4 工具与生态：OMO 更丰富

- **OMO 独有**：LSP/AST 工具、内置 MCP（Exa/context7/GitHub grep）、Boulder 状态持久化
- **Superpowers 独有**：worktree 隔离、分支完成仪式、skill 编写方法论

### 3.5 心智负担：OMO 显著更重

- **OMO**：需理解 11 个 Agent、Categories、并发控制、Hooks、32 个生命周期事件。黑盒编排，你不知道它为什么选这个模型。
- **Superpowers**：逐个 skill 按需启用，每个独立生效。白盒流程，每一步都知道在干什么。

**用户反馈验证**：用户之前就觉得 OMO "太重"，这与分析一致。

---

## 四、对用户具体场景的推理

### 用户画像
- 已掌握 OpenCode + multi-session + worktree（高级用户）
- 觉得 OMO "太重"
- 任务是"串行执行"的感觉
- 隐私敏感（倾向 OpenCode）

### 串行感的根因分析

**不是 OpenCode 架构问题**，因为：
1. OpenCode 本身支持 multi-session 并行
2. OpenCode 支持 batch tool 批量执行
3. OpenCode 支持 subagent orchestration

**真正的根因是**：
1. **提示词不够 batch**：一步一步问，没有一次性给足上下文和目标
2. **没有流程门禁**：Agent 容易跳过验证、跳过测试、"假装完成"
3. **Session 管理不当**：context window 膨胀导致响应变慢、AI 混淆

这些问题**Superpowers 的 skills 正好解决**，不需要升级到 OMO。

---

## 五、最终建议的推理过程

### 为什么不推荐 OMO？

1. **问题不匹配**：用户的痛点是"串行"和"质量不稳"，OMO 解决的是"并行编排"和"多模型"。
2. **心智负担**：用户已经觉得"重"，强行使用会导致排斥。
3. **隐私偏好**：OMO 增加了额外的编排层和可能的云端功能，与用户的隐私敏感冲突。
4. **已有能力覆盖**：用户的 multi-session + worktree 技巧已经能实现大部分并行需求。

### 为什么推荐 OpenCode + 精选 Superpowers？

1. **保留终端原生体验**：不增加额外的层和 overhead。
2. **解决真正的痛点**：TDD + 验证 + 根因分析，直接解决"质量不稳"和"串行感"。
3. **完全可控**：白盒流程，每一步都知道在干什么。
4. **渐进式采用**：逐个 skill 按需启用，不用一次性接受整套体系。
5. **组合推荐**：
   - `test-driven-development`：防止跳过测试
   - `verification-before-completion`：防止"假装完成"
   - `systematic-debugging`：遇到 bug 不瞎猜
   - `writing-plans` + `executing-plans`：复杂任务先规划
   - `dispatching-parallel-agents`：需要并行时手动触发

### 什么时候应该重新考虑 OMO？

如果同时满足以下所有条件：
1. 任务**必须**多模型协作（如：视觉分析 + 深度推理 + 代码生成同时发生）
2. 任务**必须**自动分解（50+ 文件重构，手动规划不现实）
3. 愿意接受黑盒编排和额外 overhead
4. 需要 LSP/AST 工具或内置 MCP

---

## 六、组合使用的边界条件

理论上 **OMO + Superpowers** 是最佳实践，但实际有坑：

1. **冲突风险**：OMO 的自动编排可能绕过 Superpowers 的硬门禁（如 Sisyphus 委派后子 Agent 不执行 TDD）。
2. **配置爆炸**：两套系统叠加，调试难度指数级上升。
3. **Token 成本**：OMO 本身就很重，叠加 Superpowers 的大量 prompt injection，成本更高。

**如果一定要组合**：
- OMO 做**宏观编排**（启动并行后台任务）
- 在 OMO 的自定义 Skills 中**嵌入核心约束**（TDD、验证优先）
- 不要用完整的 14 个 Superpowers，只选 2-3 个最关键的

---

## 七、类比总结

> **OMO 是"雇佣一个团队帮你干活"**——团队能力强、分工细、并行快，但你需要信任他们，不能 micromanage。
>
> **Superpowers 是"把你现有的助手训练成资深工程师"**——能力没有变强，但每一步都按规矩来、不跳过、不瞎猜、交付可验证。
>
> **当前用户的任务一个人能搞定，只是干得不规矩——选 Superpowers。**
>
> **只有当任务必须一个团队才能搞定——再考虑 OMO。**

---

> **更新**: 2026-05-11
> **状态**: active
> **相关**: [oh-my-opencode](oh-my-opencode.md) | [OpenCode](../CLI+TUI/OpenCode/OpenCode.md) | [superpowers](../../02_L2约束层-技能和规范/superpowers.md)
