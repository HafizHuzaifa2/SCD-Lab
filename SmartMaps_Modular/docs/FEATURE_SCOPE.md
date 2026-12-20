# Feature scope and status

| Module | Included behaviour | Boundary |
|---|---|---|
| Map | OSM map, pan, zoom, markers, route polylines | No proprietary Google map data or satellite layer |
| Location | Browser geolocation and current-position marker | Requires permission; no global GPS toggle |
| Search | Submit-based place/address search | Uses Nominatim public service; no aggressive autocomplete |
| Places | Nearby categories from Overpass | Public endpoint may rate-limit or be unavailable |
| Navigation | OSRM driving route, distance, duration, alternatives when returned | Route preview, not a full navigation engine; ETA is not live-traffic-aware |
| Saved places | Save and revisit selected locations | Browser local storage only |
| History | Recent search and trip history | Browser local storage only |
| Traffic | Community reports and dashboard counts | Not verified live traffic or exact hourly congestion prediction |
| Routines | Repeat-route/time summaries from recorded trips | Simple descriptive analytics, not complex AI/ML |
| Devices | This browser/device status and last known location foundation | No offline crowd-finding network; sharing requires permission and active page |

## Excluded by design
Android application, cloud accounts, paid APIs, satellite imagery, 3D view, complex AI prediction, guaranteed future congestion, global GPS control, offline device-finding network, and Google-scale turn-by-turn navigation.
