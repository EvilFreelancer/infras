![Infras | Infrastructure assistant. Agentic DevOps in a Git repository.](docs/assets/infras.svg)

# Infras

[Try the offline incident](docs/demo.md) · [Set up a private fleet](docs/getting-started.md) · [Choose an agent](docs/agents.md) · [Runbooks](docs/runbooks.md)

Infras is a Git template for managing servers with an AI agent. Each host has a Markdown record, a place for sanitized configuration files and a position on a network map. An operator can ask another agent to pick up an investigation from the same files, review the proposed diff and decide whether to authorize a live change.

## Start with a 502

The sample network has two hosts and an unmanaged gateway. The proxy expects the catalog on port `8080`. An incident report says the application started on `8081`. What would you check before restarting anything?

Open [network-map.html](network-map.html) in a browser from your local checkout. Press `/`, search for `relay` and follow the connection to `catalog`. Then give your agent this prompt from the repository root:

```text
Read AGENTS.md. Work offline. Trace GET /items through rehearsal using the
cards and config mirrors. Suppose the proxy reports a refused connection
to port 8080 and the latest startup log says 8081. Which facts conflict?
Cite the files, identify what remains unknown and propose the next check.
Do not connect, edit files or restart anything.
```

Compare the answer with the [incident walkthrough](docs/demo.md). The demo uses fictional records, needs no SSH keys and makes no live requests. The map opens from disk, including its fonts. A Git web viewer may show the HTML source instead.

## Use it for your own hosts

Create a **private** copy before adding real inventory. Keep SSH keys and credentials outside the checkout. Use Python 3.10+, PyYAML 6, Make and a checkout that preserves symlinks.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
make check
```

Follow [the first-host guide](docs/getting-started.md) to create a namespace and replace the sample. `make render` rebuilds the host lists and map. `make check` verifies repository consistency without SSH. Neither command establishes that a service works.

## Four procedures, different permissions

| Ask the agent to | Skill | Boundary |
|---|---|---|
| Register a new machine | [server-onboarding](.agents/skills/server-onboarding/SKILL.md) | Read the target; write a card and sanitized mirrors |
| Explain what changed after maintenance | [server-discovery](.agents/skills/server-discovery/SKILL.md) | Compare first; reconcile reviewed facts in Git |
| Check the service a client actually uses | [server-healthcheck](.agents/skills/server-healthcheck/SKILL.md) | Report evidence and gaps; no repairs |
| Prepare a GPU worker | [gpu-server-setup](.agents/skills/gpu-server-setup/SKILL.md) | Approve live changes separately; verify GPU access in a container |

The repository supplies instructions and local tools. Your agent provides execution. You control access through SSH, tool permissions and the approval process. No scheduler or background service starts when you clone the project. See [running a recurring check](docs/runbooks.md#schedule-a-read-only-check).

## Fleet index

Generated from namespace and host cards. Status describes onboarding, not availability.

<!-- hosts:start -->
Namespace [`rehearsal`](rehearsal/README.md) - Offline example · one HTTPS request through a reverse proxy

- [`catalog`](rehearsal/catalog/README.md) - Internal item lookup API (pending)
- [`relay`](rehearsal/relay/README.md) - TLS termination and reverse proxy (pending)
<!-- hosts:end -->

## Reference

[Operator policy](AGENTS.md) · [Fleet settings](fleet.yaml) · [Card schema](.agents/skills/server-discovery/references/host-card.md) · [Topology notation](.agents/skills/server-discovery/references/namespace-card.md) · [Skill revisions](.agents/skills.lock.json)
