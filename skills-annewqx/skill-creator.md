---
slug: skills/skill-creator
title: Skill Creator
tags:
  - 类型/Skill分享
  - 来源/常用
  - 场景/元技能
---

# Skill Creator

> 把“每次都这样干”的流程，做成一个能被 Agent 稳定触发和复用的 Skill。

| 项目 | 说明 |
|---|---|
| 类型 | 常用 Skill（Claude 官方插件生态） |
| 适用 | 新建 Skill、改进旧 Skill、测试触发准确率 |
| 触发 | “帮我创建一个 skill”“优化这个 skill” |
| 产出 | `SKILL.md` + 测试用例 + 评测结果 |

## 解决什么问题

很多“Skill”最后只是一段放在聊天里的提示词：换个会话就忘，换个 Agent 就失效，触发也不稳定。

Skill Creator 把创建过程拆成可验证的循环：

1. 明确 Skill 要解决什么、什么时候用、什么时候不用
2. 写一版 `SKILL.md` 草稿
3. 准备几条真实测试提示，分别跑“带 Skill”和“不带 Skill”
4. 看结果、写断言、对比差异
5. 根据失败案例改描述和步骤，再跑一轮
6. 最后优化 description，让触发更准确

## 怎么用

```text
帮我创建一个 skill：每次代码审查后，
按模块生成问题清单，并给出修复优先级。
```

也可以把已有 Skill 丢给它：

```text
优化这个 skill 的触发描述，减少误触发；
顺便跑几条测试用例看看。
```

## 适合与不适合

**适合**：重复流程、团队规范、固定输出格式、需要长期维护的个人工具。

**不适合**：一次性任务、只需要一段临时提示词、流程还没跑通就开始封装。

## 注意

- description 决定触发，正文决定执行质量；两者都要写清楚
- 先写“何时不用”，比堆一堆“何时用”更能减少误触发
- 测试用例要来自真实任务，不要自己编理想输入
- 不是所有 Skill 都需要跑完整评测；流程简单时可以先手动验证

## 获取

Claude Code 插件市场里的 `skill-creator@claude-plugins-official`；本机也可以从 `~/.agents/skills/skill-creator/` 读取。官方 Skill 仓库：[anthropics/skills](https://github.com/anthropics/skills){ target="_blank" rel="noopener" }。

GitHub 页面：[skills-annewqx/skill-creator.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/skill-creator.md){ target="_blank" rel="noopener" }
