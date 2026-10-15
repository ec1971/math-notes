#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
repo_dir="$(git -C "$project_dir" rev-parse --show-toplevel)"
if [[ "$repo_dir" != "$project_dir" ]]; then
  printf 'math-notes must have its own Git repository.\n' >&2
  exit 1
fi
cd "$project_dir"

if [[ -n "$(git ls-files --unmerged)" ]]; then
  printf 'Resolve Git conflicts before running push.\n' >&2
  exit 1
fi

git add --all
if ! git diff --cached --quiet; then
  if (( $# > 0 )); then
    message="$*"
  else
    # Describe the staged changes without requiring an AI service or API key.
    topics=()
    while IFS= read -r -d '' path; do
      case "$path" in
        topology/*) topic='topology notes' ;;
        algebra/*) topic='algebra notes' ;;
        ai/*) topic='AI/ML notes' ;;
        putnam/*) topic='Putnam notes' ;;
        preamble.tex|vendor/*) topic='shared formatting' ;;
        templates/*) topic='templates' ;;
        scripts/push.sh) topic='push shortcut' ;;
        README.md|AGENTS.md) topic='documentation' ;;
        Makefile|.vscode/*|.gitignore) topic='build setup' ;;
        *) topic='repository files' ;;
      esac
      found=false
      for existing in "${topics[@]-}"; do
        if [[ "$existing" == "$topic" ]]; then
          found=true
          break
        fi
      done
      if [[ "$found" == false ]]; then
        topics+=("$topic")
      fi
    done < <(git diff --cached --no-renames --name-only -z)
    message='Update '
    separator=''
    for topic in "${topics[@]}"; do
      message+="$separator$topic"
      separator=', '
    done
  fi
  printf 'Committing: %s\n' "$message"
  git commit -m "$message"
else
  printf 'No changes to commit.\n'
fi

# A failed push leaves the local commit available for retrying with push.
git push
