---
title: "zoxide + fzf 终端目录快速跳转"
tags:
  - 层/L0
  - 家族/终端
  - 类型/工具
---

# zoxide + fzf 终端目录快速跳转

> 两次问答，从"自己写几个 cd 别名"到"用成熟工具，配置只剩 7 行"。

## 第一轮：有没有现成的目录跳转工具？

**我的问**

> 我在 Mac 上有几个项目目录：工作的 `~/Downloads/work/yhgl`，自己开发的 `~/Downloads/project/pixiu-os` 和 `~/Downloads/project/cloth-minigram-upgrade`。在 bash 里我只会 `cd ../..` 然后手动切根目录，有点麻烦。我能想到的办法是做几个同名命令，市面上有没有更快的成熟方案？

**你的答案**

有，而且你机器上已经装好了，只是没接线。

- `zoxide 0.9.9`（`/opt/homebrew/bin/zoxide`）：按**访问频率**记目录，`z 关键字` 直达
- `fzf 0.71.0`（`/opt/homebrew/bin/fzf`）：交互式兜底，`Alt-C` 选目录、`Ctrl-T` 选文件、`**<TAB>` 补路径
- 顺带装着 `sesh`（zoxide + tmux 的会话管理器）、`direnv`、`mise`，与本次跳转无关

**配置**：`~/.zshrc` 末尾加 7 行，`exec zsh` 生效。

```zsh
# ---- 目录跳转 ----
# zoxide：z 关键字模糊跳转（按访问频率），zi 交互式
eval "$(zoxide init zsh)"
# fzf：Ctrl-T 文件、Ctrl-R 历史、Alt-C 目录
[[ -n ${ZSH_VERSION-} ]] && source <(fzf --zsh)
# `**` + TAB 模糊补全路径：cat **<TAB>、cd ../**<TAB>
[[ -r /opt/homebrew/opt/fzf/shell/completion.zsh ]] && source /opt/homebrew/opt/fzf/shell/completion.zsh
```

**日常只用记两条**：`z 关键字` 直达，`zi` 或 `Alt-C` 说不清路径时兜底。

zoxide：

| 命令 | 作用 |
|---|---|
| `z yhgl` | 跳到分数最高的匹配目录 |
| `z pix` / `z cloth minigram` | 模糊匹配；多关键字按顺序匹配路径片段 |
| `z -` | 回上一个目录（等价 `cd -`） |
| `zi` | fzf 交互挑选 |
| `zoxide add ~/Downloads/work/yhgl` | 手动登记还没 `cd` 过的目录 |
| `zoxide query -l` / `-s` | 列出已记录目录 / 带分数 |
| `zoxide remove <dir>` / `zoxide edit` | 删条目 / 交互式编辑 |

fzf：

| 快捷键 | 作用 |
|---|---|
| `Alt-C` | 从当前目录向下模糊选目录并 `cd` |
| `Ctrl-R` / `Ctrl-T` | 模糊搜历史命令 / 选文件插入命令行 |
| `**<TAB>` | 路径参数补全，如 `code **<TAB>`、`cd ../**<TAB>` |

**验证**（本机实际输出）：

```text
$ zsh -i -c 'whence -w z zi; bindkey | grep -E "fzf-(file|cd|history)-widget"; z pixiu >/dev/null && echo $PWD'
z: function
zi: function
"^R" fzf-history-widget
"^T" fzf-file-widget
"^[c" fzf-cd-widget
/Users/qinxuanwu/Downloads/project/pixiu-os
```

`**` 补全也已加载：`zsh -i -c 'echo $+functions[_fzf_complete]'` 输出 `1`。

## 第二轮：那手写的别名那套可以不要了吗？

**我的问**

> zoxide 很好用啊，那你之前给我写的那一坨可以不用了吧？

**你的答案**

可以，已经删了。原来那版是：关联数组存路径表 → 循环 `eval` 生成 `yhgl` / `pixiu` / `cloth` 同名函数 → `compdef` 挂补全 → 支持 `proj pixiu git status` 跳转后执行。功能能用，但**不值得留**：

- **维护点重复**：路径表、生成函数、补全三处要对齐，加项目要改表
- **排序靠猜**：手写表不知道你最近在哪个目录干活，`z 关键字` 用的是真实使用频率
- **踩坑**：zsh 5.9 的 `typeset -A M=( … )` 在元素对数为奇数时（3 对、5 对）报 `bad set of key/value pairs`，得退化成逐条 `M[k]=v` 赋值

删完 `~/.zshrc` 只剩上面的 7 行，验证：

```text
$ whence -w proj yhgl pixiu cloth
proj: none        # 已移除
yhgl: none        # 已移除
pixiu: none       # 已移除
cloth: none       # 已移除
$ z pixiu
/Users/qinxuanwu/Downloads/project/pixiu-os   # 跳转照常
```

唯一要注意的点：**zoxide 只记你真正 `cd` 过的目录**。刚接入时库里只有几条，用几天自然就有了；想立刻补：

```bash
zoxide add ~/Downloads/work/yhgl
zoxide add ~/Downloads/project/cloth-minigram-upgrade
```

## 结论与边界

- 多项目跳转不要自建别名表：成熟工具零维护，还能命中你没写进表的深层目录
- zoxide 与 fzf 是配套：`z` 覆盖"知道目标"的多数场景，`zi` / `Alt-C` / `**<TAB>` 覆盖"说不清路径"
- `z` 只跳**目录**，不跳文件；命中多个同分目录时用 `zi`
- 数据库在 `~/.local/share/zoxide/db.zo`，跨机器不同步
- 可选调味：`export _ZO_ECHO=1`（跳转后打印路径）、`_ZO_EXCLUDE_DIRS`（不记录 `$HOME`、`~/Library/*`）、`_ZO_FZF_OPTS`（改 `zi` 界面）
- 不要启用 oh-my-zsh 自带的 `z` / `autojump` / `fasd` 插件，它们都定义 `z`，会抢名字

## 关系

- **家族**：[终端](../index.md) · [Ghostty 配置](Ghostty%20配置.md) · [字体与 CJK 配置](字体与%20CJK%20配置.md)
- **产品**：zoxide 0.9.9、fzf 0.71.0、zsh 5.9（oh-my-zsh）
- **依赖**：Homebrew；`zi` 与 `**<TAB>` 依赖 fzf
- **相关实践**：[终端工具对比与选型](终端工具对比与选型.md)（终端模拟器选型，与本文职责不同）
- **可选延伸**：`sesh`（按目录建/接 tmux 会话，需 tmux）；`direnv`（进目录自动加载 `.envrc`）。`mise` 与 SDKMAN 都管 Java 版本，不建议同时启用。
