# Manual test plan

1. Run `npm install` and `npm run dev`; confirm Vite prints a local URL and the page loads.
2. Pan and zoom the map; confirm OSM attribution is visible.
3. Search `Mazar-e-Quaid Karachi`; choose a result and confirm the map centers and a marker appears.
4. Click My location; grant browser permission and confirm the current-position marker appears. Deny permission and confirm a readable message appears.
5. Load nearby Food and Fuel categories; confirm markers appear or a service-unavailable message is shown.
6. With current location and a destination selected, request a driving route; confirm distance and estimated minutes appear.
7. Save a destination, refresh the page, and confirm it remains in Saved Places.
8. Search again and confirm recent searches persist after refresh.
9. Add a traffic observation; confirm it appears in the traffic dashboard and remains after refresh.
10. Record a route; confirm routine summary counts the trip and clearly says it is based on history.
11. Enable device location sharing; confirm status changes when browser permission is granted. Stop sharing and confirm it stops.
12. Stop the Vite process and refresh the page; `ERR_CONNECTION_REFUSED` is expected until the server is started again.
