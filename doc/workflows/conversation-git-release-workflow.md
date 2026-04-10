# Conversation-Git Release Workflow

## Objective

Prepare a `conversation-git` change for release or milestone acceptance.

This workflow is meant for changes that alter the reliability or public behavior of the execution core.

## Scope

Use this workflow for:

- new commands
- changed command semantics
- metadata format changes
- snapshot strategy changes
- restore logic changes
- merge behavior changes
- worktree support

## Stage 1: Re-read Public Contract

Before release, re-read:

- `README.md`
- `doc/conversation-git-architecture.md`
- `doc/conversation-git-command-model.md`
- `doc/conversation-git-mvp.md`

Check whether the implementation still matches the documented contract.

## Stage 2: Run Core Verification

At minimum verify:

- init
- snapshot
- status
- log
- fork
- diff
- restore

If merge behavior changed, verify merge too.

Verification should use real temporary repositories.

## Stage 3: Verify Failure Paths

Release-level validation must include failure paths.

Examples:

- restoring with dirty worktree
- forking from unknown node
- duplicate snapshot names
- invalid line references
- Git command failures

The goal is to prove safe failure, not only successful behavior.

## Stage 4: Inspect Metadata Stability

Check `.conversation-git/` after operations.

Verify:

- no malformed JSON
- no missing required fields
- no impossible graph relationships
- no mismatch between active session state and actual repository state

## Stage 5: Review User-Facing Messages

Because this system is meant to be fronted by AI assistants, output quality matters.

Check:

- summaries are short and clear
- warnings are explicit
- errors are actionable
- state reporting is consistent across commands

## Stage 6: Update Docs And Examples

Before release, update:

- `README.md`
- related `doc/` files
- command examples if behavior changed

## Stage 7: Record Residual Risks

Every release candidate should state:

- what is verified
- what remains unsupported
- what edge cases are still risky

This is especially important while the project is still in early versions.

## Done Criteria

A change is ready for release when:

- core commands behave correctly
- failure paths are safe
- metadata remains stable
- docs reflect reality
- residual risks are written down
