---
slug: skills/mkdocs-experience-post
title: MkDocs 经验文章发布
tags:
  - 类型/Skill分享
  - 来源/自建
  - 场景/写作
---

# MkDocs 经验文章发布

> 把一次和 agent 协作积累的经验，从“聊天记录”变成一篇可检索、可分享的知识库文章。

| 项目 | 说明 |
|---|---|
| 类型 | 自建 Skill |
| 适用 | 技术方案、配置踩坑、工具经验、评测、自动化流程 |
| 触发 | “记录一下这次经验”“写篇 post”“沉淀到知识库” |
| 产出 | 一篇带 slug、导航和部署验证的 MkDocs 页面 |

## 解决什么问题

经验留在会话里，下一次很难找；直接写篇文章，又容易漏掉位置、导航、脱敏和上线检查。

这个 Skill 把发布流程拆成固定步骤：

1. 从对话里提取事实：问题、失败方案、最终配置、验证结果、边界
2. 选文章位置：实践、L0、L1、L2、L3 或资源
3. 写 frontmatter 和正文，补 `slug`
4. 补资源和关系链接，更新导航与索引
5. 脱敏：密钥、内网地址、公司名、账号
6. 本地构建，确认没有 slug 错误和死链
7. 只提交本次相关文件，推送后等 GitHub Actions 部署

## 怎么用

```text
记录一下这次经验，沉淀到知识库
把这次踩坑写篇 post 并上线
```

默认发布到本知识库，不发 Hexo 博客 `annewqx.top`。如果想发到别处，先说目标。

## 关键约束

- 每个页面都要有合法的 `slug`，URL 才会是 ASCII 路径
- `docs/` 下是指向根目录章节的符号链接；新建顶层目录时要补链接
- 不要 `git add -A`，仓库里经常有其他任务留下的改动
- 构建用 `.venv/bin/mkdocs build`；有 WARNING/ERROR 先修再上线
- 文章里的示例要脱敏，内部系统名和账号不进入公开页面

## 获取

当前为本地自建 Skill。本文就是它发布流程的一个实例；需要复刻时，可以直接按上面的七步执行，或参考仓库里的 [发布工作流](https://github.com/Anne416wu/knowledge-base/blob/main/.github/workflows/deploy.yml){ target="_blank" rel="noopener" }。

GitHub 页面：[skills-annewqx/mkdocs-experience-post.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/mkdocs-experience-post.md){ target="_blank" rel="noopener" } · 发布目录：[skills-annewqx](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx){ target="_blank" rel="noopener" }
