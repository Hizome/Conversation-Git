# CLAUDE.md Template

## Purpose

Use this template to create a project-level `CLAUDE.md` file that gives coding agents stable repo context, execution rules, and safety constraints.

## Recommended Structure

```md
# Project Context

## Project Overview
- What this repository does
- Which users or systems it serves
- What is currently in scope

## Stack
- Primary languages
- Frameworks and major libraries
- Runtime and infrastructure assumptions

## Architecture
- Main modules and responsibilities
- Important data flow boundaries
- Where shared abstractions live

## Working Agreements
- Prefer existing patterns before adding new abstractions
- Keep changes scoped to the task
- Do not refactor unrelated code opportunistically
- Explain tradeoffs when changing established patterns

## Code Style
- Export style
- Error handling conventions
- Testing conventions
- Naming expectations

## Commands
- `test`: project-wide test command
- `lint`: lint command
- `typecheck`: typecheck command
- `build`: build command
- `dev`: local run command if relevant

## File And Module Rules
- Paths that are safe to edit
- Paths that require extra care
- Generated files that should not be edited manually
- Migration or schema files that require approval

## Verification Expectations
- Run focused tests after local changes
- Run lint or typecheck when touching shared modules
- Summarize what was verified and what was not

## Safety Rules
- Ask before deleting files
- Ask before schema or migration changes
- Ask before changing secrets, auth, payments, or security logic
- Avoid broad renames unless explicitly requested

## Review Output
- Summarize the current behavior first
- Describe the implementation plan briefly
- Report changed files, verification, and remaining risks

## Examples
- Point to one or two canonical files or test cases
- Point to a preferred implementation pattern
```

## Practical Minimal Example

```md
# Project Context

## Project Overview
- Internal API service for order processing
- Main concerns are reliability, auditability, and backward compatibility

## Stack
- Node 22
- TypeScript with strict mode
- Express
- PostgreSQL

## Working Agreements
- Prefer existing service and repository patterns
- Keep changes scoped to the requested module
- Do not introduce new abstractions without clear need

## Code Style
- Use named exports
- Prefer explicit return types on exported functions
- Handle errors through the shared error helpers

## Commands
- `test`: npm test
- `lint`: npm run lint
- `typecheck`: npm run typecheck
- `build`: npm run build

## File And Module Rules
- Do not manually edit generated clients under `src/generated/`
- Ask before changing DB migrations

## Verification Expectations
- Run focused tests for behavior changes
- Run lint and typecheck when touching shared modules

## Safety Rules
- Ask before deleting files
- Ask before schema, auth, billing, or permission changes

## Review Output
- Summarize current behavior
- Explain the plan briefly
- Report verification and remaining risks
```

## Authoring Guidelines

- Keep the file short enough to read on every task
- Prefer durable rules over one-off notes
- Document repository facts, not wishes
- Remove stale instructions when the codebase changes
- Link to canonical examples when possible

## What Belongs In `CLAUDE.md`

- repo purpose
- stack facts
- commands
- architecture boundaries
- style rules
- safety and approval gates
- verification expectations
- preferred examples

## What Does Not Belong In `CLAUDE.md`

- long product specs for one temporary task
- private secrets or tokens
- unstable notes that change daily
- duplicated documentation better stored elsewhere

## Maintenance Rule

Update `CLAUDE.md` when one of these changes:

- the standard commands change
- a new architectural rule becomes stable
- a repeated review comment keeps appearing
- a risky area needs an explicit approval rule
- the team agrees on a new preferred implementation pattern
