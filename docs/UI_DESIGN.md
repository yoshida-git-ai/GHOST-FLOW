# UI design — GHOST FLOW control panel

A Chrome side panel is the primary interface. A restrained dark UI with muted cyan accents can express the GHOST identity; accessible contrast, clear labels, and an optional light theme are more important than ornamentation.

```text
GHOST FLOW / ADAPTIVE RPA PLATFORM
---------------------------------
MODE                 IDLE
OBSERVATION          OFF
ACTIVE JOB           NONE
CLOUD AI             DISABLED
---------------------------------
MEMORY
Recorded actions      128
Skill candidates        3
Approved skills         2
---------------------------------
ECONOMY
Model calls avoided     8 (estimated)
API spend today        ¥0 (example)
---------------------------------
[Start observation] [Stop] [Skills]
```

All numeric values above are mock data. In the actual product, unmeasured values must be marked unknown, not replaced with invented numbers.

## Views

- Overview: current mode, recording indicator, run status, stop button, permissions, budget.
- Observe: authorized origin, sanitized event preview, recording start/stop and delete.
- Skills: candidate review, parameters, test execution, approval and version history.
- Runs: step status, result, evidence, error reason, retry restrictions.
- Settings: origin allowlist, retention, model availability, budget and data controls.

## Safety and accessibility

Recording is visible and off by default. Destructive or external actions show exact target and consequences before approval. Do not communicate status by color alone. Provide keyboard navigation, readable text and clear error messages. Cancellation stops subsequent steps; completed external effects may require manual recovery.

## AWAKENING visual direction

Adopt an original minimalist retro arcade ghost as the identity: stepped silhouette, two rectangular eyes, no mouth or expressive facial details; translucent mint/cyan glass, restrained emissive edges, dark navy radial gradients, visible state ring, floating motion (disabled with reduced-motion). Preserve readable labels and visible keyboard focus. Distinguish simulation from live recording at all times. No fictional usage counters. The dependency-free prototype is in `prototypes/awakening/`.

## Approved visual reference

[Emissive retro ghost dashboard concept](assets/ghost-flow-ui-concept.png). This generated concept is a wide reference image, not a functional UI or a literal screenshot. The runnable side-panel prototype adapts its visual identity to a narrow viewport and retains honest simulation labels and controls.
