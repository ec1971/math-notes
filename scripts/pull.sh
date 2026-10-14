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
  printf 'Resolve Git conflicts before running pull.\n' >&2
  exit 1
fi

# Use the branch's configured upstream; stop if it requires a merge.
git pull --ff-only "$@"
make
