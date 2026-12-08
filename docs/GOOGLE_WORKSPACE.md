# Google Workspace integration — NEXUS

Status: design only. [ADR 0001](adr/0001-local-first-and-governed-workspace.md) is normative for this integration.

Use official Google Workspace MCP for external agentic access; do not automate the Google service DOM to evade restrictions. Start with sandbox read-only Sheets, subject to tool availability; then consider Drive, Docs, Gmail drafts and Calendar. No automatic sends, writes or administrative actions. Exact target and impact must be previewed and approved. Workspace Studio is optional and unverified.

The Google Cloud project, agentic OAuth client, scopes, approval UI, transport and tenant administrator settings are independent of the Gemini model adapter. Verify whether direct extension MCP access is feasible; otherwise design an approved managed broker. No embedded client secret, API key, service account key or token in logs. Disconnection must delete connection-derived data. No persistence of Workspace content or Google Technical Information by default; see ADR for provenance and retention. Independently authored generic skill templates may remain only if they contain no prohibited derived information.

References: https://developers.google.com/workspace/guides/configure-mcp-servers ; https://developers.google.com/workspace/guides/quota-usage-tiers ; https://workspace.google.com/terms/ai-tools/
