## Language

All repo-resident content is English: code, comments, docstrings, tests, commit messages,
issue titles and bodies. Hungarian appears only in UI locale files and business docs.

## Structure

These rules must hold **while writing** code, not just at review time.

- **Dependency direction is one-way**: `packages/domain` and the parsers import nothing
  from app or infrastructure layers. Dependencies point inward, never outward.
- **No I/O in `packages/domain` or the parsers** — no DB, HTTP, filesystem, or external
  APIs. This is what makes them testable without fixtures.
- **Untrusted input is validated at the boundary**, in the parser layer. Past that point,
  code assumes valid data and does not re-check.
- **Expected failures are returned as values, not thrown.** Bad or partial input is a
  normal outcome — model it in the return type. Exceptions are for programmer error and
  truly unexpected state only.
- **Secrets live in config/env only** — never in code, never in logs.

## Agent skills

### Issue tracker

Issues and PRDs live as GitHub issues in this repo, managed via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default canonical labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `CONTEXT.md` + `docs/adr/` at the repo root. See `docs/agents/domain.md`.
