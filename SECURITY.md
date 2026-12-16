# Security

bionic-prose is plain text tooling: no network calls, no telemetry, no dependencies.

- `bionic.py` and `index.html` only transform text you give them. The web page never uploads anything.
- The optional Stop hook (`hooks/bionic_stop_hook.py`) runs locally. It reads the conversation transcript file that Claude Code provides, audits the last reply and prints a JSON decision. It makes no network calls and writes only to the log file you set in `BIONIC_HOOK_LOG`, if any. Any internal error lets the session continue.
- `install.sh` copies files into `~/.claude` (or `CLAUDE_HOME`) and, with `--hook`, prints a `settings.json` snippet. It never edits your settings.

## Reporting a vulnerability

Use GitHub's private vulnerability reporting: the repository's **Security** tab, then **Report a vulnerability**. Please do not open a public issue for security problems.
