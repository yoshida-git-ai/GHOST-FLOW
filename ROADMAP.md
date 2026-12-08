# Roadmap

All versions are proposed milestones, not release promises. Phase 0 contains design only.

| Version | Codename | Scope | Exit criterion |
|---|---|---|---|
| v0.1 | AWAKENING | MV3 extension, side panel, opt-in capture on a test origin | Start/stop works; passwords and denied origins are excluded |
| v0.2 | MEMORY | IndexedDB, history, export/delete, schema migrations | Records survive restart; retention and deletion tests pass |
| v0.3 | REFLEX | Bounded skill schema, manual authoring, dry-run, replay | Synthetic workflow succeeds repeatedly with zero model calls |
| v0.4 | COGNITION | Optional local AI adapter | Availability check and non-AI fallback verified |
| v0.5 | INSTINCT | Repeated-pattern detection, skill proposals | Candidate reviewed, replayed and verified before activation |
| v0.6 | NEXUS | Optional Google Workspace adapters | Sandbox read-only integration, least-privilege OAuth |
| v0.7 | AUTONOMY | Event-driven task suggestions, budgets, approvals | Stop and budget enforcement verified |
| v0.8 | EVOLUTION | Failure classification, versioned skill improvements | Revisions tested before activation; previous version recoverable |
| v0.9 | GOVERNANCE | Managed configuration, audit export, policy tests | Organization-defined restrictions and audit behavior verified |
| v1.0 | GHOST | Integrated release candidate | Security review, distribution compliance, documented support and limitations |

## First sprint: v0.1

- Scaffold TypeScript project and MV3 manifest.
- Add a side panel with status and explicit recording controls.
- Create a synthetic web form fixture and allow only its origin for development.
- Capture click metadata and safe navigation; avoid recording typed values by default.
- Save a small sanitized event history; implement clear and stop.
- Add tests and instructions to load the unpacked extension.

Out of scope: production systems, cloud inference, unattended execution, arbitrary JS, external writes, desktop/OS automation.

## Metrics

Track verified task success, manual interventions, skill reuse, model calls per task, actual API cost where known, and estimated time saved with explicit baselines. Zero paid inference is the initial MVP target, not a guarantee of zero infrastructure cost.
