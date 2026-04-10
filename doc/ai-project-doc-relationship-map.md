# AI Project Documentation Relationship Map

## Core Flow

```text
PRD / Use Cases
        |
        v
      Spec  <------------------- ADR
        |                         |
        v                         |
   Design Doc --------------------
        |
        v
  Architecture / Lifecycle
        |
        +--------------------+
        |                    |
        v                    v
   RAG / Memory         Skills / Tools / Workflow
        |                    |
        v                    v
     Context  -----------> Hooks / Policy / Guardrails
        |                    |
        +----------+---------+
                   |
                   v
                 Runtime
                   |
                   v
     Eval / Benchmark / Observability
                   |
                   v
     Runbook / Incident / Postmortem
```

## Relationship Summary

- `PRD` explains why the system or feature should exist.
- `Use Cases` turn product goals into concrete scenarios.
- `Spec` defines what must happen and what counts as done.
- `ADR` records why important architectural decisions were made.
- `Design Doc` explains how the implementation will satisfy the spec.
- `Architecture` and `Lifecycle` documents explain how the whole system operates.
- `RAG` and `Memory` documents define where knowledge and continuity come from.
- `Skills`, `Tools`, and `Workflow` documents define how the agent performs work.
- `Hooks`, `Policy`, and `Guardrails` constrain runtime behavior.
- `Eval`, `Benchmark`, and `Observability` documents measure whether the system works.
- `Runbook`, `Incident`, and `Postmortem` documents support operating and improving the system over time.

## Practical Reading Order

For a new contributor:

1. `README`
2. `PRD` or `Spec`
3. `Design Doc`
4. `Architecture`
5. `RAG` and `Memory`
6. `Skills`, `Tools`, `Workflow`
7. `Policy`, `Hooks`, `Guardrails`
8. `Eval`
9. `Runbook`

For an implementation task:

1. `Spec`
2. `ADR`
3. `Design Doc`
4. `Tool` or `API` contract docs
5. `Policy` and `Guardrails`
6. `Eval`

For an operations issue:

1. `Runbook`
2. `Observability`
3. `Incident`
4. `Postmortem`

## Rule Of Thumb

- If the question is about intent, start with `PRD`.
- If the question is about scope or acceptance, start with `Spec`.
- If the question is about implementation, start with `Design Doc`.
- If the question is about behavior at runtime, start with `Workflow`, `Hooks`, and `Policy`.
- If the question is about model knowledge, start with `RAG` and `Memory`.
- If the question is about quality, start with `Eval`.
- If the question is about production response, start with `Runbook`.
