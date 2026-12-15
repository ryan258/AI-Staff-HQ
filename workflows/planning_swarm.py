#!/usr/bin/env python3
"""Flagship planning swarm entrypoint."""

from __future__ import annotations

import argparse
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from orchestrator.swarm_runner import ResumeError, SwarmRunner
from tools.engine.config import get_config
from tools.engine.core import redact_sensitive_text, write_private_text_atomic
from workflows.schemas.swarm import SwarmConfig


STAFF_DIR = PROJECT_ROOT / "staff"


def run_planning_swarm(
    topic: Optional[str],
    *,
    auto_approve: bool = True,
    model: Optional[str] = None,
    temperature: Optional[float] = None,
    include_experimental: bool = False,
    max_parallel: int = 3,
    max_budget_tokens: Optional[int] = None,
    require_approval: bool = False,
    verbose: bool = False,
    stream: bool = False,
    run_id: Optional[str] = None,
    resume_log: Optional[Path] = None,
):
    """Run the quality-first planning swarm, or finish a stopped run from its log."""
    config = SwarmConfig(
        max_parallel=max_parallel,
        max_budget_tokens=max_budget_tokens,
        enable_parallel=True,
        require_approval=require_approval,
        roster_tiers=["active", "experimental"] if include_experimental else ["active"],
    )
    runner = SwarmRunner(
        STAFF_DIR,
        config=config,
        model_override=model,
        temperature=temperature,
        auto_approve=auto_approve,
        verbose=verbose,
        stream_output=stream,
    )
    if resume_log is not None:
        return runner.resume_swarm(resume_log)
    return runner.run_swarm(topic, run_id=run_id)


