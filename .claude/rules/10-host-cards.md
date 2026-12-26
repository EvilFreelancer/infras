---
description: Host records and lifecycle
paths:
  - "*/*/README.md"
---
# Host cards and lifecycle

Use `.agents/skills/server-discovery/references/host-card.md` for required fields and tag vocabulary. One card per host at `<namespace>/<label>/README.md`. Keep a stable lowercase directory label. The first hostname is the verified system name. Record aliases separately in the same list. Do not treat aliases as authorization.

1. Start `pending`. Confirm placement with the owner when no CIDR or several CIDRs match. Collect once, require a complete capture and confirm the hostname before applying facts. Preserve the previous record when a probe loses a device or lacks permission; investigate the discrepancy first.
2. Compare discovery JSON to the card. Only apply the reviewed capture. Maintain description, tags, status, SSH, IP and jump manually. `jump` points to a different canonical card. No cycles. Include `password: null` only when `auth` includes password. Never store the value.
3. Keep `Host`, `Network`, `Ports`, `Users and access`, `Stacks` in that order. Include the evidence date, expected exposure and functional checks. Note intentional exceptions. Mark active only after identity, access, role and dependencies are verified. Distinguish legitimately absent attributes from unresolved requirements.
4. On a move, update all incoming jumps, diagram labels, links and both namespace records. Retire only on owner instruction. Keep the historical record marked `retired`, remove live routes and dependent jumps, and document the date and reason. Retirement does not decommission a machine.

Before finishing, follow `20-topology` and run `make render` and `make check`.
