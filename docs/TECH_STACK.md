# Technology selection — 2026-12-08

See [ADR 0001](adr/0001-local-first-and-governed-workspace.md). The runtime and integration stack below are targets, not implemented features.

| Layer | Decision | Reason / gate |
|---|---|---|
| Runtime | Chrome MV3 / Side Panel | Browser-only initially; event-driven service worker; persist checkpoints for future jobs |
| Product build | WXT + TypeScript | Generated manifest, typed code, extension entrypoints; pin tested versions and lockfile at scaffold stage |
| Product UI | React + CSS (Tailwind optional) | State-driven panels; use CSS custom properties for luminous glass theme; avoid mandatory dependencies for a design spike |
| State | IndexedDB / Dexie (candidate) | Durable local procedure metadata; schema and deletion tests before adoption |
| Validation | Zod (candidate) | Strict bounded schemas; no remote executable flows |
| Testing | Vitest + Playwright (candidate) | Unit and browser regression tests; actual extension integration test required |
| L0/L1 | Packaged deterministic RPA | Independent from AI and Workspace |
| L2 | Chrome Prompt API / Gemini Nano | Feature detection; no mandatory model download or cloud fallback |
| L3/L4 | Gemini API or approved provider | Disabled by default, budget/authorization gate, separate credentials |
| NEXUS | Google official MCP | Agentic OAuth, admin governance, approval support; direct transport and possible managed host not yet selected |
| Google ADK / Workspace Studio | Deferred | Optional orchestration, not required for core Chrome extension |

## Prototype exception

`prototypes/awakening/` is a dependency-free MV3 UI spike (HTML/CSS/JS). It is intentionally separate from future WXT source; no npm installation, build, external scripts, host permissions, data capture or AI calls. Its design tokens, ghost icon and state contract can be ported to React. Do not treat this as the v0.1 product release.

## References
- https://wxt.dev/guide/essentials/entrypoints
- https://developer.chrome.com/docs/extensions/ai
- https://developer.chrome.com/docs/extensions/reference/api/sidePanel
