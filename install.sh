#!/bin/sh
set -eu

# Simplified Technical English (STE) skills installer (POSIX sh, zero dependencies).

SKILLS="ste ste-help ste-rewrite ste-review"
ALL_TARGETS="agents claude codex opencode cursor windsurf cline gemini antigravity"

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SRC_SKILLS_DIR="$SCRIPT_DIR/skills"

TARGETS=""
DRY_RUN=0
UNINSTALL=0

usage() {
  cat <<'EOF'
Usage: install.sh [options]

Install or uninstall the Simplified Technical English (STE) skills from this repository.

Options:
  --target <name|all>  Target client name, comma-separated list, or "all".
                       Repeat --target to select multiple targets.
  --dry-run            Show planned actions without changing files.
  --uninstall          Remove only ste, ste-help, ste-rewrite, and ste-review.
  --help               Show this help message.

Supported targets:
  agents       ~/.agents/skills
  claude       $CLAUDE_CONFIG_DIR/skills (default: ~/.claude/skills)
  codex        $CODEX_HOME/skills (default: ~/.codex/skills)
  opencode     ~/.config/opencode/skills
  cursor       ~/.cursor/skills
  windsurf     ~/.codeium/windsurf/skills
  cline        ~/.cline/skills
  gemini       ~/.gemini/skills
  antigravity  ~/.gemini/antigravity/skills

If you do not specify --target, the script selects every target whose parent
directory exists. If none exist, it selects "agents" (~/.agents/skills).
EOF
}

die() {
  printf 'Error: %s\n' "$1" >&2
  exit 1
}

is_valid_target() {
  case "$1" in
    agents|claude|codex|opencode|cursor|windsurf|cline|gemini|antigravity) return 0 ;;
    *) return 1 ;;
  esac
}

target_parent_dir() {
  case "$1" in
    agents) printf '%s\n' "$HOME/.agents" ;;
    claude) printf '%s\n' "${CLAUDE_CONFIG_DIR:-$HOME/.claude}" ;;
    codex) printf '%s\n' "${CODEX_HOME:-$HOME/.codex}" ;;
    opencode) printf '%s\n' "$HOME/.config/opencode" ;;
    cursor) printf '%s\n' "$HOME/.cursor" ;;
    windsurf) printf '%s\n' "$HOME/.codeium/windsurf" ;;
    cline) printf '%s\n' "$HOME/.cline" ;;
    gemini) printf '%s\n' "$HOME/.gemini" ;;
    antigravity) printf '%s\n' "$HOME/.gemini/antigravity" ;;
  esac
}

target_skills_dir() {
  parent=$(target_parent_dir "$1")
  printf '%s/skills\n' "$parent"
}

add_target() {
  t="$1"
  if [ "$t" = "all" ]; then
    TARGETS="$ALL_TARGETS"
    return 0
  fi
  if ! is_valid_target "$t"; then
    die "Unknown target '$t'. Supported targets: $ALL_TARGETS all"
  fi
  case " $TARGETS " in
    *" $t "*) ;;
    *) TARGETS="${TARGETS:+$TARGETS }$t" ;;
  esac
}

while [ $# -gt 0 ]; do
  case "$1" in
    --target)
      [ $# -ge 2 ] || die "--target requires a value."
      old_ifs=$IFS
      IFS=','
      for item in $2; do
        IFS=$old_ifs
        if [ -n "$item" ]; then
          add_target "$item"
        fi
      done
      IFS=$old_ifs
      shift 2
      ;;
    --target=*)
      val=${1#--target=}
      [ -n "$val" ] || die "--target requires a value."
      old_ifs=$IFS
      IFS=','
      for item in $val; do
        IFS=$old_ifs
        if [ -n "$item" ]; then
          add_target "$item"
        fi
      done
      IFS=$old_ifs
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    *)
      die "Unknown option '$1'. Run with --help for usage."
      ;;
  esac
done

[ -n "${HOME:-}" ] || die "HOME is not set."

if [ -z "$TARGETS" ]; then
  for t in $ALL_TARGETS; do
    parent=$(target_parent_dir "$t")
    if [ -d "$parent" ]; then
      add_target "$t"
    fi
  done
  if [ -z "$TARGETS" ]; then
    TARGETS="agents"
  fi
fi

if [ "$UNINSTALL" -eq 0 ]; then
  [ -d "$SRC_SKILLS_DIR" ] || die "Source directory not found: $SRC_SKILLS_DIR"
  for s in $SKILLS; do
    [ -d "$SRC_SKILLS_DIR/$s" ] || die "Missing skill directory: $SRC_SKILLS_DIR/$s"
  done
fi

for t in $TARGETS; do
  dest_root=$(target_skills_dir "$t")
  if [ "$UNINSTALL" -eq 1 ]; then
    printf 'Target: %s (%s) [uninstall]\n' "$t" "$dest_root"
    for s in $SKILLS; do
      dest_dir="$dest_root/$s"
      if [ -e "$dest_dir" ]; then
        if [ "$DRY_RUN" -eq 1 ]; then
          printf '  [dry-run] remove %s\n' "$dest_dir"
        else
          rm -rf -- "$dest_dir"
          printf '  removed %s\n' "$dest_dir"
        fi
      else
        printf '  skip %s (not installed)\n' "$dest_dir"
      fi
    done
  else
    printf 'Target: %s (%s)\n' "$t" "$dest_root"
    if [ "$DRY_RUN" -eq 1 ]; then
      [ -d "$dest_root" ] || printf '  [dry-run] mkdir -p %s\n' "$dest_root"
    else
      mkdir -p -- "$dest_root"
    fi
    for s in $SKILLS; do
      src_dir="$SRC_SKILLS_DIR/$s"
      dest_dir="$dest_root/$s"
      if [ "$DRY_RUN" -eq 1 ]; then
        if [ -e "$dest_dir" ]; then
          printf '  [dry-run] replace %s\n' "$dest_dir"
        fi
        printf '  [dry-run] copy %s -> %s\n' "$src_dir" "$dest_dir"
      else
        rm -rf -- "$dest_dir"
        cp -R -- "$src_dir" "$dest_dir"
        printf '  installed %s\n' "$dest_dir"
      fi
    done
  fi
done
