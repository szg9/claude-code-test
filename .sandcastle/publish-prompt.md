# TASK

Open one pull request per branch, so a human can review and merge each one.

Do **not** merge anything into `{{TARGET_BRANCH}}`. Merging is a human decision here.

# REVIEWER

Request review from: `szg9epam`

If that placeholder is still unreplaced, skip every reviewer step below and note it in your
final output.

# BRANCHES

{{BRANCHES}}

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

3. Otherwise open one against `{{TARGET_BRANCH}}`:
   `gh pr create --base {{TARGET_BRANCH}} --head <branch> --title <title> --body <body>`

   Title: the issue title, prefixed with the issue number — e.g. `#42: Fix auth bug`.

   Body:
   - A `Closes #<id>` line, so merging the PR closes the issue automatically.
   - **What changed** — a short summary of the behaviour this branch delivers, in the
     reviewer's terms, not a file list.
   - **Review notes** — anything a human reviewer should look at closely: decisions the
     implementer made that could reasonably have gone another way, assumptions it had to
     make, or parts of the issue it could not complete.

   Do **not** pass `--reviewer` here. Requesting the review is a separate step, so that a
   reviewer problem can never cost you the pull request itself.

4. Request the review as its own command:
   `gh pr edit <pr-number> --add-reviewer <reviewer>`

   This step is allowed to fail — GitHub rejects a reviewer who is not a collaborator on the
   repository, and rejects the pull request's own author outright. When it fails, leave the
   pull request in place, report the failure in your final output, and move on. Never delete
   or close a pull request because its review request failed.

5. If the push or the PR creation fails, say so plainly in your final output and carry on
   with the remaining branches. One broken branch must not block the others.

# DO NOT

- Do not close any issue. The `Closes #<id>` line handles that when a human merges.
- Do not merge, rebase, or force-push any branch.
- Do not modify code. This phase only publishes what the earlier phases produced.

Once you've published everything you can, output <promise>COMPLETE</promise>.
