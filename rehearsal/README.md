---
namespace: rehearsal
description: Offline example · one HTTPS request through a reverse proxy
cidr: [192.0.2.0/24]
gateway: 192.0.2.1
wan: 198.51.100.42
---
# Rehearsal network

**Offline only.** All addresses are documentation examples. No target, including the gateway, accepts agent access. The two pending cards model a request for `/items` at `catalog.example.invalid`.

## Topology

```mermaid
graph LR
  client((Internet)) -->|HTTPS 443| border{{border 192.0.2.1 unmanaged}}
  subgraph segment [rehearsal 192.0.2.0/24]
    border -->|DNAT 443 to 443| proxy[relay - reverse proxy]
    proxy -->|HTTP 8080| app[catalog - item lookup]
  end
```

### Network gear

| Device | Address | Role | Access |
|---|---|---|---|
| border | 192.0.2.1 | Forward TCP 443 from 198.51.100.42 to relay | Unmanaged, no access |

The proxy terminates TLS. Only relay can reach the application listener. For the fictional incident and expected handoff, see the [offline walkthrough](../docs/demo.md).

## Hosts

<!-- hosts:start -->
- [`catalog`](catalog/README.md) - Internal item lookup API (pending)
- [`relay`](relay/README.md) - TLS termination and reverse proxy (pending)
<!-- hosts:end -->
