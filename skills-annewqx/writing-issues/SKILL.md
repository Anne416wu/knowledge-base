---
slug: skills/writing-issues
name: writing-issues
description: Use when a feature branch has been completed and the user needs a structured issue template file for manual post-implementation review. Triggered by requests to create an issues file, review checklist, or post-dev QA notes after a feature branch.
tags:
  - 类型/Skill分享
  - 来源/Matt Pocock
  - 场景/工程
---

# writing-issues

> 来源：[Matt Pocock 的 writing-issues](https://github.com/mattpocock/skills){ target="_blank" rel="noopener" }，不是本站自建，本站仅作中文整理与索引。

Create a markdown issue template after a feature branch is complete, so the user can manually record problems found in each module.

## When to use

- User says a feature branch is done and asks for an "issues file", "issue template", or "review checklist"
- User provides a branch name and a list of files/components changed in the branch
- The task is purely about scaffolding a fill-in-the-blank template, not diagnosing issues

## Output location

1. Check if the current project has superpowers-related documentation under `docs/`:
   - Look for a `docs/superpowers/` directory, **OR**
   - Look for any markdown file under `docs/` whose content or filename references superpowers (e.g. `superpowers.md`, `02_L2约束层-技能和规范/superpowers.md`).
2. If superpowers documentation exists, place the file in `docs/superpowers/issue/`.
3. Otherwise, place it in `docs/issues/`.
4. Create the directory if it does not exist.

## File naming

Format: `YYYY-MM-DD-HHMM-<branch-name>-issues.md`

- Use the current local date and time.
- Use the branch name exactly as the user provides it.
- Lowercase the branch name but keep hyphens.

## File content

```markdown
# <branch-name>

## <function>-<file-or-component-name>



## <function>-<file-or-component-name>


```

Rules:

- One top-level heading (`#`) with the branch name.
- One second-level heading (`##`) per major file or component.
- Heading text format: `功能-文件/组件名` (function-file/component-name). Derive the function from what that file/component does in this branch.
- After every `##` heading, output exactly two blank lines so the user can type issues inline.
- Do not add bullet lists, checkboxes, or placeholder text under the headings.
- End the file with two blank lines after the last heading's blank lines.

## Common mistakes

- Creating the file in `docs/issues/` when superpowers docs already exist elsewhere under `docs/`.
- Omitting the `#` from the top heading.
- Leaving only one blank line or adding explanatory placeholder text under headings.
- Using a generic heading like `## 同步配置` for multiple unrelated files instead of splitting by component.
- Guessing a fixed time like `1200` instead of using the current local time.

## Example

Branch: `feat-mkdocs-material-site`
Files/components: `mkdocs.yml`, `docs/index.md`, `docs/assets/extra.css`, `.github/workflows/deploy.yml`

Result in `docs/superpowers/issue/2026-06-14-1156-feat-mkdocs-material-site-issues.md`:

```markdown
# feat-mkdocs-material-site

## 站点配置-mkdocs.yml



## 首页内容-index.md



## 主题配置-extra.css



## 部署配置-deploy.yml


```
