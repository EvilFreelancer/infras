# Operating a fleet

[Infras](../README.md) / [First host](getting-started.md) / [Agent setup](agents.md)

Use these requests in a private checkout after access review. Replace the angle-bracket fields. The agent should stop if the target or permission is unclear. Never use `rehearsal` for a live operation.

## Reconcile a host after maintenance

```text
Use server-discovery on <site>/<host>. I authorize read-only discovery
of this host only. Compare one complete capture with its current card.
Show me the differences before writing anything. Do not change the host.
```

Confirm the hostname before comparing hardware. If a probe now reports one GPU where the card says two, keep the old card. A failed driver or a missing permission can hide a device. Investigate before accepting the loss. `discover.py --apply` replaces several fields together, so do not apply the rest of a partial capture.

For offline practice, parse the bundled test fixture without `--apply`:

```sh
skill=.agents/skills/server-discovery
python3 "$skill/scripts/discover.py" --input "$skill/tests/fixtures/discover-sample.txt"
```

Treat this output as test data only. For a real comparison, keep a complete capture in a restricted temporary directory outside Git. Verify its final `### end` marker and review any errors. Apply that same capture to the matching card only after approval. Remove temporary files. Review manual fields and run `make render` and `make check`.

## Check recovery after a reboot

```text
Use server-healthcheck for the active hosts in <site> only. Check jumps
first, then each documented service through its approved client route.
You may send one non-mutating test request per approved service. Stop
at the time budget of <minutes>. No retries outside that budget, writes,
restarts, new containers or card edits. Report omissions per host.
```

Use a small synthetic request with an expected response. A process listing or an open port cannot show whether a client gets the right answer. Report a blocked jump separately from failures behind it. If the application is loading a model, cite progress and give a recheck time. Never call an untested endpoint healthy.

| Evidence | Decision |
|---|---|
| Backend returns the expected body; public path gives 502 | Trace the approved gateway path. Do not restart the backend on that evidence. |
| SSH authentication fails | Report unreachable through the approved path. Ask the owner to verify the identity and key. |
| A card is pending or retired | List it as skipped. Never substitute a different target. |
| A service is intentionally stopped per its card | Confirm the exception is current. Do not start it. |

## Review a configuration change

```text
Offline only. Compare the proposed listener change for <site>/<host>
with the proxy upstream, exposure table and topology. Show all affected
files and the smallest rollout plan. Do not deploy or edit the mirror yet.
```

A plan should name the current state, desired state, owner, window, affected clients, rollback trigger and recovery procedure. For an access-path change require a tested alternative route. Changing a gateway needs its own scope. If approved, check the baseline again, validate syntax, change one target, verify a client request and stop before expanding. Record the observed result, including a rollback, in the affected cards and sanitized mirrors.

## Prepare a GPU worker

```text
Read gpu-server-setup for <site>/<host>. Limit this pass to reviewing
existing facts and proposing the next diagnostic gate. No package changes,
image pulls, container starts, power changes or reboots. List the permissions
and downtime needed to verify GPU access from Docker.
```

Separate a missing device from a missing driver and a container runtime problem. After approval, verify the host driver first, then that an authorized test container sees every expected GPU. A successful host utility alone is insufficient. Stop on a failed layer. Serving stacks, models, telemetry changes and power limits each need a decision. Reconcile the card and service mirrors after verification.

## Schedule a read-only check

Use an external scheduler that can start a fresh agent session in a trusted, reviewed checkout. This template does not install a job. Start with a supervised run on a single allowed target. Configure a restricted account, no write tools, no interactive authentication, no agent forwarding and a private report destination. Enforce the allowed remote commands outside the prompt. If the runner cannot enforce these constraints, keep the task supervised.

| Scheduler setting | Example policy |
|---|---|
| Trigger | Weekdays at 08:00 UTC, `0 8 * * 1-5` in a five-field UTC scheduler |
| Targets | Explicit allowlist of active cards, resolved before each run; fail closed on changes |
| Execution | One run at a time, one host at a time, five-minute job limit, no automatic repair |
| Delivery | Private channel, one redacted line per host, notify on failures or missing reports |

```text
Read AGENTS.md and server-healthcheck. Check only <approved site/host>.
Use only permitted checks. Do not request more privileges, modify files,
repair services or expand the target list. On an unexpected identity or
permission request, stop and report blocked. Include UTC time, evidence,
unchecked items and the next decision. Never include raw logs.
```

Test the failure path with a simulated denied action before enabling recurrence. The operator should receive a blocked report rather than a green status or silence. Revoke the runner's access and disable the schedule when retiring its target.
