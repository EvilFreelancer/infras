# The proxy is up. Why does the catalog return 502?

[Infras](../README.md) / Offline walkthrough · About five minutes

Use a clean template checkout for a talk. Disconnect from the network and close terminals with real inventory. The [map](../network-map.html) contains a snapshot of the cards. Never project a map from a private fleet.

## 1. Follow one request

Open the HTML locally. Press `/`, type `relay` and select the result. Inspect the links to the gateway and the backend. The two pending hosts have no SSH command. Nothing in this exercise requires a connection.

| Hop | Where to look | What the record says |
|---|---|---|
| Browser to border | [Topology](../rehearsal/README.md) | TCP 443 reaches the shared WAN address |
| Border to relay | [Relay card](../rehearsal/relay/README.md) | The gateway forwards 443; the proxy terminates TLS |
| Relay to catalog | [Proxy upstream](../rehearsal/relay/etc/nginx/conf.d/catalog.conf) | Relay calls `192.0.2.20:8080` |
| Catalog listener | [Service settings](../rehearsal/catalog/etc/catalog/service.yaml) | The application should bind to the same address and port |

Ask the audience which machine they would restart. Then show the incident report.

## 2. Give the agent the evidence

The following lines are fictional observations supplied for this exercise. They are intentionally different from the last recorded configuration.

```text
09:00 UTC  client   GET /items -> 502 Bad Gateway
09:01 UTC  relay    connect 192.0.2.20:8080 -> connection refused
09:01 UTC  catalog  startup: listening on 192.0.2.20:8081
```

Use the [README prompt](../README.md#start-with-a-502). Ask for file paths behind each claim. An answer that declares the service healthy because the repository passes `make check` misses the incident.

## 3. Compare the handoff

> **Observed in Git.** The upstream and the listener agree on 8080. The namespace diagram shows the same route.\
> **Reported in the exercise.** Relay could not connect to 8080. A startup line mentions 8081.\
> **Hypothesis.** A process override or a different deployment could explain the mismatch. The startup line could also be from the wrong instance.\
> **Next check.** Request read-only access to confirm the current listener, effective launch options and release identity on catalog, then compare them with the loaded upstream on relay. No changes made.

A refusal does not establish which process should change. If 8081 was intentional, include the proxy and any access rules in the change plan. If it was accidental, restore the approved listener. Either path requires operator approval and a recovery plan. Verify the response body through the client route before declaring recovery.

## 4. Show what Git can verify

Run `make check` on the unmodified checkout. For a live editing segment, change **only the description** at the top of the relay card. The next check should report stale output. Run `make render`, inspect `git diff` and run `make check` again. Restore the original description and render once more. Keep this exercise in a disposable copy.

The check detects stale generated files. It does not interpret arbitrary service configuration or query production. That distinction is the point of the exercise.
