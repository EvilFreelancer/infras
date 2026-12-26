# Operator workflow

Start with `AGENTS.md` in the repository root. Read the selected skill under `.agents/skills/` and confirm which of these outcomes the operator wants.

| Mode | Allowed result | Stop point |
|---|---|---|
| Offline review | Inspect records and propose a diff | No live checks, including on the local machine |
| Health | Run scoped, non-mutating checks and report evidence | No repair, restart or card reconciliation |
| Inventory | Observe approved hosts; compare and update repository records as requested | No remote writes |
| Change | Apply the agreed change within its window | Stop at the first failed gate; follow only the agreed rollback |

Treat `rehearsal/` as offline in every mode. A fleet action needs a finite list of hosts, timeouts and a stop policy. Work through dependencies first. Report blocked dependents without claiming they failed. Never schedule unattended remediation from these instructions.

Close with the target, observations, actions actually taken, checks and their outcomes, remaining uncertainty and the next decision. Keep private evidence out of shared output. A clean index says nothing about service health.

## Rules sync

Keep root `AGENTS.md` and the `CLAUDE.md` symlink aligned. Update matching `.claude/rules/*.md` and `.cursor/rules/*.mdc` together. Pair `paths` with the same `globs` and `alwaysApply: false`; omit paths for an always-on rule. Codex reads Cursor files via the hook. Do not maintain a separate Codex index. Document host-specific differences in `docs/agents.md` and run `make check`.
