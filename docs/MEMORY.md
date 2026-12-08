# Memory and skills

## Local data model

| Store | Purpose |
|---|---|
| events | Sanitized, opt-in action metadata with origin and timestamp |
| candidates | Repeated subsequences and proposed abstractions |
| skills | Versioned procedures, parameters, approval and validation state |
| runs | Job checkpoints, results, failure reasons and evidence references |
| preferences | Retention, allowed origins, budgets and UI settings |

Do not persist sensitive input values. Treat URLs with query parameters as potentially sensitive. Partition data by approved environment; expose retention and deletion controls.

## Skill lifecycle

Draft → reviewed → test-verified → approved → active → suspended or retired. Any revised version returns to review and validation. Preserve last verified version; recovery does not imply reversing external changes.

## Illustrative skill (synthetic read-only fixture)

```json
{
  "id": "read-demo-status",
  "version": 1,
  "state": "draft",
  "allowedOrigins": ["https://example.test"],
  "steps": [
    {
      "operation": "readText",
      "target": {"selector": "#status"},
      "expect": {"unique": true, "nonEmpty": true},
      "timeoutMs": 3000
    }
  ]
}
```

This is a schema sketch, not executable code. The runtime supports only a fixed action catalog, with validation and data-handling policy. No arbitrary JS. `example.test` is a synthetic placeholder.

## Pattern discovery

Normalize event sequences, find recurring patterns, separate variable parameters from stable steps and produce candidates. Start with deterministic sequence matching. Never assume recurrence implies user authorization. Evaluate precision on synthetic test scenarios; false positives remain suggestions.

## Verification

Prefer stable element identifiers and explicit assertions. If a selector resolves to multiple elements or a page changes, stop and request review. Record evidence without exposing sensitive data. A timeout after a write produces an uncertain result, not an automatic retry.

## Workspace boundary (2026-12-08)

The storage schema above is for authorized local non-Workspace data and independently authored procedural metadata. Workspace-sourced content, findings, technical information and derived candidates must not enter persistent memory by default. Track provenance; ambiguous provenance is denied. See [ADR 0001](adr/0001-local-first-and-governed-workspace.md) for retention, disconnect deletion, and prohibited uses.
