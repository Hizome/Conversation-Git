# Vibe Coding Workflow

## Objective

Explain the current practical workflow behind `vibe coding` and turn it into a repeatable engineering method instead of a loose prompting style.

## What "Vibe Coding" Means Now

`Vibe coding` started as "describe what you want and let the model generate code."

That is not the mature version anymore.

The current workflow is closer to:

1. human defines direction and constraints
2. agent reads the right context
3. agent performs a small scoped task
4. tools and hooks enforce correctness
5. human reviews the diff and product behavior
6. successful patterns get written back into project memory

In short, modern vibe coding is not "AI writes the app alone." It is "AI accelerates delivery inside a controlled loop."

## Core Principle

The key shift is from `prompting for code` to `running an execution loop`.

The loop usually looks like this:

```text
Goal -> Spec -> Context -> Plan -> Implement -> Verify -> Review -> Capture learning
```

If one step is weak, the whole workflow becomes unstable:

- weak spec leads to wrong output
- weak context leads to plausible nonsense
- weak verification leads to hidden regressions
- weak review leads to unsafe merges
- weak memory leads to repeated instruction overhead

## Workflow Overview

## Stage 1: Define the Blueprint

Before asking the agent to write code, define what the task actually is.

Minimum useful blueprint:

- objective
- user-facing outcome
- non-goals
- relevant files or modules
- technical constraints
- acceptance criteria

Example:

```text
Goal: add retry logic to payment sync jobs
Scope: worker only, no schema changes
Constraints: keep current queue interface, TypeScript strict mode
Acceptance: retries on transient 5xx errors, no retry on 4xx, tests updated
```

Why this matters:

- AI is good at execution, weak at choosing boundaries by itself
- most bad output starts from an underspecified task, not a bad model

## Stage 2: Load the Right Context

The agent should not see "the whole repo" by default. It should see the smallest useful slice.

Good context usually includes:

- the files being changed
- adjacent interfaces and tests
- project conventions
- architectural constraints
- examples of similar code already in the codebase

This is where project memory files matter:

- `CLAUDE.md`
- Cursor rules
- repo-specific instructions
- command shortcuts
- allowed and disallowed patterns

The goal is to stop repeating the same guidance in every chat.

Typical things to store in project memory:

- language and framework versions
- naming conventions
- test commands
- lint and format commands
- error handling rules
- API conventions
- directories that should not be touched casually

## Stage 3: Scope Work Into Small Closed Loops

This is the biggest practical difference between weak and strong vibe coding.

Do not ask for:

- "build the whole feature"
- "refactor the entire app"
- "rewrite this system"

Prefer a small closed loop:

1. inspect current implementation
2. propose a short plan
3. edit one coherent slice
4. run verification
5. review the diff

Good task sizes:

- add one endpoint
- refactor one module
- fix one failing behavior
- add one integration test path
- migrate one internal abstraction layer

Bad task sizes:

- rebuild auth
- redesign data layer and UI together
- convert entire codebase in one pass

Small loops work because they make failure visible early.

## Stage 4: Ask the Agent to Execute, Not Just Generate

Modern vibe coding prompts should read like a work order, not a one-shot generation request.

A strong execution prompt usually asks the agent to:

1. read specific files first
2. summarize current behavior
3. produce a brief plan
4. implement the change
5. run tests, lint, or build
6. explain the diff, risks, and anything uncertain

Example prompt structure:

```text
Read the current worker and related tests first.
Summarize how retries work today.
Then implement retry behavior for transient 5xx upstream failures only.
Do not change public interfaces unless necessary.
Run the relevant tests.
Finally, explain the diff and any remaining risks.
```

This works better than "write the code for X" because it forces the model into an engineering sequence.

## Stage 5: Use Mechanisms, Not Repeated Reminders

Prompt text is fragile. Mechanisms are durable.

If something must happen every time, move it out of the prompt and into the system.

Typical mechanisms:

- hooks that run formatters or tests
- permissions that block dangerous actions
- rules that encode style and architecture constraints
- templates for specs and review
- subagents for bounded side tasks

Examples:

- always run `npm test -- worker` after editing worker files
- block edits to generated files unless explicitly requested
- require explicit approval before schema changes
- attach backend rules only when editing `api/` files

This is how vibe coding becomes a workflow instead of a chat habit.

## Stage 6: Verify Aggressively

Do not treat generated code as correct just because it looks polished.

Verification should happen inside the loop, not after merge.

Typical verification layers:

- unit tests
- integration tests
- lint
- typecheck
- build
- manual product checks for important UX paths

Verification questions:

- did behavior change exactly where expected
- did interfaces remain compatible
- are edge cases covered
- is failure handling explicit
- did the test suite actually exercise the new branch

