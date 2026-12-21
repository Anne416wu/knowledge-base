---
slug: l0/terminal/zoxide-fzf
title: "zoxide + fzf 终端目录快速跳转"
tags:
  - 层/L0
  - 家族/终端
  - 类型/工具
---

# zoxide + fzf 终端目录快速跳转

> 一次真实的三轮对话：Agent 先手写了一坨 cd 别名，用户提醒去查成熟工具，最后配置只剩 7 行。留着弯路，因为弯路有信息量。文中"我"指用户，"Agent"指回复的 AI。

## 第一轮：用户想做几个同名命令，Agent 直接写了一大坨

**我的问**

> 我在 Mac 上有几个项目目录：工作的 `~/Downloads/work/yhgl`，自己开发的 `~/Downloads/project/pixiu-os` 和 `~/Downloads/project/cloth-minigram-upgrade`。在 bash 里我只会 `cd ../..` 然后手动切根目录，有点麻烦。我能想到的办法是做几个同名命令，有没有更快的方法？

**Agent 回答**

没有先确认机器上已经装了什么，直接按需求写了一套：关联数组存路径表 → 循环 `eval` 生成 `yhgl` / `pixiu` / `cloth` 同名函数 → `compdef` 挂补全 → `proj pixiu git status` 支持跳过去再执行命令。

??? note "当时给的那一坨（可以跳过，后面被删了）"

    ```zsh
    # ---- 项目快速跳转 ----
    typeset -gA PROJ_DIRS
    PROJ_DIRS[yhgl]="$HOME/Downloads/work/yhgl"
    PROJ_DIRS[pixiu]="$HOME/Downloads/project/pixiu-os"
    PROJ_DIRS[cloth]="$HOME/Downloads/project/cloth-minigram-upgrade"

    proj() {
      emulate -L zsh
      if (( $# == 0 )); then
        local k
        for k in ${(ok)PROJ_DIRS}; do printf '%-8s %s\n' "$k" "$PROJ_DIRS[$k]"; done
        return 0
      fi
      local d=$PROJ_DIRS[$1]
      if [[ -z $d ]]; then
        print -u2 "proj: 未知项目 '$1'，可用: ${(ok)PROJ_DIRS}"
        return 1
      fi
      builtin cd -- "$d" || return
      shift
      if (( $# )); then "$@"; fi
      return 0
    }

    for _k in ${(k)PROJ_DIRS}; do eval "${_k}() { proj ${_k} \"\$@\"; }"; done
    unset _k
    compdef '_arguments "1:project:(${(ok)PROJ_DIRS})"' proj ${(ok)PROJ_DIRS}
    ```

它确实能跑：`yhgl`、`pixiu`、`cloth` 都能跳，`proj pixiu git status` 也行。代价是路径表、生成函数、补全三处要一起维护，加项目就得改表；顺带还踩到 zsh 5.9 的坑——`typeset -A M=( … )` 在元素对数为奇数时（3 对、5 对）报 `bad set of key/value pairs`，只能退化成逐条 `M[k]=v` 赋值。

## 第二轮：用户让 Agent 去查成熟方案

**我的问**

> 据我所知市面上是有一些这种终端文件夹快速跳转的成熟插件的，我电脑上可能也装了一些，你帮我看看有没有，教教我用法。

**Agent 回答**

先扫环境，再谈方案。检查结果：常用的几个跳转工具里，**机器上已经装了两个但没接线**。

- `zoxide 0.9.9`：按访问频率记目录，`z 关键字` 直达
- `fzf 0.71.0`：`Alt-C` 选目录、`Ctrl-T` 选文件、`**<TAB>` 补路径
- 另外装着 `sesh`（zoxide + tmux 的会话管理器）、`direnv`、`mise`，与跳转无关
- oh-my-zsh 自带的 `z` / `autojump` / `fasd` 插件**别启用**，它们都定义 `z`，会跟 zoxide 抢名字

配置只需要在 `~/.zshrc` 末尾加 7 行：

