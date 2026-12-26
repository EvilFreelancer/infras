# Your first private fleet

[Infras](../README.md) / [Agent setup](agents.md) / [Runbooks](runbooks.md)

Start with a **private repository** on a trusted workstation. Site names, routes, usernames and the generated HTML can disclose operational details even without passwords. Keep a second, untouched template checkout for demos.

## Check the tools

Use a POSIX environment with Git, Make, Python 3.10+ and PyYAML 6. Keep your virtual environment in `.venv/` or outside the checkout. The [installation commands](../README.md#use-it-for-your-own-hosts) end with `make check`. If `CLAUDE.md` contains just a filename, use a checkout with real symlinks before continuing.

Review [AGENTS.md](../AGENTS.md), the skills you plan to use and the hook before granting tools access. Ask the agent to list the sample hosts without connecting. Expect `rehearsal/catalog` and `rehearsal/relay`, both pending. Neither is a target.

## Create a namespace

A namespace groups hosts that share a network or an administrative boundary. Each top-level, non-hidden directory other than `docs` and `tests` represents one namespace. Reserve `rehearsal` for offline work. Keep other tooling in hidden directories or adjust the directory policy in `tests/test_harness.py` first.

For example, create `workshop/README.md` with the following content. Replace the name in both places if you rename the directory. An empty `cidr` is suitable for a loose group of hosts. Use verified subnets and a primary gateway when they exist. Never infer a route from a shared prefix.

````markdown
---
namespace: workshop
description: Integration environment
cidr: []
gateway: null
---
# Workshop

## Topology

```mermaid
graph LR
```

## Hosts

<!-- hosts:start -->
<!-- hosts:end -->
````

Run `make render` and `make check`. The generator requires at least one namespace. Once the new namespace validates, remove `rehearsal/` from the private copy, retire the demo guide and its README links, then render again. Keep the root host markers. Never turn a demo card into a live target by filling in its SSH field.

## Establish access outside Git

Use a dedicated account with the smallest set of permitted reads. Configure the key, alias and any jump privately. Verify the host fingerprint with the owner over an independent channel. Never paste credentials into a prompt. Review the resolved destination, proxy commands and forwarding options before delegating SSH.

Read the probe scripts before granting permission. Some call `sudo -n` when available or query Docker. Membership in the Docker group can grant root-equivalent control. Restrict capabilities at the host and runner. Skip and report a check if it requires unapproved access. Keep agent logs, model routing and retention within the approved data boundary.

## Onboard one host

Replace placeholders with the confirmed values. Narrow the request further if configuration reads, network details or functional probes are out of scope.

```text
Read AGENTS.md and use server-onboarding. I authorize read-only discovery
of <confirmed SSH target> for workshop/<label>, including review of its
service paths. No other hosts, privileged commands or remote writes.
Prepare the card, sanitized mirrors and a proposed topology update.
Stop at any identity mismatch. Report skipped checks and show the diff.
```

Review the host record against the [schema](../.agents/skills/server-discovery/references/host-card.md). Use `null` for unknown scalars and `[]` for unknown lists. Check that the first hostname matches the machine, that the SSH path and `jump` agree and that the ports table distinguishes public and internal listeners. A missing driver or an incomplete capture needs investigation. Do not mark the host active to make a dashboard look complete.

In `box-path` mode a service file at `/etc/systemd/system/items.service` belongs at `workshop/<label>/etc/systemd/system/items.service`. For a sensitive file, write only a sanitized `.example` and document which values the operator must supply. Never copy a secret and redact it later. The ignore file is a convenience, not a scanner.

## Review the result

```sh
make render
make check
git status --short --untracked-files=all
git diff --check
git diff
```

`git diff` omits new files. Review each new file separately, including the generated map. After staging only the intended paths, check `git diff --cached --check` and `git diff --cached`. Confirm that no private artifact will reach a public remote or public CI logs.

| Symptom | Next step |
|---|---|
| `No module named yaml` | Activate the virtual environment and install PyYAML with the same Python interpreter used by Make. |
| No namespace found | Restore a top-level namespace README with YAML frontmatter. `docs/` is not a site. |
| Stale README or HTML | Run `make render`, inspect the diff, then run `make check`. |
| A map node has no host | Use the folder label at the start of its rectangle or document unmanaged gear with the proper shape. |
| Access denied or identity changed | Stop, preserve the old record and ask the owner to verify access. Do not try another port or change known hosts. |
