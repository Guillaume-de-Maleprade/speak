"""Mute or unmute the speak voice in every session: python mute.py on|off

The server reads the same file on every call, so the change applies at once.
Standalone (stdlib only), so the mute skills can run it without PYTHONPATH.
"""

from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

CONFIG_PATH = Path.home() / ".speak" / "config.json"


def is_muted() -> bool:
    """True when the config says {"muted": true}. Missing or broken file = not muted."""
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8")).get("muted") is True
    except FileNotFoundError:
        return False
    except (OSError, ValueError, AttributeError) as exc:
        logging.getLogger("speak_mcp").warning("ignoring unreadable %s: %s", CONFIG_PATH, exc)
        return False


def set_muted(muted: bool) -> None:
    """Write the muted flag, keeping any other keys in the config."""
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8")) if CONFIG_PATH.exists() else {}
    config["muted"] = muted
    CONFIG_PATH.parent.mkdir(exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] not in (["on"], ["off"]):
        sys.exit("usage: mute.py on|off")
    set_muted(sys.argv[1] == "on")
    print(f"speak: {'muted' if sys.argv[1] == 'on' else 'unmuted'} ({CONFIG_PATH})")
