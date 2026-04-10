from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_cli(repo: Path, *args: str) -> dict:
    process = subprocess.run(
        ["python3", "-m", "conversation_git.cli", "--repo", str(repo), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env={"PYTHONPATH": str(ROOT / "src")},
    )
    if process.returncode != 0:
        raise AssertionError(process.stderr or process.stdout)
    return json.loads(process.stdout)


def git(repo: Path, *args: str) -> str:
    process = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    if process.returncode != 0:
        raise AssertionError(process.stderr or process.stdout)
    return process.stdout.strip()


class SmokeTest(unittest.TestCase):
    def test_init_and_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            repo.mkdir()
            git(repo, "init")
            git(repo, "config", "user.email", "test@example.com")
            git(repo, "config", "user.name", "Test User")
            (repo / "hello.txt").write_text("hello\n", encoding="utf-8")
            git(repo, "add", "hello.txt")
            git(repo, "commit", "-m", "init")

            init_result = run_cli(repo, "init")
            self.assertTrue(init_result["ok"])

            bind_result = run_cli(repo, "bind-session", "codex", "thread-123")
            self.assertTrue(bind_result["ok"])

            message_result = run_cli(repo, "set-message-ref", "turn-18")
            self.assertTrue(message_result["ok"])

            (repo / "hello.txt").write_text("hello world\n", encoding="utf-8")
            snap_result = run_cli(repo, "snapshot", "a1")
            self.assertTrue(snap_result["ok"])
            self.assertEqual(snap_result["state"]["active_node"], "a1")
            self.assertEqual(snap_result["state"]["message_ref"], "turn-18")
            self.assertEqual(snap_result["state"]["frontend"], "codex")

            status_result = run_cli(repo, "status")
            self.assertEqual(status_result["state"]["active_node"], "a1")
            self.assertEqual(status_result["state"]["conversation_id"], "thread-123")


if __name__ == "__main__":
    unittest.main()
