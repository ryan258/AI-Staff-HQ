"""Tests for the specialist CLI."""

import os
import time

from langchain_core.messages import HumanMessage

from tools.activate import resolve_last_session
from tools.engine.state import ConversationState


def test_resume_last_skips_legacy_swarm_task_sessions(mock_env):
    """Older swarm runs saved task sessions beside chats; --resume last must skip them."""
    chat = ConversationState("copywriter")
    chat.add_message(HumanMessage(content="my chat"))
    chat.save()

    fragment = ConversationState("copywriter", session_id=f"{chat.session_id}_task_1")
    fragment.add_message(HumanMessage(content="swarm task"))
    fragment.save()
    later = time.time() + 60
    os.utime(fragment.session_file, (later, later))

    assert resolve_last_session("copywriter") == chat.session_id


def test_resume_last_returns_none_without_chats(mock_env):
    assert resolve_last_session("copywriter") is None


def test_resume_recap_shows_last_exchange_trimmed():
    from langchain_core.messages import AIMessage, SystemMessage
    from tools.activate import resume_recap

    messages = [
        SystemMessage(content="system"),
        HumanMessage(content="old question"),
        AIMessage(content="old answer"),
        HumanMessage(content="Draft the launch email"),
        AIMessage(content="x" * 600),
    ]
    recap = resume_recap(messages)

    assert "Draft the launch email" in recap
    assert "old question" not in recap
    assert len(recap) < 500


def test_resume_recap_empty_without_exchange():
    from langchain_core.messages import SystemMessage
    from tools.activate import resume_recap

    assert resume_recap([SystemMessage(content="system")]) == ""


def test_recent_chat_sessions_lists_subjects_newest_first(mock_env):
    from tools.activate import recent_chat_sessions

    first = ConversationState("copywriter")
    first.add_message(HumanMessage(content="Tagline ideas\nfor the bakery"))
    first.save()
    second = ConversationState("copywriter", session_id="20991231_235959_abcdef12")
    second.add_message(HumanMessage(content="Launch email"))
    second.save()
    later = time.time() + 60
    os.utime(second.session_file, (later, later))

    rows = recent_chat_sessions("copywriter")

    assert [row["subject"] for row in rows] == ["Launch email", "Tagline ideas"]
    assert rows[0]["id"] == "20991231_235959_abcdef12"


def test_named_chat_sessions_are_listed_and_resumable(mock_env):
    from tools.activate import recent_chat_sessions

    named = ConversationState("copywriter", session_id="launch-plan")
    named.add_message(HumanMessage(content="Launch plan notes"))
    named.save()

    assert resolve_last_session("copywriter") == "launch-plan"
    assert [row["subject"] for row in recent_chat_sessions("copywriter")] == ["Launch plan notes"]


def test_run_kind_and_legacy_planning_sessions_are_not_chats(mock_env):
    import json
    from tools.engine.config import get_config

    chat = ConversationState("chief-of-staff")
    chat.add_message(HumanMessage(content="Plan my week"))
    chat.save()

    run = ConversationState("chief-of-staff", session_id="20261215_100000_deadbeef",
                            session_root=get_config().session_dir)
    run.add_message(HumanMessage(content="synthesis"))
    run.save()

    legacy = ConversationState("chief-of-staff", session_id="20261215_090000_cafebabe")
    legacy.add_message(HumanMessage(content="You are coordinating a swarm of AI specialists"))
    legacy.save()
    data = json.loads(legacy.session_file.read_text())
    data.pop("kind")  # files saved before the kind field existed
    legacy.session_file.write_text(json.dumps(data))

    later = time.time() + 60
    for state in (run, legacy):
        os.utime(state.session_file, (later, later))

    assert resolve_last_session("chief-of-staff") == chat.session_id


def _run_main(monkeypatch, argv, stdin_text, tty=False):
    """Run activate.main with a fake specialist; return the query it received."""
    import io
    import sys

    from tools import activate

    class Stdin(io.StringIO):
        def isatty(self):
            return tty

    seen = {}
    monkeypatch.setattr(sys, "stdin", Stdin(stdin_text))
    monkeypatch.setattr(sys, "argv", ["activate.py", *argv])
    monkeypatch.setattr(activate, "load_specialist", lambda *args, **kwargs: object())
    monkeypatch.setattr(activate, "query_mode", lambda agent, query: seen.setdefault("query", query))
    activate.main()
    return seen.get("query")


def test_query_dash_reads_the_request_from_a_pipe(mock_env, monkeypatch):
    """Piped text stays out of the argument list, where ps can read it."""
    query = _run_main(monkeypatch, ["copywriter", "-q", "-"], "Shorten this: private draft\n")

    assert query == "Shorten this: private draft"


def test_query_dash_without_a_pipe_or_text_is_a_usage_error(mock_env, monkeypatch, capsys):
    import pytest

    with pytest.raises(SystemExit) as interactive:
        _run_main(monkeypatch, ["copywriter", "-q", "-"], "", tty=True)
    with pytest.raises(SystemExit) as empty:
        _run_main(monkeypatch, ["copywriter", "-q", "-"], "   \n")

    assert interactive.value.code == empty.value.code == 2
    assert "pbpaste | hq copywriter -q -" in capsys.readouterr().err
