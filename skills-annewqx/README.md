# Annewqx Skills

这里是 `knowledge-base` 仓库里的 Skill 发布目录，和博客的 Skill 分享模块一一对应：

- 博客总览：<https://anne416wu.github.io/knowledge-base/skills/>
- 本目录：`skills-annewqx/`
- 约定：带 `SKILL.md` 的子目录是可直接安装的 Skill；单篇 `.md` 是博客说明页

## 可安装 Skill

| Skill | GitHub 源码 | 博客说明 | 安装 |
|---|---|---|---|
| `email-and-report-writing` | [目录](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/email-and-report-writing) | [打开](https://anne416wu.github.io/knowledge-base/skills/email-and-report-writing/) | `cp -R skills-annewqx/email-and-report-writing ~/.agents/skills/` |
| `claude-code-setup-personalized` | [目录](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/claude-code-setup-personalized) | [打开](https://anne416wu.github.io/knowledge-base/skills/claude-code-setup/) | `cp -R skills-annewqx/claude-code-setup-personalized ~/.agents/skills/` |

## 配置指南（非 Skill）

| 页面 | GitHub 源码 | 博客 |
|---|---|---|
| Claude Code 多模型源快速切换 | [目录](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/claude-code-model-switch-guide) | [打开](https://anne416wu.github.io/knowledge-base/skills/claude-code-model-switch/) |

## 博客说明页

这些页面讲用法、触发词和边界，源文件是博客文章，不是可安装的 Skill 目录。

| 页面 | GitHub | 博客 |
|---|---|---|
| Git 项目周报生成 | [git-weekly-report.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/git-weekly-report.md) | [打开](https://anne416wu.github.io/knowledge-base/skills/git-weekly-report/) |
| MkDocs 经验文章发布 | [mkdocs-experience-post.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/mkdocs-experience-post.md) | [打开](https://anne416wu.github.io/knowledge-base/skills/mkdocs-experience-post/) |
| Skill Creator | [skill-creator.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/skill-creator.md) | [打开](https://anne416wu.github.io/knowledge-base/skills/skill-creator/) |
| 找 Skill | [find-skills.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/find-skills.md) | [打开](https://anne416wu.github.io/knowledge-base/skills/find-skills/) |
| Humanizer-zh | [humanizer-zh.md](https://github.com/Anne416wu/knowledge-base/blob/main/skills-annewqx/humanizer-zh.md) | [打开](https://anne416wu.github.io/knowledge-base/skills/humanizer-zh/) |

## 新增一个 Skill

1. 新建 `skills-annewqx/<skill-name>/SKILL.md`，frontmatter 至少包含 `name`、`description`、`slug`
2. 在博客 `skills-annewqx/skills-annewqx-index.md` 增加卡片和场景行
3. 在 `mkdocs.yml` 的「Skill 分享」下加入导航
4. 把本 README 的表格补一行，保证 GitHub 和博客能互相找到
5. 确认没有内部系统名、账号、密钥和公司数据
