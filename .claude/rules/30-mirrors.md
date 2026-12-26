---
description: Host filesystem mirrors and controlled rollouts
paths:
  - "*/*/*/**"
---
# Configuration mirrors and rollout

This rule concerns files below a host card. Verify the absolute live path from the service manager or deployment manifest. Mirror the path without its leading slash. Keep a relative link from the host README. Never follow a symlink outside the authorized tree. Do not copy data files, backups, history, logs, weights or caches.

Redact before writing. Store only a `*.example` with placeholders for sensitive files. Describe where the operator supplies each secret without disclosing it. Never deploy a redacted example. Review staged and untracked files even when ignore patterns are present.

Before an approved rollout compare the current live file and service state with the expected baseline. Resolve unexpected drift with the owner. Prepare a protected restore point outside Git and verify recovery access before changing an access path. Validate syntax, preserve mode and ownership, and start with one approved host. Check the client-facing route as well as the process. Stop on failure; execute only pre-approved recovery steps. Confirm the resulting state before updating the mirror and record any remaining divergence.
