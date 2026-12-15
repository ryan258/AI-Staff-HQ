#!/usr/bin/env python3
"""Activate AI Staff HQ specialists as executable agents."""

import json
import re
import sys
from pathlib import Path
from typing import Optional
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.markup import escape
from prompt_toolkit import PromptSession
from prompt_toolkit.formatted_text import HTML
from langchain_core.messages import AIMessage, HumanMessage

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from tools.engine.core import load_specialist, SpecialistAgent
from tools.engine.config import get_config
from tools.engine.roster import list_specialists_by_department
from tools.engine.state import ConversationState
from tools.engine.utils import normalize_slug



from ui.theme import RICH_THEME

console = Console(theme=RICH_THEME)


# Before run transcripts moved to run-sessions/, swarm runs saved task
# sessions (<run_id>_<task>) and Chief of Staff planning/synthesis sessions
# beside chats. Files without a "kind" field are told apart by name and by
# their first prompt.
_LEGACY_RUN_FRAGMENT = re.compile(r"^\d{8}_\d{6}_[0-9a-f]{8}_")
_LEGACY_SWARM_PROMPTS = (
    "You are coordinating a swarm",
    "You are the Chief of Staff reviewing",
    "Task failed. Please handle:",
)


def chat_subject(session: dict) -> Optional[str]:
    """First line of a saved chat's first message; None for workflow runs.

    Named sessions (``--resume project-x``) count as chats.
    """
    if _LEGACY_RUN_FRAGMENT.match(session["id"]):
        return None
    try:
        data = json.loads(session["path"].read_text(encoding="utf-8"))
        first = next((m for m in data["messages"] if m.get("type") == "human"), None)
        text = str(first["data"]["content"]) if first else ""
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return "(unreadable)"
    kind = data.get("kind")
    if kind == "run" or (kind is None and text.startswith(_LEGACY_SWARM_PROMPTS)):
        return None
    return _clip(text.splitlines()[0], 60) if text else "(no messages)"


def resolve_last_session(slug: str) -> Optional[str]:
    """Return the newest chat session ID for a specialist, or None."""
    for session in ConversationState.list_sessions(slug):
        if chat_subject(session) is not None:
            return session["id"]
    return None


def _clip(text: object, limit: int) -> str:
    """One-line preview of message text."""
    flat = " ".join(str(text).split())
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def resume_recap(messages: list) -> str:
    """Summarize the last exchange so a resumed chat shows where you left off."""
    for index in range(len(messages) - 1, -1, -1):
        if isinstance(messages[index], HumanMessage):
            lines = ["Last time:", f"  You: {_clip(messages[index].content, 160)}"]
            reply = next(
                (m for m in messages[index + 1:] if isinstance(m, AIMessage) and m.content),
                None,
            )
            if reply is not None:
                lines.append(f"  Reply: {_clip(reply.content, 240)}")
            return "\n".join(lines)
    return ""


def recent_chat_sessions(slug: str, limit: int = 10) -> list[dict]:
    """Newest chat sessions with the first line of their first message."""
    rows = []
    for session in ConversationState.list_sessions(slug):
        subject = chat_subject(session)
        if subject is None:
            continue
        rows.append({"id": session["id"], "modified": session["modified"], "subject": subject})
        if len(rows) >= limit:
            break
    return rows


STAFF_DIR = Path(__file__).resolve().parent.parent / "staff"


def _temperature(value: str) -> float:
    """argparse type: a float in the provider range 0.0-2.0."""
    try:
        number = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a number: {value}")
    if not 0.0 <= number <= 2.0:
        raise argparse.ArgumentTypeError("temperature must be between 0.0 and 2.0")
    return number


