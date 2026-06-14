#!/usr/bin/env bash
# Claude Code status line -- mirrors p10k-lean prompt style
# Left:  dir (blue) | git branch + status (color-coded) | prompt_char
# Right: vim mode | context usage (tokens) | lines +/- | time | model
input=$(cat)

# helper: format token count as human-readable (e.g. 15500 -> 15.5k, 200000 -> 200k)
fmt_tokens() {
  local n=$1
  if [ "$n" -ge 1000000 ]; then
    printf '%.1fM' "$(echo "scale=1; $n/1000000" | bc)"
  elif [ "$n" -ge 1000 ]; then
    printf '%.1fk' "$(echo "scale=1; $n/1000" | bc)"
  else
    printf '%d' "$n"
  fi
}

# --- cwd (shortened, anchor-aware like p10k) ---
cwd=$(echo "$input" | jq -r '.workspace.current_dir // empty')
if [ -n "$cwd" ]; then
  cwd=$(basename "$cwd")
fi

# --- git branch + detailed status (skip optional locks) ---
git_info=""
if command -v git &>/dev/null; then
  real_dir=$(echo "$input" | jq -r '.workspace.current_dir')
  branch=$(git -C "$real_dir" --no-optional-locks rev-parse --abbrev-ref HEAD 2>/dev/null)
  if [ -n "$branch" ] && [ "$branch" != "HEAD" ]; then
    # Parse porcelain status for detailed indicators
    staged=0; modified=0; untracked=0; conflicted=0
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      xy="${line:0:2}"
      case "$xy" in
        *U|U*|AA|DD) conflicted=$((conflicted + 1)) ;;
        ?[MADRC])    staged=$((staged + 1)) ;;
        [MADRC]?)    modified=$((modified + 1)) ;;
        \?\?)        untracked=$((untracked + 1)) ;;
        *)           modified=$((modified + 1)) ;;
      esac
    done < <(git -C "$real_dir" --no-optional-locks status --porcelain 2>/dev/null)

    git_info=$(printf '\033[38;5;75m%s\033[0m' "$branch")  # cyan branch
    # p10k colors: clean=76(green), modified=178(yellow), untracked=39(blue), conflicted=196(red)
    [ "$staged" -gt 0 ]     && git_info="$git_info $(printf '\033[38;5;76m+%d\033[0m' "$staged")"
    [ "$modified" -gt 0 ]   && git_info="$git_info $(printf '\033[38;5;178m!%d\033[0m' "$modified")"
    [ "$untracked" -gt 0 ]  && git_info="$git_info $(printf '\033[38;5;39m?%d\033[0m' "$untracked")"
    [ "$conflicted" -gt 0 ] && git_info="$git_info $(printf '\033[38;5;196m~%d\033[0m' "$conflicted")"
  fi
fi

# --- context window: show used_tokens/total_tokens + percentage with color thresholds ---
ctx=""
total_input=$(echo "$input" | jq -r '.context_window.total_input_tokens // empty')
ctx_size=$(echo "$input" | jq -r '.context_window.context_window_size // empty')
used_pct=$(echo "$input" | jq -r '.context_window.used_percentage // empty')
if [ -n "$total_input" ] && [ -n "$ctx_size" ]; then
  used_fmt=$(fmt_tokens "$total_input")
  total_fmt=$(fmt_tokens "$ctx_size")
  # Smart Zone ≈ 100k tokens; Dumb Zone starts ~200k
  # Green <100k (smart zone), Yellow 100k-200k (approaching dumb), Red ≥200k (dumb zone)
  if [ "$total_input" -ge 200000 ]; then
    ctx=$(printf '\033[38;5;196m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  elif [ "$total_input" -ge 100000 ]; then
    ctx=$(printf '\033[38;5;178m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  else
    ctx=$(printf '\033[38;5;76m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  fi
fi

# --- lines added/removed ---
lines_info=""
added=$(echo "$input" | jq -r '.cost.total_lines_added // 0')
removed=$(echo "$input" | jq -r '.cost.total_lines_removed // 0')
if [ "$added" -gt 0 ] || [ "$removed" -gt 0 ]; then
  lines_info=$(printf '\033[38;5;76m+%d\033[0m/\033[38;5;196m-%d\033[0m' "$added" "$removed")
fi

# --- vim mode ---
vim_mode=$(echo "$input" | jq -r '.vim.mode // empty')
vim_part=""
if [ -n "$vim_mode" ]; then
  vim_part=$(printf '\033[38;5;208m[%s]\033[0m ' "$vim_mode")
fi

# --- time (p10k RIGHT_PROMPT includes time, 24h format) ---
time_str=$(date +%H:%M)

# --- model name: match model.id from JSON to ANTHROPIC_DEFAULT_*_MODEL_NAME ---
model_id=$(echo "$input" | jq -r '.model.id // empty')
case "$model_id" in
  *opus*)   model="${ANTHROPIC_DEFAULT_OPUS_MODEL_NAME:-$model_id}" ;;
  *sonnet*) model="${ANTHROPIC_DEFAULT_SONNET_MODEL_NAME:-$model_id}" ;;
  *haiku*)  model="${ANTHROPIC_DEFAULT_HAIKU_MODEL_NAME:-$model_id}" ;;
  *)        model="${model_id}" ;;
esac

# --- assemble left side ---
left=""
if [ -n "$cwd" ]; then
  left=$(printf '\033[38;5;31m%s\033[0m' "$cwd")     # p10k dir foreground
fi
if [ -n "$git_info" ]; then
  left="$left $git_info"
fi
# p10k prompt char (green when OK)
left="$left $(printf '\033[38;5;76m\xe2\x9d\xaf\033[0m')"

# --- assemble right side ---
right=""
[ -n "$vim_part" ] && right="$vim_part"
[ -n "$ctx" ]      && right="$right$ctx"
[ -n "$lines_info" ] && { [ -n "$right" ] && right="$right "; right="$right$lines_info"; }
[ -n "$time_str" ] && { [ -n "$right" ] && right="$right "; right="$right$(printf '\033[38;5;242m%s\033[0m' "$time_str")"; }
if [ -n "$model" ]; then
  [ -n "$right" ] && right="$right "
  right="$right$(printf '\033[38;5;242m%s\033[0m' "$model")"
fi

# --- output (left + separator + right, no right-alignment to support dynamic resize) ---
if [ -n "$right" ]; then
  printf '%s  %s' "$left" "$right"
else
  printf '%s' "$left"
fi
