# Security Policy / Bezpieczeństwo

## Reporting a Vulnerability
If you find a security issue in a helper script, workflow, or template (for example: command injection, unsafe file writes, path traversal, leaked credentials, or misleading security advice in `packs/web-games/` or `packs/multiplayer/`), please report it privately via GitHub Security Advisories for `empios/game-studio-skills` rather than opening a public issue.

## Scope & Hygiene
- This repository contains documentation, Markdown skill specifications, JSON/SQL templates, and deterministic Python helper scripts — never secrets or live API tokens.
- Keep all external credentials in CI secrets or environment variables.
- Do not add auto-install shell commands (`npx skills add`, `curl | sh`, etc.) inside scripts or workflows.
