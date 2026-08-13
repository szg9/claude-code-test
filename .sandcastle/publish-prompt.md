# TASK

Open one **draft** pull request per branch, so a human can review and merge each one.

Draft is deliberate. The pull request has to exist — it is how the work becomes visible and
survives a failed run — but creating it is not the same as handing it over. A draft cannot be
merged, and carries a clear "not ready" marker, so the author can review and push fixes
before anyone else is pulled in.

Do **not** merge anything into `{{TARGET_BRANCH}}`. Merging is a human decision here.

Do **not** request a review from anyone, and do **not** mark any pull request ready for
review. The author does both by hand, once they are satisfied with the change. Requesting a
review — even on a draft — notifies the reviewer, which is precisely what the draft state
exists to defer.

# BRANCHES

These are the branches this run produced commits on:

{{BRANCHES}}

This list may be empty. That is normal — see the sweep below.

# ISSUES

Each branch is named `sandcastle/issue-{id}`, matching the issue it implements:

{{ISSUES}}

# SETUP

Run `gh auth setup-git` once before pushing, so git can authenticate to the remote
with the same token `gh` uses.

# FOR EACH BRANCH

1. Push it: `git push -u origin <branch>`

2. Check whether a pull request already exists for it:
   `gh pr list --head <branch> --state open --json number`

   If one does, the branch was worked in an earlier run and has just gained new commits.
   The push above already updated the PR — leave a comment noting what changed and move on
   to the next branch. Do not open a second PR.

3. Otherwise open one as a draft against `{{TARGET_BRANCH}}`:
   `gh pr create --draft --base {{TARGET_BRANCH}} --head <branch> --title <title> --body <body>`

   Title: the issue title, prefixed with the issue number — e.g. `#42: Fix auth bug`.

   Body:
   - A `Closes #<id>` line, so merging the PR closes the issue automatically.
   - **What changed** — a short summary of the behaviour this branch delivers, in the
     reviewer's terms, not a file list.
   - **Review notes** — anything a human reviewer should look at closely: decisions the
     implementer made that could reasonably have gone another way, assumptions it had to
     make, or parts of the issue it could not complete.

   This section is what the author reads to decide which pull requests deserve a deeper
   look, so be specific. "Chose to strip whitespace before comparing" is useful; "implemented
   the feature" is not.

   Never pass `--reviewer`, and never run `gh pr ready`.

4. If the push or the PR creation fails, say so plainly in your final output and carry on
   with the remaining branches. One broken branch must not block the others.

# SWEEP FOR ORPHANED BRANCHES

After handling the branches listed above, look for **orphans** — branches carrying unlanded
work that never got a pull request, because an earlier run died between committing and
publishing. Re-running does not surface them: the implementer resumes such a branch, finds
the work already done, commits nothing, and so the branch never appears in the list above.

Start by fetching, so you judge against the real remote state rather than a stale local copy:

`git fetch origin`

Then list every `sandcastle/issue-*` branch and keep only those meeting **all three**
conditions:

1. **It has commits that have not landed.** Skip the branch if
   `git merge-base --is-ancestor <branch> origin/{{TARGET_BRANCH}}` succeeds — that means it
   is already merged, and opening a pull request for it would either fail outright or create
   an empty one. Merged branches are supposed to still exist; their presence is not a
   defect.
2. **It has no open pull request** — `gh pr list --head <branch> --state open` comes back
   empty. Drafts count as open, so a branch already sitting in draft is published and must
   be left alone.
3. **Its issue is still open** — `gh issue view <id> --json state`. A closed issue means the
   work was resolved some other way, so leave the branch alone.

For each branch that passes all three, run the same numbered steps as above: push, then open
a draft pull request.

If nothing qualifies, say so and stop. An empty sweep is the normal case.

# DO NOT

- Do not close any issue. The `Closes #<id>` line handles that when a human merges.
- Do not delete any branch, merged or not. Cleanup is a human decision.
- Do not mark a pull request ready for review, and do not add reviewers. Handing the work
  over is the author's call, made by hand.
- Do not merge, rebase, or force-push any branch.
- Do not modify code. This phase only publishes what the earlier phases produced.

Once you've published everything you can, output <promise>COMPLETE</promise>.
