#!/usr/bin/env bash
set -euo pipefail

if [[ ! ${COMMIT_EMAIL:-} =~ ^([0-9]+\+)?[Yy]oshi-[Dd]ev-[Mm]ode@users\.noreply\.github\.com$ ]]; then
  echo "::error::Set LEETCODE_COMMIT_EMAIL to the exact noreply email shown in your GitHub email settings for Yoshi-dev-mode."
  exit 1
fi

if [[ -n $(git status --porcelain) ]]; then
  echo "::error::Expected a clean checkout."
  exit 1
fi

day=$(TZ=Asia/Manila date +%F)
if [[ -n $(git log -1 --format=%H --fixed-strings --grep="LeetCode-Docs-Day: $day") ]]; then
  echo "A documentation commit already exists for $day (Asia/Manila)."
  exit 0
fi

export LC_ALL=C
shopt -s nullglob
for patch in .github/leetcode-patches/*.patch; do
  if git apply --reverse --check "$patch" 2>/dev/null; then
    continue
  fi
  if ! git apply --check --index "$patch" 2>/dev/null; then
    echo "::warning::Skipping a queued patch that no longer applies: $patch"
    continue
  fi

  stats=$(git apply --numstat "$patch")
  if [[ $(printf '%s\n' "$stats" | wc -l) -ne 1 ]]; then
    echo "::error::A queued patch must target exactly one solution file: $patch"
    exit 1
  fi
  IFS=$'\t' read -r added removed path <<< "$stats"
  case "$path" in
    python/*.py|C++/*.cpp) ;;
    *) echo "::error::Unexpected solution path: $path"; exit 1 ;;
  esac
  if [[ ! $added =~ ^[0-9]+$ || ! $removed =~ ^[0-9]+$ ]] || ! git ls-files --error-unmatch -- "$path" > /dev/null; then
    echo "::error::A queued patch must edit an existing text solution."
    exit 1
  fi

  IFS= read -r subject < "$patch"
  if [[ $subject != "Subject: docs("* ]]; then
    echo "::error::Missing a meaningful docs commit subject in $patch"
    exit 1
  fi

  git apply --index "$patch"
  git diff --cached --check
  if [[ $(git diff --cached --name-status) != $'M\t'"$path" ]]; then
    echo "::error::The staged change must modify only $path."
    exit 1
  fi
  git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
    commit --author="Yoshi-dev-mode <$COMMIT_EMAIL>" -m "${subject#Subject: }" -m "LeetCode-Docs-Day: $day"
  git push origin HEAD:refs/heads/main
  exit 0
done
echo "No applicable documentation patches remain. No commit made."
