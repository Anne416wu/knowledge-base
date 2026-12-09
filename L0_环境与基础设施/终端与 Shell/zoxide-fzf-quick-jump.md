---
title: "zoxide + fzf 终端目录快速跳转"
tags:
  - 层/L0
  - 家族/终端
  - 类型/工具
---

# zoxide + fzf 终端目录快速跳转

> 多项目目录间跳转不必自建 `cd` 别名表：zoxide 按访问频率模糊跳，fzf 提供交互兜底，两行配置解决。

## 背景

项目分散在几个互不相邻的根目录：

- 工作项目：`~/Downloads/work/yhgl`
- 自研项目：`~/Downloads/project/pixiu-os`
- 自研项目：`~/Downloads/project/cloth-minigram-upgrade`

原始操作是 `cd ../..` 之后按层级重进，或者开多个标签页手动 `cd` 绝对路径。第一反应是"做几个同名命令"（`yhgl`、`pixiu`、`cloth`），于是写了一版：zsh 关联数组存路径表 → 循环 `eval` 生成同名函数 → `compdef` 挂补全 → `proj pixiu git status` 支持跳转后执行命令。

这版能跑，但有两个成本：

1. **维护点重复**：路径表、生成函数、补全三处要对齐；加项目要改表，且函数名是动态生成的，IDE 和 `whence` 不好看。
2. **踩到 zsh 5.9 的一个解析行为**：`typeset -A M=( … )` 字面量在元素对数为奇数时（如 3 对、5 对）报 `bad set of key/value pairs for associative array`，必须退化成逐条 `M[key]=value` 赋值。同一台机器上 `zsh -f -c 'typeset -A Q=( a=1 )'` 也能复现。

而"按项目名跳目录"这件事，成熟工具已经覆盖得更好——它们的排序来自**真实使用频率**，不需要你维护表。所以最终删掉了自建那块，只留 zoxide + fzf。

## 方案

环境：macOS（arm64）、zsh 5.9 + oh-my-zsh、zoxide 0.9.9、fzf 0.71.0，均通过 Homebrew 安装。

```bash
brew install zoxide fzf   # 已完成，无需重装
```

`~/.zshrc` 末尾加：

```zsh
# ---- 目录跳转 ----
# zoxide：z 关键字模糊跳转（按访问频率），zi 交互式
eval "$(zoxide init zsh)"
# fzf：Ctrl-T 文件、Ctrl-R 历史、Alt-C 目录
[[ -n ${ZSH_VERSION-} ]] && source <(fzf --zsh)
# `**` + TAB 模糊补全路径：cat **<TAB>、cd ../**<TAB>
[[ -r /opt/homebrew/opt/fzf/shell/completion.zsh ]] && source /opt/homebrew/opt/fzf/shell/completion.zsh
```

三个可选环境变量，按需加在这段之前：

```zsh
export _ZO_ECHO=1                                              # 跳转后打印目标路径，防跳错没察觉
export _ZO_EXCLUDE_DIRS="$HOME:$HOME/Downloads:$HOME/Library/*" # 不记录这些目录
export _ZO_FZF_OPTS="--height=60% --border"                     # 影响 zi 的 fzf 界面
```

**不要启用** oh-my-zsh 自带的 `z` / `autojump` / `fasd` 插件：它们都定义名为 `z` 的命令，会跟 zoxide 抢名字。检查方式：

```bash
grep -n '^plugins=' -A6 ~/.zshrc   # 里面不应出现 z / autojump / fasd
```

## 验证

```bash
zsh -i -c 'whence -w z zi; bindkey | grep -E "fzf-(file|cd|history)-widget"; z pixiu >/dev/null && echo $PWD'
```

实际输出（本机）：

```text
z: function
zi: function
"^R" fzf-history-widget
"^T" fzf-file-widget
"^[c" fzf-cd-widget
/Users/qinxuanwu/Downloads/project/pixiu-os
```

`z` 落到的目录正确，三个键位均已绑定。另外确认 `**` 补全生效：

```bash
zsh -i -c 'echo $+functions[_fzf_complete]'   # 输出 1
```

数据库与分数：

```bash
zoxide query -l     # 已记录目录（按分数）
zoxide query -s     # 带分数
```

实测刚接入时只有测试留下的 3~4 条，这是正常的——**zoxide 只记录你真正 `cd` 过的目录**，用几天后深层路径会自动出现在候选里。

## 用法速查

zoxide：

| 命令 | 作用 |
|---|---|
| `z yhgl` | 跳到分数最高的匹配目录 |
| `z pix` / `z cloth minigram` | 模糊匹配；多关键字按出现顺序匹配路径片段 |
| `z -` | 回上一个目录（等价 `cd -`） |
| `zi` | fzf 交互挑选（依赖 fzf） |
| `zoxide add ~/Downloads/work/yhgl` | 手动登记一个还没 `cd` 过的目录 |
| `zoxide remove <dir>` | 删除条目 |
| `zoxide edit` | 交互式编辑数据库 |

fzf：

| 快捷键 / 语法 | 作用 |
|---|---|
| `Alt-C` | 从当前目录向下模糊选目录并 `cd` |
| `Ctrl-R` | 模糊搜命令历史 |
| `Ctrl-T` | 模糊选文件，路径插入命令行 |
| `**<TAB>` | 路径参数补全，如 `code **<TAB>`、`cd ../**<TAB>`、`git diff **<TAB>` |

日常只需记住两条：`z 关键字` 直达，`zi` 或 `Alt-C` 兜底。

## 结论

- **别自建项目别名表**。zoxide 的分数来自真实使用频率，零维护，且天然覆盖 "手动 `cd` 过但没被别名收录" 的深层目录；自建表的唯一收益是固定名字，而 `z 简写` 已经够用。
- **zoxide 与 fzf 是配套而非二选一**：`z` 解决"我知道目标"的 90%，`zi` / `Alt-C` / `**<TAB>` 解决"说不清路径"的 10%。
- **加目录不用改配置**：首次 `cd` 进去即登记；脚本里批量补登记用 `zoxide add`。
- 边界：`z` 只跳**目录**，不跳文件；关键字命中多个同分目录时用 `zi` 选；跨机器不同步数据库（数据库在 `~/.local/share/zoxide/db.zo`）。
- 自建方案的局限（同样的坑可能出现在其他脚本里）：zsh 5.9 关联数组字面量在奇数元素时解析失败，写脚本时用逐条赋值而不是 `=(…)`。

## 关系

- **家族**：[终端](../index.md) · [Ghostty 配置](Ghostty%20配置.md) · [字体与 CJK 配置](字体与%20CJK%20配置.md)
- **产品**：zoxide 0.9.9、fzf 0.71.0、zsh 5.9（oh-my-zsh）
- **依赖**：Homebrew；`zi` 与 `**<TAB>` 依赖 fzf
- **相关实践**：[终端工具对比与选型](终端工具对比与选型.md)（终端模拟器选型，与本文职责不同）
- **可选延伸**：`sesh`（zoxide + tmux，按目录建/接会话，需 tmux）；`direnv`（进目录自动加载 `.envrc`）。`mise` 与 SDKMAN 都管 Java 版本，不建议同时启用。
