---
description: Network topology and generated inventories
paths:
  - "*/README.md"
  - "README.md"
  - "fleet.yaml"
  - "network-map.html"
---
# Namespace topology and index

Follow `.agents/skills/server-discovery/references/namespace-card.md`. One top-level folder per site or administrative network. Reserve `docs`, `tests` and `rehearsal` for the template. The namespace must match its directory. Distinguish the primary gateway, shared WAN and each host's address.

Use the first Mermaid `graph LR` block under `## Topology`. Route ingress through its real gateway. Use a hexagon for a router, a rectangle beginning with the exact host label for a server, solid arrows for traffic and dotted arrows for jumps or tunnels. Label forwarded ports and list devices without cards in `### Network gear`. Keep administrative access distinct from application traffic.

Confirm changes from authorized probes or verified configuration. If required observations exceed scope, flag the gap instead of expanding access. Update endpoints, both sides of a cross-site link, port tables and related jump fields together. No inferred connectivity from a common subnet.

Keep one pair of `<!-- hosts:start -->` and `<!-- hosts:end -->` markers in the root and each namespace README. Run `make render` and `make check`. Review the generated diff, unresolved nodes and missing routes. The HTML embeds inventory data; restrict it like the cards.
