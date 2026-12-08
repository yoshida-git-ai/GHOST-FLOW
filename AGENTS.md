# AGENTS.md — Development contract

## Mission

Build GHOST FLOW as a low-cost adaptive RPA platform, not a chatbot wrapper. Prefer reusable, testable workflows over repeated LLM inference.

## Mandatory rules

- Read README, ROADMAP, SECURITY and the relevant design documents before implementation.
- TypeScript, Manifest V3, local-first by default. No required API key for MVP.
- Do not implement arbitrary code evaluation (`eval`, `new Function`, remote script injection) or generic remote-command execution. Actions must have a bounded, packaged, documented implementation.
- Request minimum permissions and explicit origin authorization; never record credentials, MFA, session tokens or sensitive input values.
- Never send captured data to a cloud service without explicit authorization and configured policy.
- Use test fixtures with synthetic data only. Do not include real workplace identifiers, secrets, screenshots, logs or customer data in this public repository.
- Require approval for new skills and externally visible or state-changing actions; fail closed on mismatches. Do not report success without a verified postcondition.
- Persist state across service worker termination; avoid infinite retry, duplicate side effects and uncontrolled inference loops.
- Use deterministic code whenever possible; bound calls, tokens, retries and execution duration. If budget is unknown or exceeded, stop or use deterministic fallback.

## Workflow

1. Identify a concrete issue and acceptance criteria.
2. Check official documentation for relevant API behavior and constraints.
3. Implement the smallest independently testable increment.
4. Add tests for success, permission denied, changed DOM, cancellation, and sensitive-data exclusion as applicable.
5. Report changed files, tests actually executed, limitations, and remaining work.
6. Update docs when implementation differs from the design. Do not invent execution results.

## Completion criteria

Build and tests pass where available; security boundary and failure behavior are documented; no secret or production data is committed. If any check cannot be executed, say so explicitly. Do not mark a feature as implemented until verified.
