# Conversation-Git Command Design Workflow

## Objective

Design new `conversation-git` commands without breaking the project's core abstraction.

The main concern is not only whether a command can be implemented, but whether it fits the conversation-driven model.

## Design Principle

Commands should expose:

- user intent
- stable semantics
- recoverable state transitions

Commands should not expose raw Git complexity unless necessary.

## Stage 1: Define The User Intent

Start by writing the user intent in one sentence.

Examples:

- "I want to save the current implementation as `a1`."
- "I want to go back to `a1`."
- "I want to try another path starting from `a1`."
- "I want to compare `a1` and `a2`."

If the command cannot be described simply in user terms, it is probably too low-level.

## Stage 2: Define The Stable Semantics

For each new command, define:

- what object it acts on
- what state it changes
- whether it is reversible
- whether it can fail safely

Use this structure:

```text
Command:
Acts on:
Changes:
Reversible:
Safety requirements:
```

## Stage 3: Define Input Grammar

Decide the command grammar early.

Example:

```text
conversation-git snapshot <name>
conversation-git restore <name>
conversation-git fork <source> to <line>
```

Do not let implementation details shape the visible grammar after the fact.

## Stage 4: Define Backing State Mapping

Every command must map to:

- metadata mutation
- Git-backed mutation or lookup

If either mapping is unclear, the command is not ready.

## Stage 5: Define Failure Behavior

Write the failure modes before coding.

Examples:

- duplicate node name
- unknown node
- dirty working tree on restore
- merge conflict
- invalid line target

And define:

- exact error condition
- whether state should remain unchanged
- what the user should be told

## Stage 6: Define Output Shape

Each command should return structured results.

Minimum output:

- operation name
- success or failure
- short summary
- updated active state if relevant
- warnings if relevant

This matters because AI frontends need stable output to explain the operation back to the user.

## Review Checklist

Before a new command is accepted, ask:

- does it match user intent
- does it fit the node and line model
- does it preserve safety
- does it avoid unnecessary Git leakage
- can it be verified in a temporary repo

## Done Criteria

A command design is ready only when:

- user intent is clear
- grammar is defined
- state mapping is explicit
- failure behavior is explicit
- output shape is explicit