def interactive_loop(agent: SpecialistAgent, initial_prompt: Optional[str] = None) -> None:
    """Run interactive chat session."""
    info = agent.get_info()
    session_id = info['session_id']
    
    console.print(f"\n[bold success]Activated: {info['specialist']}[/bold success]")
    console.print(f"[dim]Role: {info['role']}[/dim]")
    console.print(f"[dim]Model: {info['model']}[/dim]")
    console.print(f"[dim]Session: {session_id}[/dim]")
    console.print("\n[dim]Type /exit (or exit) to quit. /clear starts a new session.[/dim]\n")

    # Prompt toolkit session
    session = PromptSession()
    
    # Handle initial prompt if provided
    if initial_prompt:
        console.print(f"[bold]{info['slug']}[/bold]> {escape(initial_prompt)}", highlight=False)
        with console.status("[bold accent]Thinking...", spinner="dots"):
            try:
                response = agent.query(initial_prompt)
                console.print(Panel(Markdown(response), title=f"{info['specialist']}", border_style="accent"))
            except Exception as e:
                console.print(f"[error]Error executing initial prompt:[/error] {e}")

    while True:
        try:
            user_input = session.prompt(HTML(f"<b>{info['slug']}</b>> "))
            user_input = user_input.strip()

            if not user_input:
                continue

            # Commands
            if user_input.lower() in ('exit', 'quit', '/bye', '/exit'):
                console.print("[accent]Saving and exiting...[/accent]")
                break
                
            # Only the slash form clears, so a dictated "clear" is sent as text.
            if user_input.lower() == '/clear':
                console.print("[accent]Clearing conversation history...[/accent]")
                new_session_id = agent.state.clear()
                console.print(f"[success]✓ New session started: {new_session_id}[/success]")
                continue

            # Query
            with console.status("[bold accent]Thinking...", spinner="dots"):
                try:
                    response = agent.query(user_input)
                    
                    # Streaming simulated by printing the whole response for now
                    # (LangChain streaming is supported but requires callback handlers)
                    console.print(Panel(Markdown(response), title=f"{info['specialist']}", border_style="accent"))
                    
                except KeyboardInterrupt:
                    console.print("\n[accent]Generation cancelled by user.[/accent]")
                    continue

        except KeyboardInterrupt:
            continue
        except EOFError:
            break
        except Exception as e:
            console.print(f"[error]Error:[/error] {e}")


def query_mode(agent: SpecialistAgent, query: str) -> None:
    """Execute single query and exit."""
    info = agent.get_info()

    console.print(f"\n[bold]{info['specialist']}[/bold] [dim](using {info['model']})[/dim]")
    console.print(f"[dim]Session: {info['session_id']}[/dim]\n")

    with console.status("[bold success]Processing query...", spinner="dots"):
        try:
            response = agent.query(query)
            console.print(Panel(Markdown(response), title=f"{agent.schema.specialist}", border_style="accent"))
        except KeyboardInterrupt:
            console.print("\n[accent]Generation cancelled by user.[/accent]")
            sys.exit(130)


