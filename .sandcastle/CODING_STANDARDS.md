# Coding Standards
<!-- Reviewer agent tölti be code review-nál (@.sandcastle/CODING_STANDARDS.md).
     Csak azt tedd ide, amit egy tool NEM kap el, és ami NINCS már másik doksiban.
     A write-time architektúra-invariánsok a CLAUDE.md-ben élnek, nem itt. -->

## Language & Style
- All repo-resident content is English (code, identifiers, comments, docstrings, tests, commits).
  Hungarian only in UI locale files and business docs under docs/. (Source of truth: CLAUDE.md.)
- Formatting/linting is the tool's job (ruff / frontend linter). Don't flag what auto-fixes.
- Public functions are type-hinted (Python); no implicit `any` (TS).

## Error handling
- Expected failures (bad or partial input) are returned as values, not thrown.
  Reserve exceptions for programmer error and truly unexpected state.

## Testing
- Domain and parsers test with no DB and no network; each needs at least one edge-case test, not just the happy path.
- Parser tests prove unknown/unexpected input is preserved, never silently dropped.

## Logging
- Never log secrets, tokens, or raw passenger/AIR payloads. Log identifiers, not contents.

## Architecture
- Money is composite (amount + currency) and never float. → see docs/deviza_logika.
- Secrets never live in code — config/env only.
- Dependency direction and I/O boundaries are enforced at write time — see CLAUDE.md. Flag only clear violations that slipped through.

## Don't flag in review
- Formatting/lint (tool's job). Missing tests on private helpers.
  Style already satisfied by the linter. Pre-existing code outside the diff.