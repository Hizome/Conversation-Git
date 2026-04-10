# Feature Delivery Workflow

## Objective

Ship a feature through a repeatable AI-assisted workflow.

## Roles

- Planner
- Implementer
- Reviewer

## Steps

1. Create a task spec
2. Gather code context
3. Produce an implementation plan
4. Implement the smallest correct change
5. Run verification
6. Review findings and risks
7. Summarize outcome

## Required Artifacts

- `doc/specs/task-spec-template.md` based spec
- code diff
- verification notes
- review summary

## Approval Gates

- Before destructive changes
- Before schema or security-sensitive changes
- Before release or merge