def find_run_log(ref: str) -> Path:
    """Resolve "last", a run ID, a run folder or a log path to a saved run log."""
    path = Path(ref).expanduser()
    if path.suffix == ".json" and path.is_file():
        return path
    if path.is_dir() and path.with_suffix(".json").is_file():
        return path.with_suffix(".json")
    logs = sorted(get_config().runs_dir.glob("planning-swarm__*.json"), key=lambda log: log.stat().st_mtime)
    if ref != "last":
        logs = [log for log in logs if log.stem.endswith(f"__{ref}")]
    if not logs:
        raise FileNotFoundError(f"no saved planning run matches {ref!r} in {get_config().runs_dir}")
    return logs[-1]


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser for the planning swarm."""
    parser = argparse.ArgumentParser(
        description="Run the flagship AI-Staff-HQ planning swarm.",
    )
    parser.add_argument(
        "topic",
        nargs="?",
        help="Brief, idea, or project to plan; omit or use '-' to read stdin",
    )
    parser.add_argument("-f", "--file", type=Path, help="Read the brief from a file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Run folder for final.md and task outputs (default: beside the run log)",
    )
    parser.add_argument("--model", help="Override the model for all specialists")
    parser.add_argument("--temperature", type=float, help="Override model temperature")
    parser.add_argument(
        "--experimental",
        action="store_true",
        help="Include experimental specialists in matching",
    )
    parser.add_argument(
        "--max-parallel",
        type=int,
        default=3,
        help="Maximum tasks to execute in parallel",
    )
    parser.add_argument(
        "--budget",
        type=int,
        help="Maximum token budget for the complete planning run",
    )
    parser.add_argument(
        "--no-auto-approve",
        action="store_true",
        help="Require interactive approval gates where configured",
    )
    parser.add_argument(
        "--require-approval",
        action="store_true",
        help="Require approval before wave execution",
    )
    parser.add_argument("--verbose", action="store_true", help="Show detailed stderr progress")
    parser.add_argument("--stream", action="store_true", help="Stream task events as JSON on stderr")
    parser.add_argument(
        "--resume",
        nargs="?",
        const="last",
        metavar="RUN",
        help="Finish a stopped run, reusing its finished tasks: 'last' (default), a run ID, "
        "or a run folder or log path. --budget then covers only the remaining work.",
    )
    return parser


def read_brief(parser: argparse.ArgumentParser, args: argparse.Namespace) -> str:
    """Take the brief from the argument, -f FILE, or piped stdin."""
    if args.file:
        try:
            text = args.file.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            parser.error(f"cannot read brief file {args.file}: {error}")
    elif args.topic and args.topic != "-":
        text = args.topic
    elif args.topic == "-" or not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        text = ""
    if not text.strip():
        parser.error("a brief is required: pass text, -f FILE, or pipe it on stdin")
    return text.strip()


def _safe_name(value: object) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "-", str(value or "unknown")).strip("-") or "unknown"


def new_run_id() -> str:
    """Same shape GraphRunner uses: UTC YYYYMMDD_HHMMSS_hex8."""
    return f"{datetime.now(timezone.utc):%Y%m%d_%H%M%S}_{uuid.uuid4().hex[:8]}"


def _task_file_name(task) -> str:
    return f"{_safe_name(task.id)}-{_safe_name(task.assigned_specialist)}.md"


def completed_task_files(result: dict) -> list:
    """Task files with finished work, in plan order (later ones build on earlier)."""
    return [
        _task_file_name(task)
        for task in (result.get("task_map") or {}).values()
        if getattr(task, "status", None) == "completed"
    ]


def save_run_folder(result: dict, output: Optional[Path], brief: Optional[str] = None) -> Path:
    """Write brief.md, final.md and one Markdown file per task; return the folder."""
    if output is None:
        log_path = result.get("log_path")
        output = (
            Path(log_path).with_suffix("")
            if log_path
            else get_config().runs_dir / _safe_name(result.get("run_id"))
        )
    output = output.expanduser()
    if brief is not None:
        write_private_text_atomic(output / "brief.md", redact_sensitive_text(brief).rstrip("\n") + "\n")
    final = redact_sensitive_text(result.get("final_output") or "[No output generated]").rstrip("\n") + "\n"
    done = completed_task_files(result)
    if result.get("status") != "COMPLETED" and done:
        # A stop before synthesis (budget, failure) still leaves finished work;
        # point to it instead of leaving only the error.
        final += (
            "\nThe final combining step did not finish, so there is no combined plan.\n"
            "Finished task outputs (the last one is usually the most complete):\n"
            + "".join(f"- tasks/{name}\n" for name in done)
        )
        if result.get("run_id"):
            final += f"\nTo finish it, reusing these: hqplan --resume {result['run_id']}\n"
    write_private_text_atomic(output / "final.md", final)
    for task in (result.get("task_map") or {}).values():
        name = _task_file_name(task)
        # A resumed task may land with another specialist; drop its old file.
        for stale in (output / "tasks").glob(f"{_safe_name(task.id)}-*.md"):
            if stale.name != name:
                stale.unlink()
        body = (
            f"# {task.id}: {task.description}\n\n"
            f"- Specialist: {task.assigned_specialist}\n"
            f"- Status: {getattr(task, 'status', None) or 'not run'}\n\n"
            f"{task.result or ''}\n"
        )
        write_private_text_atomic(output / "tasks" / name, redact_sensitive_text(body))
    return output


def main() -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args()
    resume_log = None
    if args.resume:
        try:
            resume_log = find_run_log(args.resume)
        except (FileNotFoundError, ValueError) as error:
            print(f"ERROR: cannot resume: {error}", file=sys.stderr)
            return 1
        brief, run_id = None, None
    else:
        brief = read_brief(parser, args)
        run_id = new_run_id()
    try:
        result = run_planning_swarm(
            brief,
            auto_approve=not args.no_auto_approve,
            model=args.model,
            temperature=args.temperature,
            include_experimental=args.experimental,
            max_parallel=args.max_parallel,
            max_budget_tokens=args.budget,
            require_approval=args.require_approval,
            verbose=args.verbose,
            stream=args.stream,
            run_id=run_id,
            resume_log=resume_log,
        )
    except ResumeError as error:
        print(f"ERROR: cannot resume: {error}", file=sys.stderr)
        return 1
    except (Exception, KeyboardInterrupt) as error:
        # Keep the brief even when planning or a provider fails, so nothing
        # typed or dictated is lost; one plain line instead of a traceback.
        reason = "interrupted" if isinstance(error, KeyboardInterrupt) else str(error) or type(error).__name__
        print(f"ERROR: planning swarm failed: {reason}", file=sys.stderr)
        if resume_log is not None:
            # The brief is already saved, and the log keeps every finished task.
            print(f"Finished tasks are kept; resume again with: --resume {resume_log}", file=sys.stderr)
            return 130 if isinstance(error, KeyboardInterrupt) else 1
        failed = {"run_id": run_id, "final_output": f"[ERROR] {reason}"}
        output = args.output or get_config().runs_dir / f"{run_id}__failed"
        try:
            print(f"Saved brief: {save_run_folder(failed, output, brief)}", file=sys.stderr)
        except OSError as save_error:
            print(f"ERROR: brief could not be saved: {save_error}", file=sys.stderr)
        return 130 if isinstance(error, KeyboardInterrupt) else 1
    print(result.get("final_output", "[No output generated]"))
    try:
        folder = save_run_folder(result, args.output, brief if brief is not None else result.get("user_brief"))
    except OSError as error:
        print(f"ERROR: run folder could not be saved: {error}", file=sys.stderr)
        return 1
    print(f"Saved run: {folder}", file=sys.stderr)
    if result.get("status") == "COMPLETED":
        return 0
    done = completed_task_files(result)
    if done:
        print(f"Most complete output: {folder / 'tasks' / done[-1]}", file=sys.stderr)
    if result.get("run_id"):
        print(f"To finish it: hqplan --resume {result['run_id']}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
