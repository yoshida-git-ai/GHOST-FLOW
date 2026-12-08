# Cognitive engine — AI on demand

| Level | Method | Model fee |
|---|---|---|
| L0 | Verified reusable skill | None |
| L1 | Deterministic rules / pattern matching | None |
| L2 | Optional on-device model such as Gemini Nano | No per-call cloud model fee |
| L3 | Optional lightweight cloud model | Metered |
| L4 | Optional higher-capability cloud model | Metered |

The policy engine selects the cheapest permitted method capable of meeting task requirements. If a verified skill does not match, stop or propose a change; do not blindly escalate on an uncertain write. If local inference is unavailable, keep deterministic features usable. Cloud inference is opt-in, separately authorized and budgeted. AI proposes; deterministic checks and human approvals authorize execution.

## Cost control

Set per-task, daily and monthly limits on tokens, calls, retries and spend. Set cloud limits to zero by default. Check budget before every request; record actual usage when available. Stop at the limit. Avoid re-sending full logs and screen contents. Cache only safe, versioned results.

Illustrative example: 100 equivalent tasks, each requiring one cloud inference without reuse. With a validated reusable skill, one initial inference and 99 model-free executions would avoid 99 calls under those assumptions. Real results depend on skill stability, verification, input sizes and pricing. This is not a measured result.

## Model adapter

Define capability availability, sanitized request, structured response, estimated cost, cancellation and usage accounting. Do not bind the core runtime to one vendor. Gemini Nano support depends on current Chrome APIs, hardware, model download and managed-browser policy. Gemini API is separate from a Workspace subscription unless the relevant contract expressly includes it.

References: [Chrome extensions and AI](https://developer.chrome.com/docs/extensions/ai), [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing).

## Review update

Workspace requests and infrastructure costs are separate from inference charges. No automatic cloud fallback, no remote executable flow generation, and no persistence of Workspace-derived information by default. See [ADR 0001](adr/0001-local-first-and-governed-workspace.md).