The practical rule is simple:

- if the agent made a change, the agent should also prove that the change behaves correctly

## Stage 7: Human Review Becomes More Important, Not Less

In AI-assisted coding, review is not optional cleanup work. It is a primary control point.

Human review should focus on:

- wrong assumptions
- missing edge cases
- architecture drift
- security issues
- data model mistakes
- test gaps
- silent behavior changes

The best mental model is:

- AI is fast at producing diffs
- humans are still better at judging whether the diff should exist

This means the standard output of a good vibe coding loop is not only code. It is:

- a diff
- verification evidence
- a short risk summary

## Stage 8: Write Back What Worked

After a successful loop, store the learning so the next task starts stronger.

Good things to write back:

- a new rule
- an updated `CLAUDE.md`
- a reusable task template
- a hook
- a checklist
- a new example test pattern

This is where compounding gains come from.

Without this step, every task starts from scratch.

With this step, the system becomes more opinionated and less error-prone over time.

## Practical Operating Model

## Human Responsibilities

- define goals and constraints
- choose task boundaries
- approve risky actions
- review behavior and diff quality
- decide what becomes durable project memory

## Agent Responsibilities

- gather local code context
- summarize current behavior
- implement scoped changes
- run verification commands
- report risks and uncertainty clearly

## Tooling Responsibilities

- enforce rules consistently
- run repeatable checks
- block unsafe actions
- reduce prompt repetition

## Recommended Single-Task Loop

This is a practical default workflow for an individual developer.

1. Write a 5 to 10 line spec
2. Point the agent at the relevant files
3. Ask for a short plan before edits
4. Let the agent implement one coherent change
5. Require tests or equivalent verification
6. Review the diff manually
7. Capture any repeated instruction into docs, rules, or hooks

## Recommended Prompt Template

```text
Task
Implement [specific change].

Context
Read these files first:
- [path A]
- [path B]
- [test path]

Constraints
- do not change public interfaces unless necessary
- follow existing project patterns
- keep the change scoped to [module/area]

Execution
1. summarize current behavior
2. propose a short plan
3. implement the change
4. run relevant verification
5. summarize the diff and remaining risks
```

## Recommended Project Memory Template

This is the kind of content that belongs in `CLAUDE.md` or an equivalent rules file.

```text
# Project Context

## Stack
- Node 22
- TypeScript strict mode
- PostgreSQL

## Commands
- test: npm test
- lint: npm run lint
- typecheck: npm run typecheck

## Rules
- use named exports
- do not edit generated files
- prefer existing service patterns before introducing abstractions
- add or update tests for behavior changes

## Safety
- ask before schema changes
- ask before deleting files
- avoid touching unrelated modules in the same task
```

## Common Failure Modes

These are the most common reasons vibe coding breaks down.

### 1. Overscoped requests

Symptom:

- the agent changes too many files
- the design drifts mid-task
- the result is hard to review

Fix:

- split the task into smaller closed loops

### 2. Missing repository context

Symptom:

- code compiles but does not fit local patterns
- duplicate abstractions appear
- tests are written in the wrong style

Fix:

- include nearby examples and project conventions

### 3. Prompt-only control

Symptom:

- you repeat the same instructions every session
- the agent sometimes forgets them

Fix:

- move durable rules into memory files, hooks, or automation

### 4. Weak verification

Symptom:

- polished code hides regressions
- changes look reasonable but fail in real usage

Fix:

- require tests, typecheck, lint, and targeted manual checks

### 5. No write-back loop

Symptom:

- the workflow never gets easier
- every task repeats the same setup conversation

Fix:

- record successful patterns immediately

## Personal Workflow vs Team Workflow

## Personal Workflow

Best when:

- one developer owns the repo
- speed matters more than process overhead

Recommended setup:

- one project memory file
- one reusable task prompt
- lightweight review of every diff
- basic automated checks

## Team Workflow

Best when:

- multiple developers share standards
- code review quality matters more than raw generation speed

Recommended setup:

- shared project rules
- scoped automation and hooks
- explicit approval gates
- documented review checklist
- standard spec template for AI tasks

## Practical Rule of Thumb

Use AI for:

- boilerplate reduction
- local refactors
- test expansion
- migration assistance
- summarizing unfamiliar code
- implementing well-scoped changes

Do not delegate blindly for:

- architecture decisions without review
- security-sensitive logic without verification
- broad refactors without clear boundaries
- multi-system changes without a written spec

## Final Model

The mature form of vibe coding is:

```text
Human judgment + Agent execution + Tooling enforcement + Review discipline
```

If any one of those is missing, the workflow becomes unreliable.

If all four are present, vibe coding becomes a serious delivery method rather than a novelty.
