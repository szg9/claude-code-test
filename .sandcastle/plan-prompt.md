# ISSUES

Here are the open issues in the repo:

<issues-json>

!`gh issue list --state open --limit 100 --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`

</issues-json>

Here are the pull requests that are already open:

<open-prs-json>

!`gh pr list --state open --limit 100 --json number,title,headRefName,body --jq '[.[] | {number, title, headRefName, body}]'`

</open-prs-json>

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
3. **Always check for file-level collisions.** Among the issues left unblocked by steps 1–2,
   check whether any two are likely to modify the same files or modules. Ticket authors
   deliberately avoid naming file paths, so this class of conflict is never declared — it can
   only be inferred. Where two otherwise-unblocked issues would collide, keep the
   higher-priority one unblocked and treat the other as blocked by it.

An issue is **unblocked** if it has zero blocking dependencies on other open issues.

For each unblocked issue, assign a branch name using the exact format `sandcastle/issue-{id}` (no slug or other suffix). This must be deterministic so that re-planning the same issue always produces the same branch name and accumulated progress is preserved.

# OUTPUT

Output your plan as a JSON object wrapped in `<plan>` tags:

<plan>
{"issues": [{"id": "42", "title": "Fix auth bug", "branch": "sandcastle/issue-42"}]}
</plan>

Include only unblocked issues, and never an in-flight one. If every remaining issue is blocked, include the single highest-priority candidate (the one with the fewest or weakest dependencies). If every issue is in flight, emit an empty plan.

Always emit the `<plan>` tags, even when there is nothing to do. If there are no issues to work on at all, output `<plan>{"issues": []}</plan>` so the run can exit cleanly.
