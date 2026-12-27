SMARTMAPS DESKTOP WEB — QUICK START (VERSION 2.1)

1. Extract this ZIP fully to a simple folder path, for example C:\\Projects\\SmartMaps_Desktop_Web.
2. Install Node.js LTS if it is not already installed: https://nodejs.org/
3. Double-click START.bat. The script installs the project dependencies and starts the local website.
4. The app opens at http://127.0.0.1:5173. Keep the terminal window open while using it. Press Ctrl+C to stop the server.

ROUTE PLANNER
- You can enter a start location and a destination manually, then click Find driving route.
- You can also click My location to use your browser-approved current location as the start.
- Select a search result to fill the destination automatically.
- Use the swap icon to reverse start/destination, Reset to clear the planner, and Clear route to remove only the drawn route.

SEARCH AND MAP
- Search is submitted when you press Enter or click the search button; it does not send autocomplete requests.
- Select a result to place its destination marker. The X clears the query, results, selected destination, nearby results and route.
- Saved places and recent searches are stored in this browser's local storage. They are not synced between browsers or computers.
- Nearby categories use OpenStreetMap/Overpass data around the map's current location or your GPS location.

FREE SERVICES AND LIMITATIONS
- Map tiles: OpenStreetMap. Place lookup: Nominatim. Nearby places: Overpass API. Driving routes: OSRM demo server.
- Internet is required. These public community endpoints have usage limits, may be temporarily unavailable, and do not provide an uptime guarantee.
- Nominatim is deliberately used for user-submitted searches only. The app does not implement autocomplete and waits between uncached geocoding requests. Read and follow the official policy: https://operations.osmfoundation.org/policies/nominatim/
- OSRM route times are estimates and are not based on live traffic. Public demo routing is best-effort and not for heavy or commercial traffic: https://github-wiki-see.page/m/Project-OSRM/osrm-backend/wiki/Demo-server
- Community traffic notes are user-submitted and are not verified live traffic data.
- This is a desktop-first web app, not an Android app. It has no account, cloud sync, offline navigation, satellite imagery, or turn-by-turn voice navigation.

If a public map service is temporarily busy, wait briefly and retry. Browser location works on localhost and secure (HTTPS) sites when permission is granted.
