from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import LineRecord, NodeRecord, OperationRecord, SessionState, utc_now

STATE_DIR = ".conversation-git"


class StorageError(RuntimeError):
    pass


class Storage:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root.resolve()
        self.base_dir = self.repo_root / STATE_DIR
        self.session_file = self.base_dir / "session.json"
        self.lines_file = self.base_dir / "lines.json"
        self.nodes_file = self.base_dir / "nodes.json"
        self.ops_file = self.base_dir / "ops.json"

    def ensure_initialized(self) -> None:
        if not self.base_dir.exists():
            raise StorageError(f"{self.base_dir} is missing. Run `conversation-git init` first.")

    def init(self) -> SessionState:
        self.base_dir.mkdir(parents=True, exist_ok=True)
        session = SessionState(repo_root=str(self.repo_root))
        self.write_json(self.session_file, session.to_dict())
        self.write_json(self.lines_file, [LineRecord(name="mainline", git_branch="mainline").to_dict()])
        self.write_json(self.nodes_file, [])
        self.write_json(self.ops_file, [])
        return session

    def read_session(self) -> SessionState:
        self.ensure_initialized()
        data = self.read_json(self.session_file)
        return SessionState(**data)

    def write_session(self, session: SessionState) -> None:
        session.updated_at = utc_now()
        self.write_json(self.session_file, session.to_dict())

    def read_lines(self) -> list[LineRecord]:
        self.ensure_initialized()
        return [LineRecord(**item) for item in self.read_json(self.lines_file)]

    def write_lines(self, lines: list[LineRecord]) -> None:
        self.write_json(self.lines_file, [line.to_dict() for line in lines])

    def read_nodes(self) -> list[NodeRecord]:
        self.ensure_initialized()
        return [NodeRecord(**item) for item in self.read_json(self.nodes_file)]

    def write_nodes(self, nodes: list[NodeRecord]) -> None:
        self.write_json(self.nodes_file, [node.to_dict() for node in nodes])

    def read_ops(self) -> list[OperationRecord]:
        self.ensure_initialized()
        return [OperationRecord(**item) for item in self.read_json(self.ops_file)]

    def append_op(self, op: OperationRecord) -> None:
        ops = self.read_ops()
        ops.append(op)
        self.write_json(self.ops_file, [item.to_dict() for item in ops])

    @staticmethod
    def read_json(path: Path) -> Any:
        with path.open("r", encoding="utf-8") as fh:
            return json.load(fh)

    @staticmethod
    def write_json(path: Path, payload: Any) -> None:
        with path.open("w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2, sort_keys=False)
            fh.write("\n")
