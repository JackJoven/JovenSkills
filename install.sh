#!/usr/bin/env bash
# JovenSkills 多宿主一键安装 / 卸载脚本
# 同时软链到 ~/.agents/skills (Antigravity / 通用 Agent)、~/.claude/skills、~/.codex/skills
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="$ROOT/skills"
TARGETS=(
  "$HOME/.gemini/config/skills"
  "$HOME/.agents/skills"
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
)

MODE="install"
CLEAN_LEGACY=0

for arg in "$@"; do
  case "$arg" in
    --uninstall) MODE="uninstall" ;;
    --clean-legacy) CLEAN_LEGACY=1 ;;
    -h|--help)
      cat <<'EOF'
用法:
  bash install.sh                 安装全部 JovenSkills 到 ~/.agents/skills, ~/.claude/skills, ~/.codex/skills
  bash install.sh --clean-legacy  安装同时清理旧版 ray / ray-* 同名软链
  bash install.sh --uninstall     卸载指向本仓库的 joven / joven-* 软链
EOF
      exit 0
      ;;
    *)
      echo "未知参数: $arg (使用 --help 查看说明)" >&2
      exit 1
      ;;
  esac
done

LEGACY_NAMES=(
  ray ray-obsidian ray-writer ray-kb ray-kepu ray-cover ray-explainer
  ray-wechat ray-x-article ray-broll ray-trend-search grok-live-search
  ray-benchmark ray-metrics ray-aluframe ray-vps ray-consult ray-launch
  ray-multimodel ray-report
)

if [[ "$MODE" == "uninstall" ]]; then
  removed=0
  for target_root in "${TARGETS[@]}"; do
    [[ -d "$target_root" ]] || continue
    for dir in "$SKILLS_DIR"/*/; do
      name="$(basename "$dir")"
      dest="$target_root/$name"
      if [[ -L "$dest" && "$(readlink "$dest")" == "${dir%/}" ]]; then
        rm -f "$dest"
        removed=$((removed + 1))
      fi
    done
  done
  echo "已卸载 $removed 条 JovenSkills 软链。"
  exit 0
fi

if [[ "$CLEAN_LEGACY" -eq 1 ]]; then
  cleaned=0
  for target_root in "${TARGETS[@]}"; do
    [[ -d "$target_root" ]] || continue
    for old in "${LEGACY_NAMES[@]}"; do
      if [[ -L "$target_root/$old" ]]; then
        rm -f "$target_root/$old"
        cleaned=$((cleaned + 1))
      fi
    done
  done
  echo "已清理 $cleaned 条旧版 ray-* 软链。"
fi

installed=0
for target_root in "${TARGETS[@]}"; do
  mkdir -p "$target_root"
  for dir in "$SKILLS_DIR"/*/; do
    name="$(basename "$dir")"
    [[ -f "$dir/SKILL.md" ]] || continue
    ln -sfn "${dir%/}" "$target_root/$name"
    installed=$((installed + 1))
  done
done

echo "安装完成：已在 ${#TARGETS[@]} 个宿主目录建立软链（共 $installed 条链接）。"
echo "支持宿主：Antigravity (~/.gemini/config/skills)、通用 Agents (~/.agents/skills)、Claude Code (~/.claude/skills)、Codex (~/.codex/skills)"
