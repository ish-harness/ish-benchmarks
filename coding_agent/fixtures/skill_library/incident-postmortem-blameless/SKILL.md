---
name: incident-postmortem-blameless
description: Conduct blameless postmortems, 5 Whys causal analysis, timeline reconstruction, and corrective actions.
compatibility: python >= 3.10
metadata:
  category: operations
  tags: incident, postmortem, blameless, root-cause
---
# Blameless Incident Postmortem Standard
## Invariants:
1. Focus on system vulnerabilities and latent organizational gaps, never human operator error.
2. Document chronological timeline from first telemetry anomaly to final full mitigation.
3. Every identified root cause must have a concrete, assigned, ticketed corrective action item.
