# Architecture

## Eight modules

| Module | Responsibility |
|---|---|
| SPECTRE | Opt-in observation; sanitized browser events |
| SYNAPSE | Repetition detection and candidate extraction |
| CORTEX | Policy-aware inference and planning |
| MEMORY | Local event, skill, execution and preference stores |
| INSTINCT | Versioned skill catalog and deterministic execution plans |
| SHELL | Packaged browser actions and optional API adapters |
| IMMUNE | Permission, data, budget, approval and verification gates |
| NEXUS | External service integrations |

## Runtime topology

```mermaid
flowchart TD
    U[Side panel / user] --> W[MV3 service worker / coordinator]
    P[Allowed page / content script] --> W
    W --> M[IndexedDB / local state]
    W --> I[IMMUNE / policy]
    I --> S[Packaged action handlers]
    S --> P
    I --> C[Optional AI adapter]
    I --> N[Optional Workspace adapter]
```

Service worker is event-driven, not a permanent process. Save job checkpoints and revalidate permissions and page state on resume. Browser must be running for browser-based execution; 24/7 external workers are outside initial scope.

## Proposed source layout

```text
src/
  spectre/  cortex/  memory/  synapse/
  instinct/ shell/   immune/  nexus/
  ui/       background/      content/
tests/
  fixtures/
manifest.json
package.json
```

Use TypeScript, MV3 and IndexedDB as starting choices. `chrome.storage` may hold small non-secret settings. The side panel can display recording, review and job controls. Choose tooling and test runner in v0.1.

## Execution contract

A skill is a constrained local configuration selecting packaged operations. No dynamic JS execution, generic interpreter for remote logic, or remotely delivered executable flows. Cloud AI may assist with analysis or candidate suggestions only; store-policy compliance must be reviewed before distribution. User review is not by itself a compliance exemption.

Each step has allowed origin, target, expected precondition, timeout and postcondition. Runtime checks authorization, budget and cancellation before each step. Unknown state stops execution. Write operations require explicit approval and duplicate-effect safeguards.

## References

- [MV3 overview](https://developer.chrome.com/docs/extensions/develop/migrate/what-is-mv3)
- [Service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle)
- [MV3 additional requirements](https://developer.chrome.com/docs/webstore/program-policies/mv3-requirements)

## Review update (2026-12-08)

[ADR 0001](adr/0001-local-first-and-governed-workspace.md) is normative: NEXUS uses official MCP for external agentic Workspace access; no bypass via REST or DOM. Separate AI provider from integration transport. WXT generates the product manifest; the dependency-free UI spike has its own manifest. See [technology selection](TECH_STACK.md).
