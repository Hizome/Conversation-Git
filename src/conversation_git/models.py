from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class SessionState:
    repo_root: str
    active_line: str = "mainline"
    active_node: str | None = None
    frontend: str | None = None
    conversation_id: str | None = None
    current_message_ref: str | None = None
    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class LineRecord:
    name: str
    git_branch: str
    head_node: str | None = None
    base_node: str | None = None
    created_at: str = field(default_factory=utc_now)
    updated_at: str = field(default_factory=utc_now)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class NodeRecord:
    name: str
    kind: str
    line: str
    git_ref: str
    commit_sha: str
    parent_node: str | None = None
    message_ref: str | None = None
    note: str | None = None
    created_at: str = field(default_factory=utc_now)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class OperationRecord:
    kind: str
    status: str
    summary: str
    created_at: str = field(default_factory=utc_now)
    source: str | None = None
    target: str | None = None
    message_ref: str | None = None
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
