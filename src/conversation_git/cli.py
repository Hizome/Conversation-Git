from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .core import ConversationGit


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="conversation-git")
    parser.add_argument("--repo", default=".", help="Path to the target Git repository.")

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init")
    subparsers.add_parser("status")
    subparsers.add_parser("log")

    bind_session = subparsers.add_parser("bind-session")
    bind_session.add_argument("frontend")
    bind_session.add_argument("conversation_id")

    set_message_ref = subparsers.add_parser("set-message-ref")
    set_message_ref.add_argument("message_ref")

    snapshot = subparsers.add_parser("snapshot")
    snapshot.add_argument("name")
    snapshot.add_argument("--note")
    snapshot.add_argument("--message-ref")

    restore = subparsers.add_parser("restore")
    restore.add_argument("name")
    restore.add_argument("--force", action="store_true")

    fork = subparsers.add_parser("fork")
    fork.add_argument("source")
    fork.add_argument("line")

    diff = subparsers.add_parser("diff")
    diff.add_argument("left")
    diff.add_argument("right")

    merge = subparsers.add_parser("merge")
    merge.add_argument("source_line")
    merge.add_argument("target_line")

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    engine = ConversationGit(Path(args.repo))

    try:
        result = dispatch(engine, args)
    except Exception as exc:  # noqa: BLE001
        payload = {"ok": False, "error": str(exc), "operation": args.command}
        print(json.dumps(payload, indent=2))
        raise SystemExit(1) from exc

    print(json.dumps(result, indent=2))


def dispatch(engine: ConversationGit, args: argparse.Namespace) -> dict[str, Any]:
    if args.command == "init":
        return engine.init()
    if args.command == "status":
        return engine.status()
    if args.command == "log":
        return engine.log()
    if args.command == "bind-session":
        return engine.bind_session(args.frontend, args.conversation_id)
    if args.command == "set-message-ref":
        return engine.set_message_ref(args.message_ref)
    if args.command == "snapshot":
        return engine.snapshot(args.name, note=args.note, message_ref=args.message_ref)
    if args.command == "restore":
        return engine.restore(args.name, force=args.force)
    if args.command == "fork":
        return engine.fork(args.source, args.line)
    if args.command == "diff":
        return engine.diff(args.left, args.right)
    if args.command == "merge":
        return engine.merge(args.source_line, args.target_line)
    raise RuntimeError(f"Unknown command: {args.command}")


if __name__ == "__main__":
    main()
