#!/usr/bin/env bash
# JovenSkills 构建校验脚本：校验全部 Skill 完整性、frontmatter name、description 字数上限，并生成 dist/ 与 WorkBuddy 导入包
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DIR="$ROOT/skills"
DIST="$ROOT/dist/skills"
WORKBUDDY_DIST="$ROOT/dist/workbuddy"

rm -rf "$DIST" "$WORKBUDDY_DIST"
mkdir -p "$DIST" "$WORKBUDDY_DIST"

if ! command -v python3 >/dev/null 2>&1; then
  echo "FAIL: 缺少 python3，无法校验和生成导入包" >&2
  exit 1
fi

count=0
skipped=0
for dir in "$SKILLS_DIR"/*/; do
  name="$(basename "$dir")"

  if [[ "$name" == *beta* ]]; then
    echo "skip (beta): $name"
    skipped=$((skipped + 1))
    continue
  fi

  skill_md="$dir/SKILL.md"
  if [[ ! -f "$skill_md" ]]; then
    echo "FAIL: $name 缺 SKILL.md" >&2
    exit 1
  fi

  declared="$(grep -m1 '^name:' "$skill_md" | sed 's/^name:[[:space:]]*//')"
  if [[ "$declared" != "$name" ]]; then
    echo "FAIL: $name 的 frontmatter name='$declared' 与目录名不符" >&2
    exit 1
  fi

  python3 "$ROOT/tools/check_description.py" "$skill_md"

  cp -R "$dir" "$DIST/$name"
  rm -rf "$DIST/$name/author-profile.md" "$DIST/$name/local"
  python3 "$ROOT/tools/package_workbuddy.py" "$dir" "$WORKBUDDY_DIST/$name.zip" >/dev/null
  echo "ok: $name"
  count=$((count + 1))
done

echo "---"
echo "构建完成：$count 个 Skill 通过校验进入产物（跳过 $skipped 个 beta）。"
echo "目录产物：dist/skills/"
echo "WorkBuddy 导入包：dist/workbuddy/"