```zsh
# ---- 目录跳转 ----
# zoxide：z 关键字模糊跳转（按访问频率），zi 交互式
eval "$(zoxide init zsh)"
# fzf：Ctrl-T 文件、Ctrl-R 历史、Alt-C 目录
[[ -n ${ZSH_VERSION-} ]] && source <(fzf --zsh)
# `**` + TAB 模糊补全路径：cat **<TAB>、cd ../**<TAB>
[[ -r /opt/homebrew/opt/fzf/shell/completion.zsh ]] && source /opt/homebrew/opt/fzf/shell/completion.zsh
```

日常只记两条：`z 关键字` 直达，`zi` 或 `Alt-C` 说不清路径时兜底。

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

验证（本机实际输出）：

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

## 第三轮：用户说"那一坨可以不用了"

**我的问**

> wow zoxide 很好用啊，那你给我写的那一坨可以不用了。

**Agent 回答**

删了。`~/.zshrc` 只剩上面 7 行，验证：

```text
$ whence -w proj yhgl pixiu cloth
proj: none        # 已移除
yhgl: none        # 已移除
pixiu: none       # 已移除
cloth: none       # 已移除
$ z pixiu
/Users/qinxuanwu/Downloads/project/pixiu-os   # 跳转照常
```

为什么该删，而不是两套并存：

- **排序靠猜 vs 靠用**：手写表不知道用户最近在哪个目录干活，`z` 用的是真实使用频率
- **维护点三处变零处**：加项目不用改表，`cd` 进去一次就登记
- **覆盖更深**：`z 关键字` 能命中没写进表的子目录

唯一要注意的点：**zoxide 只记真正 `cd` 过的目录**。刚接入时库里只有几条，用几天自然就有；想立刻补：

```bash
zoxide add ~/Downloads/work/yhgl
zoxide add ~/Downloads/project/cloth-minigram-upgrade
```

## 复盘：第一轮为什么会绕

- **Agent 没有先扫环境**，直接按"用户想要同名命令"的需求开工。正确顺序是先看已装工具（`command -v zoxide fzf autojump fasd`、`brew list`、`~/.zshrc` 里的 `plugins=`），再决定自建还是复用。
- **用户提出"市面上有成熟插件"才触发检索**。这类终端/CLI 基建需求，成熟度极高，先查再写几乎总是更划算。
- **自建的隐性成本**：三处维护、动态函数名难发现、zsh 版本坑（奇数元素关联数组字面量）。这些在"Agent 先写一版"时不会暴露，要等维护时才疼。
- 值得保留的部分：`proj xxx <cmd>`（跳过去顺带执行）这种组合能力 zoxide 没有直接对应，若真需要，用一行 `z yhgl && git status` 即可，不必包成函数。

## 结论与边界

- 多项目跳转不要自建别名表：成熟工具零维护，还能命中没写进表的深层目录
- zoxide 与 fzf 是配套：`z` 覆盖"知道目标"的多数场景，`zi` / `Alt-C` / `**<TAB>` 覆盖"说不清路径"
- `z` 只跳**目录**，不跳文件；命中多个同分目录时用 `zi`
- 数据库在 `~/.local/share/zoxide/db.zo`，跨机器不同步
- 可选调味：`export _ZO_ECHO=1`（跳转后打印路径）、`_ZO_EXCLUDE_DIRS`（不记录 `$HOME`、`~/Library/*`）、`_ZO_FZF_OPTS`（改 `zi` 界面）

## 关系

- **家族**：[终端](../index.md) · [Ghostty 配置](Ghostty%20%E9%85%8D%E7%BD%AE.md) · [字体与 CJK 配置](%E5%AD%97%E4%BD%93%E4%B8%8E%20CJK%20%E9%85%8D%E7%BD%AE.md)
- **产品**：zoxide 0.9.9、fzf 0.71.0、zsh 5.9（oh-my-zsh）
- **依赖**：Homebrew；`zi` 与 `**<TAB>` 依赖 fzf
- **相关实践**：[终端工具对比与选型](终端工具对比与选型.md)（终端模拟器选型，与本文职责不同）
- **可选延伸**：`sesh`（按目录建/接 tmux 会话，需 tmux）；`direnv`（进目录自动加载 `.envrc`）。`mise` 与 SDKMAN 都管 Java 版本，不建议同时启用。
