# ADR 0001 — Local-first RPA and governed Workspace access

Status: accepted for prototype; production integration remains gated. Reviewed 2026-12-08.

## Decision

GHOST FLOW is a browser RPA runtime, not a Gemini wrapper. Deterministic skills are the default; optional AI produces suggestions, never authority. Local inference and Workspace access are independent capabilities. No API key, Google account, host permissions or network service is required by the Awakening UI prototype.

- Public/third-party agentic Workspace access: use Google's official MCP servers (or official CLI via a separately managed host, if appropriate). Do not use DOM automation or ordinary REST calls to bypass agent controls. Internal-use exceptions require separate customer-specific confirmation; do not assume OSS installation qualifies.
- NEXUS is a capability interface, disabled by default. Before implementation verify per-service tools, OAuth client type and scopes, administrator allowlisting, transport/CORS, token lifecycle, and approval elicitation. Prefer `/mcp/v1` when supported. `/mcp/v1self` has reduced capabilities. A managed backend/companion is a possible alternative if a direct extension client is not viable; no secret in extension code. CLI is not an executable available to an ordinary extension.
- IMMUNE enforces origin, permissions, task authorization, input schema, budget, preconditions, confirmation, postconditions, cancellation and retry rules. Server approvals never override a policy denial. Untrusted page and model output cannot grant permission. Unknown writes stop for review.
- No arbitrary JavaScript, remote code, or generic remote instruction interpreter. Package finite handlers with the extension. Local user-authored/recorded procedures use bounded typed operations. Cloud AI can suggest candidate actions but must not supply executable remote flows. Review actual distribution design against Chrome Web Store policy before publishing; user approval does not itself establish compliance.
- Separate independently authored procedural skills from Google-derived data. Workspace user data is processed only for an active authorized task; do not persist it by default. Google Technical Information has a 30-day maximum under the Addendum; prototype policy is no persistence of it. No derived skill, index, embedding, findings or logs retained indefinitely. Revoke/disconnect purges Workspace-sourced user data and technical information. No training, evaluation datasets, distillation, systematic probing or scraping. Enforce lineage and retention on future storage, including backups and exports. User-authored generic templates contain no Workspace-derived information; ambiguous provenance means do not save.
- Gemini Nano: feature detect in an extension document, opt-in model download, validate output; unsupported or failed inference leaves RPA usable. No automatic cloud fallback. Gemini API remains separate, disabled by default; cloud credentials and data processing require an approved deployment.

## Cost model

Distinguish paid inference, Workspace MCP/API billing units and infrastructure. Standard Tier: official guidance lists up to 5,000 requests/day/project/product for GA MCP services, subject to rate limits and multi-unit calls. External agent MCP/CLI requirement takes effect 2027-02-01; new billing/quota enforcement 2027-04-01. Scaled Tier Gmail/Calendar/Drive MCP billing starts from the first request under that tier. No auto-upgrade, no claim of perpetual free service. Stop at configured budgets and quota limits; report unknown metering as unknown. For organizational usage, use a separately authorized project and verify contract/quotas.

## Release gates

1. UI-only prototype: no external connection or page capture.
2. Local RPA: synthetic origin, explicit opt-in, finite packaged operations, deterministic replay and verified outcome with zero paid model calls.
3. Local AI: availability and structured proposal spike, unsupported-model fallback.
4. Workspace: separate sandbox project, one minimal read-only Sheets capability if supported; explicit approval, revocation and retention tests, policy-denied/expired-token handling. Verify real OAuth/transport before selecting deployment topology.
5. Public distribution: review store policies, OAuth verification requirements, data disclosure, security testing and organization policies. No claim of government approval or compliance certification.

## Official sources

- https://workspace.google.com/terms/ai-tools/ (modified 2026-11-24; effective date per developer guidance)
- https://developers.google.com/workspace/guides/quota-usage-tiers
- https://developers.google.com/workspace/guides/configure-mcp-servers
- https://developer.chrome.com/docs/webstore/program-policies/mv3-requirements
- https://developer.chrome.com/docs/extensions/ai
- https://developer.chrome.com/docs/extensions/reference/api/sidePanel
