# Conversation-Git Architecture

## Purpose

`conversation-git` is a local state execution system for conversation-driven software development.

It applies Git-like ideas such as:

- snapshot
- restore
- branch
- fork
- merge
- diff

to coding workflows that are controlled from a single AI conversation.

The key design goal is:

**let the user control code-state versioning from natural language inside a chat, while mapping those operations to real local repository state.**

## Core Idea

The system should not depend on one AI frontend such as Codex or Claude.

Instead, it should be built as a local execution core that can be driven by multiple conversation interfaces.

That means:

- Codex can use it
- Claude can use it
- other agent frontends can use it
- the execution model remains the same

## Architectural Principle

The most important design rule is:

**the frontend conversation is the control surface, but the source of truth for code state is local execution plus Git-backed state.**

This avoids two failure modes:

- relying only on chat history without real recoverable code state
- exposing raw Git directly and losing the conversation-driven model

## Three-Layer Model

The architecture should be split into three layers.

### 1. Conversation Frontend Layer

This layer is the user-facing conversational environment.

Examples:

- Codex
- Claude
- a future IDE chat assistant
- a terminal chat shell

Responsibilities:

- accept natural language commands
- detect `conversation-git` intents
- present status and timeline information
- ask for confirmation on dangerous operations

This layer should not be the source of truth for version state.

### 2. Local Execution Core

This is the actual system.

Responsibilities:

- parse structured commands
- validate requested operations
- manage node and line metadata
- execute Git-backed state operations
- update local state records
- return structured results

This layer is platform-agnostic and should work no matter which conversation frontend triggered it.

### 3. Repository State Layer

This is the real backing state.

It includes:

- the Git repository
- optional Git worktrees
- commits or snapshot references
- local metadata files

This layer is the final source of truth for what code state can actually be restored.

## Why A Local Execution Core Is Required

Prompt-only systems are not enough for this problem.

If the system only remembers:

- user messages
- assistant messages
- logical node names

then it still cannot reliably:

- restore code
- recover exact file state
- compare implementation paths
- merge branch lines

So the architecture must include a local execution core that operates on real repository state.

## Recommended Backing Strategy

The local execution core should use:

- Git as the low-level state engine
- local metadata for conversation-aware graph structure

This gives the system both:

- strong recoverability
- flexible conversation semantics

## State Model

The execution core should manage these main concepts.

### Session

A session represents the active conversation-controlled development context.

Suggested fields:

- `session_id`
- `repo_root`
- `active_line`
- `active_node`
- `created_at`

### Node

A node is a named checkpoint in the conversation-driven development graph.

Examples:

- `a1`
- `a2`
- `exp-login-start`

Suggested fields:

- `node_id`
- `name`
- `type`
- `line`
- `parent_node`
- `git_ref`
- `commit_sha`
- `message_ref`
- `note`
- `created_at`

### Line

A line is a development path similar to a branch in user semantics.

Suggested fields:

- `line_id`
- `name`
- `head_node`
- `base_node`
- `git_branch`
- `worktree_path`

### Operation Log

An operation log records actions performed by the system.

Suggested fields:

- `op_id`
- `kind`
- `source`
- `target`
- `message_ref`
- `status`
- `timestamp`

## Node Graph Model

The system should be modeled as a graph, not as a simple linear list.

That is because users may:

- save checkpoints
- restore to old states
- fork new lines from old nodes
- merge divergent lines

So the correct abstraction is:

- line heads
- parent relationships
- forks
- merges

not just "current branch plus a few labels."

## Mapping Conversation To State

A conversation turn should not directly become a Git branch or commit.

Instead, the mapping should be:

- conversation turn
- optional named operation
- node checkpoint
- underlying Git-backed state

This is the critical translation layer.

For example:

- user says `snapshot a1`
- frontend recognizes command
- execution core creates a node named `a1`
- underlying Git state is captured
- metadata links `a1` to the turn that created it

## Snapshot Strategy

The system should prefer recoverable snapshot mechanisms.

Recommended order:

1. commit-like internal snapshot
2. ghost-commit-like snapshot
3. explicit hidden ref

Pure in-memory state or plain text logs are not enough.

## Worktree Strategy

The architecture should support Git worktrees, even if the first version does not require them.

Why:

- they isolate parallel lines
- they reduce branch contamination
- they make forked exploration safer

Recommended path:

- MVP may start with one working tree
- later versions should support one line to one worktree mapping

## Frontend Adapters

The execution core should be wrapped by adapter layers for each assistant frontend.

Examples:

- Codex adapter
- Claude adapter
- CLI adapter

Each adapter is responsible for:

- translating natural language or slash-style commands
- formatting results for the frontend
- preserving the user's single-conversation experience

The adapter should not own state transitions.

## Metadata Storage

For early versions, local JSON storage is sufficient.

Recommended directory:

```text
.conversation-git/
  session.json
  nodes.json
  lines.json
  ops.json
```

Advantages:

- easy to debug
- easy to inspect manually
- easy for AI agents to read and write
- no database dependency in MVP

Later, this can migrate to SQLite if needed.

## Safety Model

The execution core must protect users from destructive state changes.

Required rules:

- never overwrite uncommitted work silently
- require confirmation before destructive restore
- validate node existence before restore or fork
- prevent duplicate node names
- record all state-changing operations

## Why This Is Better Than A Codex-Only Design

A Codex-only design would tie the project to one frontend.

A local execution core design:

- avoids lock-in
- allows Claude support
- supports future editors or local shells
- keeps the important logic testable outside a chat UI

## Bottom Line

The correct architecture is:

- conversation frontend as control layer
- local execution core as system brain
- Git-backed repository state as recovery foundation

This makes `conversation-git` a general conversation-driven development state manager, not just a Codex-specific prompt trick.
