from __future__ import annotations

import subprocess
from pathlib import Path


class GitError(RuntimeError):
    pass


class GitBackend:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root.resolve()

    def ensure_repo(self) -> None:
        self.run("rev-parse", "--git-dir")

    def current_branch(self) -> str:
        return self.run("rev-parse", "--abbrev-ref", "HEAD")

    def head_commit(self) -> str:
        return self.run("rev-parse", "HEAD")

    def is_dirty(self) -> bool:
        output = self.run("status", "--porcelain")
        return bool(output.strip())

    def create_branch(self, name: str, start_point: str) -> None:
        self.run("branch", name, start_point)

    def checkout_branch(self, name: str) -> None:
        self.run("checkout", name)

    def checkout_commit(self, ref: str) -> None:
        self.run("checkout", ref)

    def diff(self, left: str, right: str) -> str:
        return self.run("diff", f"{left}..{right}")

    def merge(self, source_branch: str, target_branch: str) -> str:
        self.checkout_branch(target_branch)
        return self.run("merge", "--no-ff", source_branch)

    def snapshot_commit(self, name: str, note: str | None = None) -> str:
        if not self.is_dirty():
            return self.head_commit()
        message = f"conversation-git snapshot {name}"
        if note:
            message = f"{message}: {note}"
        self.run("add", "-A")
        self.run("commit", "-m", message)
        return self.head_commit()

    def run(self, *args: str) -> str:
        process = subprocess.run(
            ["git", *args],
            cwd=self.repo_root,
            text=True,
            capture_output=True,
            check=False,
        )
        if process.returncode != 0:
            raise GitError(process.stderr.strip() or process.stdout.strip() or f"git {' '.join(args)} failed")
        return process.stdout.strip()