def list_specialists(
    staff_dir: Path,
    department: Optional[str] = None,
    tier: str = "active",
) -> None:
    """List available specialists."""
    tiers = ("active", "experimental", "archived") if tier == "all" else (tier,)
    specialists_by_dept = list_specialists_by_department(staff_dir, tiers=tiers)

    if department:
        specialists_by_dept = {
            dept: names for dept, names in specialists_by_dept.items()
            if dept == department
        }

    total = sum(len(names) for names in specialists_by_dept.values())

    console.print(f"\n[bold]Available Specialists ({tier})[/bold]\n")
    for dept, names in sorted(specialists_by_dept.items()):
        console.print(f"[accent]{dept}[/accent] ({len(names)})")
        for name in sorted(names):
            console.print(f"  - {name}")

    console.print(f"\n[dim]Total: {total} specialists[/dim]\n")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="ai-staff",
        description="Activate AI Staff HQ specialists as executable agents",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ai-staff chief-of-staff -q "Create a project plan"
  ai-staff copywriter --query "Write a tagline for luxury wellness"
  ai-staff --list
  ai-staff --list --department tech
        """
    )

    # Specialist identifier
    parser.add_argument(
        'specialist',
        nargs='?',
        help='Specialist name (slug) or path to YAML file'
    )

    # Query mode
    parser.add_argument(
        '-q', '--query',
        help="Execute single query and exit; '-' reads it from a pipe, keeping private text out of ps"
    )

    # Initial prompt (for interactive mode)
    parser.add_argument(
        '--initial-prompt',
        help='Execute this prompt first then stay in interactive mode'
    )

    # Model selection
    parser.add_argument(
        '--model',
        help='Override model routing (e.g., nvidia/nemotron-3-super-120b-a12b:free)'
    )

    parser.add_argument(
        '--temperature',
        type=_temperature,
        help='Temperature for responses (0.0-2.0)'
    )

    parser.add_argument(
        '--sessions',
        action='store_true',
        help='List recent saved chats for this specialist and exit'
    )

    parser.add_argument(
        '--resume',
        nargs='?',
        const='last',
        help='Resume session ID or "last" (default)'
    )

    # Discovery
    parser.add_argument(
        '--list',
        action='store_true',
        help='List available specialists'
    )

    parser.add_argument(
        '--department',
        choices=sorted(p.name for p in STAFF_DIR.iterdir() if p.is_dir()),
        help='Filter specialists by department'
    )

    parser.add_argument(
        '--tier',
        choices=['active', 'experimental', 'archived', 'all'],
        default='active',
        help='Roster tier to list (default: active)'
    )

    # Debug
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug logging'
    )

    args = parser.parse_args()
    if args.query == '-':
        # Piped text never appears in the process list, unlike an argument.
        if sys.stdin.isatty():
            parser.error("-q - reads the request from a pipe, for example: pbpaste | hq copywriter -q -")
        args.query = sys.stdin.read().strip()
        if not args.query:
            parser.error("the piped request is empty; for example: pbpaste | hq copywriter -q -")

    # Get config
    config = get_config()
    config.debug = args.debug

    staff_dir = STAFF_DIR

    # List mode
    if args.list:
        list_specialists(staff_dir, args.department, args.tier)
        return

    # Require specialist for other modes
    if not args.specialist:
        parser.error("specialist name or path required (use --list to see available specialists)")

    if args.sessions:
        rows = recent_chat_sessions(normalize_slug(args.specialist))
        if not rows:
            console.print("[accent]No saved chats for this specialist.[/accent]")
        for row in rows:
            console.print(
                f"{row['modified']:%Y-%m-%d %H:%M}  {row['id']}  {row['subject']}",
                markup=False,
                highlight=False,
                soft_wrap=True,
            )
        return

    # Resolve resume session
    session_id = args.resume
    if session_id == 'last':
        session_id = resolve_last_session(normalize_slug(args.specialist))
        if session_id:
            console.print(f"[dim]Resuming last session: {session_id}[/dim]")
        else:
            console.print("[accent]No previous session found. Starting new.[/accent]")

    # Load specialist
    try:
        console.print("\n[dim]Loading specialist...[/dim]")
        agent = load_specialist(
            args.specialist,
            staff_dir,
            model_override=args.model,
            temperature=args.temperature,
            session_id=session_id
        )
    except FileNotFoundError as e:
        console.print(f"\n[error]Error:[/error] {e}\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"\n[error]Error loading specialist:[/error] {e}\n")
        if config.debug:
            raise
        sys.exit(1)

    if session_id:
        recap = resume_recap(agent.state.messages)
        if recap:
            console.print(recap, style="dim", markup=False, highlight=False)
        elif not agent.state.session_file.exists():
            console.print(f"[accent]No saved session {session_id}; starting it new.[/accent]")

    # Execute query or enter interactive mode
    try:
        if args.query:
            query_mode(agent, args.query)
        else:
            interactive_loop(agent, initial_prompt=args.initial_prompt)
    except KeyboardInterrupt:
        console.print("\n[dim]Interrupted[/dim]\n")
        sys.exit(130)
    except Exception as e:
        console.print(f"\n[error]Error:[/error] {e}\n")
        if config.debug:
            raise
        sys.exit(1)


if __name__ == "__main__":
    main()
