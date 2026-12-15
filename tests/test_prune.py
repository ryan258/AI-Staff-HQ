"""Offline tests for tools/prune.py: preview by default, chats spared."""

import os
import time

from tools import prune
from tools.engine.config import get_config


def _aged(path, days):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x")
    old = time.time() - days * 86400
    os.utime(path, (old, old))
    return path


def _isolated_config(mock_env):
    config = get_config()
    # Every root must sit under the temp HOME before anything can be deleted.
    for root in (config.run_session_dir, config.runs_dir, config.log_dir, config.session_dir):
        assert str(root).startswith(str(mock_env))
    return config


def test_prune_previews_by_default(mock_env, capsys):
    config = _isolated_config(mock_env)
    old_run = _aged(config.runs_dir / "r1" / "final.md", 120)

    assert prune.main([]) == 0

    assert old_run.exists()
    assert "Preview only" in capsys.readouterr().out


def test_prune_apply_deletes_old_run_files_and_spares_chats(mock_env):
    config = _isolated_config(mock_env)
    old_run = _aged(config.runs_dir / "r1" / "final.md", 120)
    old_log = _aged(config.log_dir / "chat.md", 120)
    new_run = _aged(config.runs_dir / "r2" / "final.md", 1)
    old_chat = _aged(config.session_dir / "copywriter" / "c.json", 120)

    assert prune.main(["--apply"]) == 0

    assert not old_run.exists() and not old_run.parent.exists()
    assert not old_log.exists()
    assert new_run.exists()
    assert old_chat.exists()


def test_prune_include_chats(mock_env):
    config = _isolated_config(mock_env)
    old_chat = _aged(config.session_dir / "copywriter" / "c.json", 120)

    assert prune.main(["--apply", "--include-chats"]) == 0

    assert not old_chat.exists()
