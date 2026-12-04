---
name: unmute
description: Turn the speak voice back on in every session at once. Use when the user runs /speak:unmute or asks the agent to talk again.
---

Run `python "${CLAUDE_SKILL_DIR}/../../src/speak_mcp/mute.py" off`. Then call `speak` with a short sentence, so the user hears the voice is back.
