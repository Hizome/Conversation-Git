# Conversation-Git MVP

## Goal

The MVP should prove that conversation-driven code state management is real and usable.

It should not attempt to solve every Git or workflow problem in the first version.

The main goal is:

**allow a user to create named checkpoints, restore them, fork new lines, inspect history, and compare states from within a single AI conversation.**

## MVP Principles

The MVP should be:

- local-first
- frontend-agnostic
- Git-backed
- safe by default
- easy to inspect and debug

## What The MVP Must Include

### 1. Local Execution Core

The MVP must include a local execution core, not just prompt rules.

This core should:

- receive structured commands
- execute backing Git operations
- update local metadata

### 2. Local Metadata Directory

The MVP should use a local metadata directory such as:

```text
.conversation-git/
```

Suggested files:

- `session.json`
- `nodes.json`
- `lines.json`
- `ops.json`

### 3. Named Snapshots

The MVP must support:

- `snapshot <name>`

This is the foundation of the entire system.

Without named recoverable checkpoints, the rest of the model is weak.

### 4. Restore

The MVP must support:

- `restore <name>`

This is the main proof that the system controls real code state rather than only logical labels.

### 5. Fork

The MVP must support:

- `fork <source> to <line>`

This proves that conversation-controlled branching is possible.

### 6. Status

The MVP must support:

- `status`

The user always needs to know:

- current line
- current node
- whether the tree is dirty

### 7. Log

The MVP must support:

- `log`

This proves that the system is maintaining a meaningful graph of development state.

### 8. Diff

The MVP must support:

- `diff <left> <right>`

This makes checkpoints and forks actually useful.

## What The MVP May Include

These are useful but optional for the first version:

- note fields on snapshots
- message references
- basic merge support
- command aliases

## What The MVP Should Not Include

To keep the first version tractable, do not require:

- deep frontend integration with Codex internals
- deep frontend integration with Claude internals
- multi-user synchronization
- remote storage
- full visual graph UI
- automatic snapshotting on every turn
- advanced worktree orchestration
- automatic merge conflict resolution

These can come later.

## Recommended Backing Implementation

For the MVP, use:

- Git-backed snapshot state
- one working tree
- one repository-local metadata directory

This is enough to prove the model.

## Worktree Scope In MVP

Worktrees are valuable, but they should not be required for the first version.

Recommendation:

- support one active working tree in MVP
- design metadata so future worktree support can be added later

This avoids unnecessary operational complexity in the first implementation.

## Safety Rules For MVP

The MVP must enforce these rules:

- no silent destructive restore
- no duplicate node names
- no forking from missing nodes
- no hidden merge resolution
- no state-changing operation without metadata update

If a restore would discard uncommitted changes, the system should:

- refuse by default
- require explicit confirmation or force mode

## Suggested MVP Operation Flow

### Snapshot Flow

1. Validate node name.
2. Verify current repository state can be captured.
3. Create backing snapshot reference.
4. Write node metadata.
5. Update active session state.
6. Append operation log.

### Restore Flow

1. Resolve node.
2. Check working tree safety.
3. Restore repository state.
4. Update active node.
5. Append operation log.

### Fork Flow

1. Resolve source node.
2. Create new line metadata.
3. Create backing Git branch.
4. Move active line if requested.
5. Append operation log.

## Suggested CLI Shape For MVP

Even if frontends are conversational, the MVP should expose a simple local command interface.

Examples:

- `conversation-git snapshot a1`
- `conversation-git restore a1`
- `conversation-git fork a1 exp1`
- `conversation-git status`
- `conversation-git log`
- `conversation-git diff a1 a2`

This makes the execution core testable and reusable.

## Success Criteria

The MVP is successful if a user can:

1. start in a repo
2. create `a1`
3. make more changes
4. create `a2`
5. restore to `a1`
6. fork `a1` into `exp1`
7. inspect status and log
8. compare `a1` and `a2`

If those actions work reliably, then the system has proven the core idea.

## Bottom Line

The MVP should not aim to be a full replacement for Git workflows or IDE state management.

It should aim to prove one thing well:

**that a single AI conversation can safely drive named, restorable, branchable code states through a local execution core.**
