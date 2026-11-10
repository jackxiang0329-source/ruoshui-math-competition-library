#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="jackxiang0329-source/ruoshui-highschool-math"
command -v git >/dev/null || { echo 'git not installed' >&2; exit 1; }
command -v gh >/dev/null || { echo 'gh CLI not installed' >&2; exit 1; }
gh auth status >/dev/null
if [[ ! -d .git ]]; then
  git init -b main
fi
git add README.md .gitignore main.tex tex data qa scripts .github
if ! git diff --cached --quiet; then
  git commit -m 'Update ElegantBook high-school competition archive with QA-checked problems'
fi
if gh repo view "$REPO" >/dev/null 2>&1; then
  if ! git remote get-url origin >/dev/null 2>&1; then
    git remote add origin "https://github.com/$REPO.git"
  fi
  git push -u origin main
else
  gh repo create "$REPO" --private --source=. --remote=origin --push
fi
echo "https://github.com/$REPO"
