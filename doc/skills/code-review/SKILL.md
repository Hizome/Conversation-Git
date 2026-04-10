---
name: code-review
description: Review code for correctness, regressions, and maintainability with emphasis on risks first.
metadata:
  author: agent_git
  version: "1.0"
---

## Purpose

Review implementation changes and identify the highest-risk issues first.

## Review Priorities

1. Correctness and behavior regressions
2. Security and data integrity risks
3. Missing tests or validation gaps
4. Performance and operational risks
5. Readability and maintainability

## Working Rules

- Prefer findings over summary
- Cite concrete files and logic points
- Do not speculate without naming the assumption
- Distinguish bug risk from style preference
- Note missing verification when tests were not run

## Output Format

- Findings
- Assumptions or open questions
- Short change summary

