# speak

A Claude Code plugin: one MCP server (`src/speak_mcp/server.py`) plus skills in `skills/`. Windows only.

- stdout carries the MCP protocol: log to stderr only.
- Bump the version in both `.claude-plugin/plugin.json` and `pyproject.toml`.
- Enable the pre-commit hook once per clone: `git config core.hooksPath .githooks`. It blocks local user paths in committed files (write `%USERPROFILE%` or `<repo>`) and runs `claude plugin validate .`.
- Test the local copy with `claude --plugin-dir .` from the repo root.
