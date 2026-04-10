# Conversation-Git Feature Workflow

## Objective

Ship a `conversation-git` feature through a repeatable workflow that protects:

- repository state correctness
- metadata consistency
- restore safety
- command semantics

This workflow is specific to `conversation-git`, not a generic coding workflow.

## Core Principle

Every feature must be validated across three layers:

1. command semantics
2. metadata state transitions
3. real Git-backed repository behavior

If a change only looks correct in one layer, it is incomplete.

## Required Inputs

Before implementation starts, gather:

- the feature goal
- the command surface being changed
- affected state objects
- affected Git operations
- failure and rollback expectations

## Stage 1: Write Or Update The Spec

Create or update a feature spec before changing code.

Minimum spec contents:

- goal
- non-goals
- command changes
- state model impact
- Git impact
- safety constraints
- acceptance criteria

Recommended location:

- `doc/specs/`

Examples of spec-worthy work:

- adding worktree support
- changing snapshot semantics
- adding merge behavior
- changing restore safety rules

## Stage 2: Map The State Transition

Before implementation, explicitly define:

- what command is entered
- what metadata changes
- what Git command or state change occurs
- what the success output looks like
- what happens on failure

Use this shape:

```text
input command
-> parsed operation
-> metadata validation
-> git execution
-> metadata write
-> structured result
```

This prevents command behavior from drifting away from state behavior.

## Stage 3: Implement The Smallest Vertical Slice

Do not implement a feature as isolated helper code first.

Instead, implement the smallest complete vertical slice:

1. CLI or command entry
2. core execution logic
3. metadata update
4. Git interaction
5. structured output

Good examples:

- add `snapshot --note`
- add `restore --force`
- add `fork` line metadata support

Bad examples:

- add many low-level helpers without a command path
- change Git behavior without updating metadata rules

## Stage 4: Verify Repository Behavior

Every state-changing feature must be tested against a real temporary Git repository.

Minimum checks:

- repository initializes successfully
- command produces expected Git state
- command produces expected metadata state
- command handles failure clearly

Typical checks by feature type:

- `snapshot`: commit or ref captured correctly
- `restore`: working tree changes match requested node
- `fork`: branch or line created from correct node
- `merge`: merge result and conflict path are explicit

## Stage 5: Verify Metadata Integrity

After running the command, inspect `.conversation-git/`.

Validate:

- `session.json` is current
- `nodes.json` reflects the new node graph
- `lines.json` reflects line head movement
- `ops.json` records the action

No feature is complete unless metadata and Git state agree.

## Stage 6: Verify Safety Rules

Safety behavior is a first-class requirement.

Every feature touching state transitions must answer:

- what happens with uncommitted changes
- what happens if the target node is missing
- what happens if a line name already exists
- what happens if Git execution fails midway

At minimum, verify:

- the command fails loudly
- no silent destructive action occurs
- metadata is not partially corrupted on failure

## Stage 7: Review Through The User Model

Review should not only inspect code.

Review the feature through the user's mental model:

- does the command name still make sense
- does the result match the conversation-driven abstraction
- does the user need to know raw Git details here
- is the output clear enough for an AI frontend to relay

This project should expose node and line semantics first, and Git details second.

## Stage 8: Update Project Docs

Every shipped feature must update whichever docs changed:

- architecture
- command model
- MVP scope
- README examples
- workflow docs

At minimum, update:

- `README.md`
- one or more files under `doc/`

## Required Artifacts

Each completed feature should leave behind:

- a spec or spec update
- code diff
- verification evidence
- updated docs
- explicit note of residual risks

## Approval Gates

Require extra review before:

- changing snapshot backing strategy
- changing restore semantics
- introducing destructive commands
- changing metadata file layout
- introducing worktree management

## Done Criteria

A `conversation-git` feature is done only when:

- command behavior is implemented
- metadata transitions are correct
- Git state transitions are correct
- safety constraints are verified
- docs are updated
