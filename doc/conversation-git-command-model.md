# Conversation-Git Command Model

## Purpose

This document defines the command model for `conversation-git`.

The goal is to let users control versioned development state from a single AI conversation using simple, stable, chat-friendly commands.

## Design Principle

The command model should feel:

- conversational at the frontend
- structured at the execution layer

That means the user may say:

- `help me run conversation-git snapshot a1`
- `conversation-git restore a1`
- `conversation-git fork a1 to exp1`

But internally the system should parse these into clear operations with validated arguments.

## Command Categories

The first command model should support these categories:

- snapshot commands
- restore commands
- branch and fork commands
- inspection commands
- merge commands

## Core Commands

### `snapshot <name>`

Purpose:

- create a named checkpoint of the current code state

Examples:

- `conversation-git snapshot a1`
- `conversation-git snapshot a2 note="before refactor"`

Behavior:

- validate the node name
- capture current recoverable repository state
- create a node record
- update the active line head

### `restore <name>`

Purpose:

- restore the working state to a previously saved node

Examples:

- `conversation-git restore a1`

Behavior:

- validate that the node exists
- verify that restore is safe
- restore code state to the node
- update active node metadata

### `fork <source> to <line>`

Purpose:

- create a new development line from a named node

Examples:

- `conversation-git fork a1 to exp1`

Behavior:

- validate source node
- create new line metadata
- create backing Git branch
- optionally create a new worktree
- set the new line head to the source node

### `merge <source_line> into <target_line>`

Purpose:

- merge one development line into another

Examples:

- `conversation-git merge exp1 into mainline`

Behavior:

- validate both lines
- run merge operation at backing Git layer
- record merge result
- create a merge node if successful

### `diff <left> <right>`

Purpose:

- compare two nodes or two lines

Examples:

- `conversation-git diff a1 a2`
- `conversation-git diff exp1 mainline`

Behavior:

- resolve both references
- compute code difference
- present summary and optionally raw diff

### `status`

Purpose:

- show current session state

Suggested output:

- repo root
- active line
- active node
- dirty or clean working tree
- latest known operation

### `log`

Purpose:

- show the node and line history

Suggested output:

- lines
- nodes
- parent relationships
- forks
- merges
- current head markers

## Reference Types

Commands may refer to two main kinds of objects:

- node names
- line names

The system should keep them distinct.

Examples:

- `a1` is usually a node
- `mainline` is usually a line

If ambiguity exists, the execution core should reject the command and ask for clarification.

## Naming Rules

Suggested node rules:

- must be unique
- must be short and human-readable
- should allow names like `a1`, `a2`, `exp-start`, `before-auth-refactor`

Suggested line rules:

- must be unique
- should represent a path of development

Avoid automatic opaque names in user-facing output when possible.

## Message References

Each state-changing command should optionally store a `message_ref`.

This is not the primary backing state, but it is useful for:

- showing which conversation turn created a node
- reconstructing user intent
- building future timeline UIs

## Command Parsing Rules

The command parser should support:

- exact command form
- lightly conversational wrappers

Examples that should resolve to the same structured operation:

- `conversation-git snapshot a1`
- `help me run conversation-git snapshot a1`
- `please create a conversation-git snapshot named a1`

The execution layer should not depend on natural language itself. The adapter should normalize user language into a structured command first.

## Output Model

Every command should return structured output.

Suggested response fields:

- `ok`
- `operation`
- `summary`
- `warnings`
- `state`

Example:

```json
{
  "ok": true,
  "operation": "snapshot",
  "summary": "Created snapshot a1 on line mainline.",
  "warnings": [],
  "state": {
    "active_line": "mainline",
    "active_node": "a1"
  }
}
```

## Safety Requirements By Command

### Snapshot

- may require clean or safely capturable state
- must reject duplicate names

### Restore

- must detect uncommitted changes
- should require confirmation if the operation would discard current work

### Fork

- must not overwrite existing lines
- must validate source node existence

### Merge

- must surface merge conflicts clearly
- must not silently resolve conflicts

## Recommended User Semantics

The command model should present a simple mental model:

- `snapshot` saves a point
- `restore` returns to a point
- `fork` starts a new path from a point
- `merge` combines paths
- `diff` compares paths or points
- `status` shows where you are
- `log` shows how you got here

This keeps the user focused on development intent instead of raw Git mechanics.

## Bottom Line

The command model should be:

- simple enough for chat
- strict enough for safe execution
- independent from any single AI frontend

That combination is what makes `conversation-git` practical.
