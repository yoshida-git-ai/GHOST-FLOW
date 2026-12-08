# Awakening UI prototype 0.0.1

A standalone MV3 side-panel design spike. No production RPA, recording, durable memory, inference or Workspace access. Buttons simulate events in memory; reload clears them. The local AI button only probes availability (no model creation or download request).

## Load into Chrome

1. Open `chrome://extensions/` in Chrome 116+.
2. Enable Developer mode, select Load unpacked, choose this `prototypes/awakening` folder (the folder containing manifest.json).
3. Pin GHOST FLOW if desired and click its extension toolbar icon to open the side panel.
4. START DEMO → TEST EVENT → STOP DEMO → CLEAR / STOP. CHECK LOCAL AI displays availability when the browser exposes the Prompt API.

No npm install or API key required. The only manifest permission is `sidePanel`. The panel uses packaged CSS, JS and original SVG; no remote assets. The future product uses WXT/TypeScript; this spike is isolated intentionally.
