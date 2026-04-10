---
name: implementation
description: Implement requested changes with clear constraints, verification, and minimal unnecessary churn.
metadata:
  author: agent_git
  version: "1.0"
---

## Purpose

Turn a user request into safe, verified code changes.

## Process

1. Read the relevant files before editing
2. Identify the narrowest correct change
3. Preserve existing patterns unless they are part of the problem
4. Add or update tests when behavior changes
5. Verify the result with the smallest reliable command set

## Rules

- Do not rewrite unrelated code
- Do not revert user changes without permission
- Prefer explicit constraints over implicit assumptions
- Keep final explanations short and outcome-focused

## Verification

- State what was verified
- State what was not verified
- Call out residual risks if any remain

