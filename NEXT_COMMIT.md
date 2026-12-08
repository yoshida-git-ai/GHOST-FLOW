# Next commit — Architecture review + Awakening UI spike

Commit message: `feat: add awakening prototype and retro ghost visual identity`

Copy the contents of this bundle into the repository root, preserving `docs/` and `prototypes/`. This also restores the six Phase 0 documentation paths referenced by the existing README (several were not found in GitHub). Existing README, AGENTS, ROADMAP, SECURITY, LICENSE and .gitignore are not overwritten by this bundle. ADR 0001 governs any conflicting prior design wording. All files contain synthetic or generic information only.

This is a v0.0.1 UI spike, not completion of v0.1. Before actual RPA: scaffold WXT/TypeScript, agree on an approved synthetic origin, implement opt-in capture and finite actions, verify behavior in Chrome. Before Workspace: verify MCP authentication, permissions, transport, tool coverage and data handling in a sandbox. Do not connect workplace data without approval.

Visual revision: the shipped SVG now uses an angular retro arcade ghost with two rectangular eyes and no mouth. The approved dashboard concept PNG is stored under `docs/assets/` as a design reference, not a screenshot of the running extension.
