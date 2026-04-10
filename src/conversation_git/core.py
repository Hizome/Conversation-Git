from __future__ import annotations

from pathlib import Path

from .git_backend import GitBackend
from .models import LineRecord, NodeRecord, OperationRecord
from .storage import Storage


class ConversationGit:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root.resolve()
        self.storage = Storage(self.repo_root)
        self.git = GitBackend(self.repo_root)

    def init(self) -> dict:
        self.git.ensure_repo()
        session = self.storage.init()
        branch = self.git.current_branch()
        lines = self.storage.read_lines()
        lines[0].git_branch = branch
        self.storage.write_lines(lines)
        self.storage.append_op(
            OperationRecord(kind="init", status="ok", summary=f"Initialized conversation-git in {self.repo_root}")
        )
        return {"ok": True, "operation": "init", "repo_root": session.repo_root}

    def status(self) -> dict:
        session = self.storage.read_session()
        return {
            "ok": True,
            "operation": "status",
            "state": {
                "repo_root": session.repo_root,
                "active_line": session.active_line,
                "active_node": session.active_node,
                "frontend": session.frontend,
                "conversation_id": session.conversation_id,
                "current_message_ref": session.current_message_ref,
                "git_branch": self.git.current_branch(),
                "head_commit": self.git.head_commit(),
                "dirty": self.git.is_dirty(),
            },
        }

    def bind_session(self, frontend: str, conversation_id: str) -> dict:
        session = self.storage.read_session()
        session.frontend = frontend
        session.conversation_id = conversation_id
        self.storage.write_session(session)
        summary = f"Bound session to {frontend} conversation {conversation_id}."
        self.storage.append_op(
            OperationRecord(kind="bind-session", status="ok", summary=summary, target=conversation_id)
        )
        return {
            "ok": True,
            "operation": "bind-session",
            "summary": summary,
            "state": {
                "frontend": session.frontend,
                "conversation_id": session.conversation_id,
                "current_message_ref": session.current_message_ref,
            },
        }

    def set_message_ref(self, message_ref: str) -> dict:
        session = self.storage.read_session()
        session.current_message_ref = message_ref
        self.storage.write_session(session)
        summary = f"Set current message reference to {message_ref}."
        self.storage.append_op(
            OperationRecord(kind="set-message-ref", status="ok", summary=summary, target=message_ref)
        )
        return {
            "ok": True,
            "operation": "set-message-ref",
            "summary": summary,
            "state": {
                "frontend": session.frontend,
                "conversation_id": session.conversation_id,
                "current_message_ref": session.current_message_ref,
            },
        }

    def snapshot(self, name: str, note: str | None = None, message_ref: str | None = None) -> dict:
        self._require_unique_node(name)
        session = self.storage.read_session()
        resolved_message_ref = message_ref or session.current_message_ref
        commit_sha = self.git.snapshot_commit(name, note)
        node = NodeRecord(
            name=name,
            kind="snapshot",
            line=session.active_line,
            git_ref=commit_sha,
            commit_sha=commit_sha,
            parent_node=session.active_node,
            message_ref=resolved_message_ref,
            note=note,
        )
        nodes = self.storage.read_nodes()
        nodes.append(node)
        self.storage.write_nodes(nodes)
        lines = self.storage.read_lines()
        active_line = self._get_line(lines, session.active_line)
        active_line.head_node = name
        if active_line.base_node is None:
            active_line.base_node = name
        self.storage.write_lines(lines)
        session.active_node = name
        self.storage.write_session(session)
        summary = f"Created snapshot {name} on line {session.active_line}."
        self.storage.append_op(
            OperationRecord(kind="snapshot", status="ok", summary=summary, target=name, message_ref=resolved_message_ref)
        )
        return {
            "ok": True,
            "operation": "snapshot",
            "summary": summary,
            "state": {
                "active_line": session.active_line,
                "active_node": session.active_node,
                "commit": commit_sha,
                "message_ref": resolved_message_ref,
                "frontend": session.frontend,
                "conversation_id": session.conversation_id,
            },
        }

    def restore(self, name: str, force: bool = False) -> dict:
        session = self.storage.read_session()
        node = self._get_node(name)
        if self.git.is_dirty() and not force:
            raise RuntimeError("Working tree has uncommitted changes. Re-run with --force after reviewing them.")
        self.git.checkout_commit(node.git_ref)
        session.active_node = node.name
        session.active_line = node.line
        self.storage.write_session(session)
        summary = f"Restored working tree to node {name}."
        self.storage.append_op(OperationRecord(kind="restore", status="ok", summary=summary, target=name))
        return {
            "ok": True,
            "operation": "restore",
            "summary": summary,
            "state": {"active_line": session.active_line, "active_node": session.active_node},
        }

    def fork(self, source: str, line_name: str) -> dict:
        self._require_unique_line(line_name)
        source_node = self._get_node(source)
        branch_name = f"conversation-git/{line_name}"
        self.git.create_branch(branch_name, source_node.commit_sha)
        lines = self.storage.read_lines()
        lines.append(
            LineRecord(
                name=line_name,
                git_branch=branch_name,
                head_node=source_node.name,
                base_node=source_node.name,
            )
        )
        self.storage.write_lines(lines)
        summary = f"Forked line {line_name} from node {source}."
        self.storage.append_op(OperationRecord(kind="fork", status="ok", summary=summary, source=source, target=line_name))
        return {
            "ok": True,
            "operation": "fork",
            "summary": summary,
            "state": {"line": line_name, "source_node": source, "git_branch": branch_name},
        }

    def diff(self, left: str, right: str) -> dict:
        left_ref = self._resolve_ref(left)
        right_ref = self._resolve_ref(right)
        return {
            "ok": True,
            "operation": "diff",
            "summary": f"Diffed {left} against {right}.",
            "diff": self.git.diff(left_ref, right_ref),
        }

    def log(self) -> dict:
        session = self.storage.read_session()
        nodes = [node.to_dict() for node in self.storage.read_nodes()]
        lines = [line.to_dict() for line in self.storage.read_lines()]
        return {
            "ok": True,
            "operation": "log",
            "state": {"active_line": session.active_line, "active_node": session.active_node},
            "lines": lines,
            "nodes": nodes,
        }

    def merge(self, source_line: str, target_line: str) -> dict:
        lines = self.storage.read_lines()
        source = self._get_line(lines, source_line)
        target = self._get_line(lines, target_line)
        output = self.git.merge(source.git_branch, target.git_branch)
        commit_sha = self.git.head_commit()
        merge_node_name = f"merge-{source_line}-into-{target_line}"
        if any(node.name == merge_node_name for node in self.storage.read_nodes()):
            merge_node_name = f"{merge_node_name}-{commit_sha[:7]}"
        nodes = self.storage.read_nodes()
        nodes.append(
            NodeRecord(
                name=merge_node_name,
                kind="merge",
                line=target_line,
                git_ref=commit_sha,
                commit_sha=commit_sha,
                parent_node=target.head_node,
                note=f"Merge {source_line} into {target_line}",
            )
        )
        self.storage.write_nodes(nodes)
        target.head_node = merge_node_name
        self.storage.write_lines(lines)
        session = self.storage.read_session()
        session.active_line = target_line
        session.active_node = merge_node_name
        self.storage.write_session(session)
        summary = f"Merged {source_line} into {target_line}."
        self.storage.append_op(OperationRecord(kind="merge", status="ok", summary=summary, source=source_line, target=target_line))
        return {
            "ok": True,
            "operation": "merge",
            "summary": summary,
            "git_output": output,
            "state": {"active_line": target_line, "active_node": merge_node_name, "commit": commit_sha},
        }

    def _get_node(self, name: str) -> NodeRecord:
        for node in self.storage.read_nodes():
            if node.name == name:
                return node
        raise RuntimeError(f"Unknown node: {name}")

    def _get_line(self, lines: list[LineRecord], name: str) -> LineRecord:
        for line in lines:
            if line.name == name:
                return line
        raise RuntimeError(f"Unknown line: {name}")

    def _resolve_ref(self, value: str) -> str:
        try:
            return self._get_node(value).commit_sha
        except RuntimeError:
            line = self._get_line(self.storage.read_lines(), value)
            if not line.head_node:
                raise RuntimeError(f"Line {value} has no head node")
            return self._get_node(line.head_node).commit_sha

    def _require_unique_node(self, name: str) -> None:
        if any(node.name == name for node in self.storage.read_nodes()):
            raise RuntimeError(f"Node name already exists: {name}")

    def _require_unique_line(self, name: str) -> None:
        if any(line.name == name for line in self.storage.read_lines()):
            raise RuntimeError(f"Line name already exists: {name}")
