# Prototype validation — 2026-12-08

- `node --check` on panel.mjs and background.js: PASS.
- Chromium 144 + Playwright isolated page test (`UI_ONLY=1 CHROMIUM_PATH=/usr/bin/chromium python tests/test_awakening.py`): PASS. Start/stop, two synthetic events, clear, fresh initialization, unavailable local-AI fallback, no external HTTP requests from the page, no JS exceptions.
- Actual extension loading: NOT VERIFIED. Service worker was not observed in the test environment; local HTTP navigation was also blocked by administrator policy. The passing isolated UI test injects the shipped HTML/CSS/JS into a test page; it does not establish MV3 CSP, toolbar behavior, or actual Chrome side-panel integration. Run the default smoke test on a suitable browser and manually load unpacked before advancing to v0.1.
- Gemini inference, real capture/replay, persistent memory, OAuth, Google MCP, and Chrome Web Store review: NOT TESTED / not implemented.

- Retro ghost visual revision: isolated Chromium UI smoke test rerun, PASS. Actual MV3 startup remains unverified.
