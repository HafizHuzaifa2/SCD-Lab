# SmartMaps — modular desktop web project

A free, desktop-web SmartMaps project inspired by common map workflows. It uses open community services and keeps each feature in its own module. It is not Google's proprietary source code or map database.

## Requirements
- Windows 10/11, macOS or Linux
- Node.js LTS (npm is included)
- Internet access for map tiles, search, nearby places and route services

## Quick start on Windows
1. Extract the ZIP completely.
2. Open the `SmartMaps_Modular` folder.
3. Double-click `START.bat`.
4. Keep the terminal window open. The app opens at `http://127.0.0.1:5173`.

## Start from VS Code / terminal
Open this folder in VS Code, then run:

```bash
npm install
npm run dev
```

Open the exact URL printed by Vite (normally `http://127.0.0.1:5173`). Stop the server with `Ctrl+C`.

## Features in this version
- OpenStreetMap interactive map with pan/zoom
- Browser current-location permission and map centering
- Place/address search using Nominatim
- Nearby food, fuel, health, shopping and ATM places using Overpass
- Driving route preview, distance, estimated duration and provider-returned alternatives using OSRM
- Saved places and recent searches in browser local storage
- Community traffic observations and a simple traffic dashboard
- Routine summaries based on trips recorded in this browser (history-based, not AI traffic prediction)
- Device dashboard foundation for this browser/device; location sharing requires browser permission
- Responsive desktop layout and readable, feature-based React components

## Important service limitations
- OpenStreetMap tiles, Nominatim, Overpass and the OSRM demo server are shared public services. They have fair-use policies, rate limits and no uptime guarantee. Avoid automated/high-volume requests.
- This project does not include a verified live-traffic feed. Traffic notes are user-submitted observations. Route ETAs are OSRM estimates and are not traffic-aware.
- Routine suggestions summarize this browser's recorded journeys; they do not predict congestion.
- Device location is only available when this app is open, the browser grants location permission, and the device can report it. This is not a crowd-sourced offline device network. Browsers may pause background tabs; a guaranteed 10-minute background tracking window cannot be promised.
- Satellite imagery, Google traffic data, Google Maps Platform APIs, full turn-by-turn voice navigation, 3D maps and complex AI prediction are intentionally excluded to keep the project free and feasible.
- Saved data stays in this browser's local storage. Clearing browser site data removes it. There is no cloud account sync in this desktop-only version.

## Troubleshooting: ERR_CONNECTION_REFUSED
This error means the browser cannot reach a running development server. It is not fixed by refreshing the page alone.
1. Run `START.bat` or `npm run dev` from this exact project folder.
2. Wait until the terminal says `Local: http://127.0.0.1:5173/`.
3. Keep that terminal window open. Closing it stops the server.
4. Open `http://127.0.0.1:5173/` (not a different port copied from an old run).
5. If port 5173 is already occupied, stop the other Vite process or use the new URL Vite prints.
6. If dependencies fail, run `npm install` again while connected to the internet.
7. If Node is missing, install Node.js LTS and restart VS Code/terminal.

## SCD structure
Each feature folder owns its components, service calls and (where needed) hooks. Shared UI and utilities live under `src/shared`. See `docs/SCD_ARCHITECTURE.md` and `docs/FEATURE_SCOPE.md`.
