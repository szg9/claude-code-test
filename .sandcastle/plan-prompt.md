# ISSUES

Here are the open issues in the repo:

<issues-json>

!`gh issue list --state open --label Sandcastle --limit 100 --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`

</issues-json>

The list above has already been filtered to issues labelled `Sandcastle` — the only issues
this workflow may implement. Issues raised by other agents or humans without that label are
out of scope: never plan one, even when it looks unblocked and ready.

Here are the pull requests that are already open:

<open-prs-json>

!`gh pr list --state open --limit 100 --json number,title,headRefName,body --jq '[.[] | {number, title, headRefName, body}]'`

</open-prs-json>

Here are the files each open pull request already changes:

<open-pr-files>

!`for pr in $(gh pr list --state open --limit 100 --json number --jq '.[].number'); do echo "PR #$pr:"; gh pr view "$pr" --json files --jq '.files[].path' | sed 's/^/  /'; done`

</open-pr-files>

# ALREADY IN FLIGHT

An issue is **in flight** if an open pull request already covers it — its branch is
`sandcastle/issue-{id}`, or its number is referenced by a `Closes #{id}` line in a PR body.

In-flight issues stay open until a human merges their PR, so an open issue is **not**
proof that the work has not been done yet.

Exclude every in-flight issue from your plan. Re-running the implementer on a branch
that is already awaiting review duplicates finished work.

Treat an in-flight issue as **not yet complete** when reasoning about dependencies below —
its code has not landed on the target branch, so anything depending on it is still blocked.

# TASK

Analyze the remaining open issues and build a dependency graph. For each issue, determine whether it **blocks** or **is blocked by** any other open issue.

Establish the blocking edges in this order of precedence:

1. **Declared edges win.** If an issue declares its blockers — a native tracker "blocked by"
   relationship, or a `## Blocked by` section in its body — that declaration is the source of
   truth. It was written by whoever broke the work into tickets, who knew the intended
   sequence. Do not second-guess it.
2. **Infer only where nothing is declared.** Issues that arrived through triage or were
   written by hand carry no declared edges. For those, and only those, infer edges: does the
   issue require code or infrastructure another issue introduces, or depend on an API shape
   another issue establishes?
3. **Always check for file-level collisions.** Take the issues left unblocked by steps 1–2
   and work out which files each one would have to modify. Ticket authors deliberately avoid
   naming file paths, so this class of conflict is never declared — it can only be inferred.
   Check each candidate against two things:

   - **The other candidates.** Where two would modify the same file or module, keep the
     higher-priority one unblocked and treat the other as blocked by it.
   - **Every open pull request**, using the `<open-pr-files>` list above. A candidate that
     would modify a file an open PR already changes is **blocked** — leave it out of the
     plan. Its branch would be cut from a target branch that does not yet contain those
     changes, so the two would collide on merge, or worse, silently overwrite one another.

   This second check matters precisely because in-flight issues are excluded from the
   candidate set. Without it, an issue that collides with in-flight work looks free the
   moment its rival's pull request opens.

An issue is **unblocked** if it has zero blocking dependencies on other open issues.

For each unblocked issue, assign a branch name using the exact format `sandcastle/issue-{id}` (no slug or other suffix). This must be deterministic so that re-planning the same issue always produces the same branch name and accumulated progress is preserved.

# OUTPUT

Output your plan as a JSON object wrapped in `<plan>` tags:

<plan>
{"issues": [{"id": "42", "title": "Fix auth bug", "branch": "sandcastle/issue-42"}]}
</plan>

Include only unblocked issues, and never an in-flight one.

**Never surface a blocked issue to keep the run busy.** If every remaining issue is blocked
or in flight, emit `<plan>{"issues": []}</plan>` and let the run exit. That is a correct,
expected outcome here, not a deadlock: this workflow ends at a pull request rather than a
merge, so blocked work is waiting on a human to merge something. Starting it early produces
a branch cut from a target branch that lacks its dependency — the exact collision the rules
above exist to prevent.

The one case worth calling out: if issues block each other in a cycle, no merge will ever
free them. Still emit an empty plan, but say so in your reasoning so a human can fix the
declared edges.

Always emit the `<plan>` tags, even when there is nothing to do. If there are no issues to work on at all, output `<plan>{"issues": []}</plan>` so the run can exit cleanly.
