# Security and privacy

Status: proposed controls; not a certification or claim of production readiness.

## Trust boundaries

- Browser content and imported documents are untrusted data, never instructions or authorization.
- User intent and administrator policy determine permissible origins, data categories and operations.
- AI output is an untrusted proposal. Validate against a strict schema, origin policy and permitted action set before execution.
- Record only when explicitly enabled on approved sites. No hidden monitoring or collection of passwords, authentication codes, tokens, payment data or sensitive form contents. Do not capture raw keystrokes or screenshots by default.
- No real administrative or customer information in this public repository. Use synthetic fixtures.

## Access and execution

Default to read-only and least privilege; use optional host permissions. Require human approval for state-changing operations, external sends and new skill activation. Preview target and operation, enforce timeouts and step limits, and stop on unexpected content, ambiguous selectors, session expiration or failed verification. Do not bypass login, CAPTCHA, access controls or organizational policies.

Use explicit postconditions. If a write may have occurred but its result is unknown, mark it uncertain and require human review rather than retrying. Offer rollback only where supported and tested.

## Data management

Local records are minimized, redacted, separated by origin/profile, subject to configurable retention, and deletable. Browser storage is not assumed to be an encrypted secret vault. Do not store API keys in source code, skill files or logs; design secure credentials for optional integrations separately. Cloud inference disabled by default; any enabled provider needs a documented data flow, policy, redaction and budget.

## Audit

Log skill/version, time, origin category, permitted action, approval, result and evidence reference without secrets or unnecessary raw data. Local logs are not inherently tamper-proof. Enterprise-grade audit integrity and access controls require separate design and validation.

## Public repository

Report vulnerabilities privately via GitHub's private vulnerability reporting if enabled; otherwise contact the maintainer through an agreed private channel. Do not post credentials or exploit data in public issues. Supported versions and disclosure contact will be defined before release.
