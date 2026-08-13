#!/usr/bin/env bash
# Remove the worktrees and branches whose work has already landed.
#
# Sandcastle leaves one worktree per issue behind after every run, each carrying a
# full copy of node_modules. They are safe to delete: a worktree is a disposable
# checkout, recreated on the next run. Branches that have NOT landed are left
# strictly alone, so work in progress and unmerged pull requests are never touched.
#
#   npm run sandcastle:clean            # local worktrees and branches only
#   npm run sandcastle:clean -- --remote  # also delete the branches on origin
set -euo pipefail

TARGET="${TARGET_BRANCH:-main}"
DELETE_REMOTE=false
[[ "${1:-}" == "--remote" ]] && DELETE_REMOTE=true

git fetch --prune --quiet origin

cleaned=0
kept=0

for worktree in .sandcastle/worktrees/*/; do
  [[ -d "$worktree" ]] || continue

  branch=$(git -C "$worktree" branch --show-current 2>/dev/null || true)
  if [[ -z "$branch" ]]; then
    echo "  ?  ${worktree} — no branch checked out, skipping"
    continue
  fi

  # The remote is the authority on what has landed: a branch merged on GitHub but
  # not yet pulled would look unmerged against a stale local target branch.
  if ! git merge-base --is-ancestor "$branch" "origin/${TARGET}" 2>/dev/null; then
    echo "  ·  ${branch} — not merged into origin/${TARGET}, keeping"
    kept=$((kept + 1))
    continue
  fi

  echo "  ✓  ${branch} — merged, removing"
  git worktree remove --force "$worktree"
  # -d rather than -D: refuses to delete anything git does not consider merged,
  # so a wrong answer above cannot silently destroy commits.
  git branch -d "$branch"
  if [[ "$DELETE_REMOTE" == true ]]; then
    git push --quiet origin --delete "$branch" 2>/dev/null \
      || echo "     (no remote branch to delete)"
  fi
  cleaned=$((cleaned + 1))
done

git worktree prune

echo
echo "Removed ${cleaned} merged worktree(s); kept ${kept} still in flight."
if [[ "$DELETE_REMOTE" != true && "$cleaned" -gt 0 ]]; then
  echo "Branches on origin were left in place. Re-run with --remote to delete those too."
fi
