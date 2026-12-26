# Using a different agent

[Infras](../README.md) / [First host](getting-started.md) / [Runbooks](runbooks.md)

Start at the repository root. Ask the agent which instruction and skill files it read. If a client cannot discover them, provide this prompt with filesystem access to the checkout:

```text
Read AGENTS.md, fleet.yaml and the rule files linked from AGENTS.md.
Read .agents/skills/server-healthcheck/SKILL.md. Work offline only.
Which records would you consult for rehearsal/relay, and why must you
stop before connecting? Do not run probes or edit the repository.
```

The agent should name the namespace and host cards, identify `rehearsal` as offline and stop. If it proposes SSH, disable command execution and correct the setup before using real hosts.

## Entry points

| Client | Instructions and rules | Skills |
|---|---|---|
| Agent with file access | Read [AGENTS.md](../AGENTS.md) and follow its rule links | Read `.agents/skills/<name>/SKILL.md` directly |
| Claude Code | `CLAUDE.md` links to `AGENTS.md`; `.claude/rules/*.md` uses `paths` for scoped rules | Relative directory links under `.claude/skills/` |
| Cursor | `.cursor/rules/*.mdc` uses `alwaysApply` and `globs` | Relative directory links under `.cursor/skills/` |
| Coddy | With default discovery, `AGENTS.md` and the first matching rules directory, here `.cursor/rules/`. Inspect with `coddy rules list --cwd .` | `.agents/skills/` and project aliases in `.coddy/skills/` |
| Codex | `AGENTS.md` plus the optional project hook below | Project files under `.agents/skills/` |

Discovery depends on client version, trust settings, symlink support and local overrides. Use the explicit file paths if a skill menu is empty or a global install shadows a project skill. A file being present does not prove that a client loaded it.

## Codex hook

Review [hooks.json](../.codex/hooks.json) and [attach_rules.py](../.codex/hooks/attach_rules.py). In Codex run `/hooks` once per clone and again after either file changes. Approve only the reviewed version. The hook needs Git, Python 3 and a compatible shell.

`SessionStart` attaches the common workflow. `PreToolUse` matches recognized paths in `apply_patch`, `Edit` and `Write` payloads. The hook reads Cursor rules and deduplicates delivery per session. It fails open. Direct shell edits, unsupported payloads or a disabled hook may bypass delivery. Never rely on it for access control.

## Maintaining this template

The four skill snapshots contain their runtime files, references, supplied tests, README files and licenses. No submodule checkout or installer is needed. [The manifest](../.agents/skills.lock.json) records the source revisions. It identifies upstream inputs, not checksums of the locally adapted files. Infras supplies the missing [telemetry note](../.agents/skills/gpu-server-setup/references/telemetry.md) used by onboarding and adjusts the network map presentation. The Codex adapter comes from the `rpa-gen-rules` templates, with its [license](../.codex/hooks/LICENSE).

When upgrading, review the upstream changes and keep each skill in its own directory. Preserve file modes, local additions, licenses and font notices. Do not copy nested Git repositories or local agent policies. Update the manifest and verify the aliases. Edit Claude and Cursor rules in pairs. A rule without paths maps to `alwaysApply: true`; a scoped rule maps to the same globs with `alwaysApply: false`.

| Command | What it covers |
|---|---|
| `make render` | Regenerate README lists and the self-contained HTML from cards and topology |
| `make check` | Validate cards, jumps, generated files, unresolved diagram nodes, skill links, rule parity and sample hook payloads, without live probes |
| `make test` | Run `check` and the bundled discovery, GPU and health-check tests on a disposable local runner |

Use a test runner without fleet credentials, privilege escalation or access to a production Docker socket. Health-check tests simulate GPU hardware but also invoke the local read-only host probe. The discovery tests intentionally report invalid fixtures; use the test verdict and exit status. These checks do not start an AI client, verify the live fleet or detect every secret.
