# Conversation-Git

`conversation-git` is a local execution core for conversation-driven software development.

It provides a Git-backed command layer for:

- named snapshots
- restore
- fork
- diff
- status
- log

Metadata is stored in:

```text
.conversation-git/
```

## Install

```bash
pip install -e .
```

## Example

```bash
conversation-git init /path/to/repo
conversation-git bind-session codex thread-123 --repo /path/to/repo
conversation-git set-message-ref turn-18 --repo /path/to/repo
conversation-git snapshot a1 --repo /path/to/repo
conversation-git status --repo /path/to/repo
conversation-git fork a1 exp1 --repo /path/to/repo
conversation-git log --repo /path/to/repo
```
