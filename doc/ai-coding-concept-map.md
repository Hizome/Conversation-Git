# AI Coding Concept Map

## Core Relationship

```text
Knowledge + Memory
        |
        v
     Context --------> Skills
        |                |
        v                v
       Spec --------> Workflow
        |                |
        v                v
    Guardrails -----> Hooks
        |                |
        v                v
    Evaluation ---> Observability
```

## Concept Roles

- `Skills`: teach the agent how to approach work
- `Context`: defines what the agent currently knows
- `Spec`: defines what the agent must produce
- `Workflow`: defines how work is split and sequenced
- `Hooks`: define where execution can be intercepted
- `Guardrails`: define what must not be violated
- `Memory`: stores learned project facts over time
- `Knowledge`: stores durable reference material
- `Evaluation`: measures output quality
- `Observability`: records what actually happened

## Practical Rule

- If the problem is about behavior, write a `skill`
- If the problem is about correctness, write a `spec`
- If the problem is about missing background, improve `context`
- If the problem is about execution safety, add `guardrails` or `hooks`
- If the problem repeats across tasks, store it in `memory` or `knowledge`

