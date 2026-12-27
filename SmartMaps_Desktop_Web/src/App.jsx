import React, { useEffect, useMemo, useRef, useState } from 'react';
import { MapContainer, TileLayer, Marker, Popup, Polyline, useMap } from 'react-leaflet';
import L from 'leaflet';
import {
  Search, LocateFixed, Bookmark, Clock3, Route as RouteIcon, MapPin, Plus, Minus,
  Navigation, Activity, Sparkles, AlertTriangle, X, Coffee, Fuel, HeartPulse,
  ShoppingBag, Banknote, Trash2, ArrowDownUp, RotateCcw, MapPinned, LoaderCircle
} from 'lucide-react';

const KARACHI = { lat: 24.8607, lon: 67.0011, label: 'Karachi, Pakistan' };
const NOMINATIM = 'https://nominatim.openstreetmap.org/search';
const OVERPASS = 'https://overpass-api.de/api/interpreter';
const OSRM = 'https://router.project-osrm.org/route/v1/driving';
const pinIcon = L.divIcon({ className: 'pin-wrap', html: '<div class="pin"><i></i></div>', iconSize: [26, 34], iconAnchor: [13, 32] });
const meIcon = L.divIcon({ className: 'me-wrap', html: '<div class="mepin"></div>', iconSize: [24, 24], iconAnchor: [12, 12] });

const read = (key, fallback = []) => {
  try { return JSON.parse(localStorage.getItem(`sm_${key}`) || 'null') ?? fallback; }
  catch { return fallback; }
};
const save = (key, value) => {
  try { localStorage.setItem(`sm_${key}`, JSON.stringify(value)); return true; }
  catch { return false; }
};
const normalisePlace = (place) => ({
  lat: Number(place.lat), lon: Number(place.lon ?? place.lng),
  label: place.label || place.name || place.display_name || 'Selected place',
  place_id: place.place_id || place.id || `${place.lat},${place.lon}`,
  display_name: place.display_name || place.label || place.name || 'Selected place'
});

const geocodeCache = new Map();
let lastGeocodeRequestAt = 0;
async function geocode(query, signal) {
  const cacheKey = query.trim().toLowerCase();
  if (geocodeCache.has(cacheKey)) return geocodeCache.get(cacheKey);
  const wait = Math.max(0, 1100 - (Date.now() - lastGeocodeRequestAt));
  if (wait) await new Promise((resolve, reject) => {
    const timer = setTimeout(resolve, wait);
    signal?.addEventListener('abort', () => { clearTimeout(timer); reject(new DOMException('Aborted', 'AbortError')); }, { once: true });
  });
  if (signal?.aborted) throw new DOMException('Aborted', 'AbortError');
  lastGeocodeRequestAt = Date.now();
  const url = new URL(NOMINATIM);
  url.searchParams.set('format', 'jsonv2');
  url.searchParams.set('limit', '6');
  url.searchParams.set('q', query);
  const response = await fetch(url, { signal, headers: { Accept: 'application/json' } });
  if (!response.ok) throw new Error(response.status === 429 ? 'Search limit reached. Please wait a moment and try again.' : 'Place search is temporarily unavailable.');
  const data = await response.json();
  const places = data.map(item => ({ ...item, lat: Number(item.lat), lon: Number(item.lon), label: item.display_name }));
  geocodeCache.set(cacheKey, places);
  return places;
}

let lastRouteRequestAt = 0;
async function getRoute(origin, destination, signal) {
  const wait = Math.max(0, 1100 - (Date.now() - lastRouteRequestAt));
  if (wait) await new Promise((resolve, reject) => {
    const timer = setTimeout(resolve, wait);
    signal?.addEventListener('abort', () => { clearTimeout(timer); reject(new DOMException('Aborted', 'AbortError')); }, { once: true });
  });
  if (signal?.aborted) throw new DOMException('Aborted', 'AbortError');
  lastRouteRequestAt = Date.now();
  const url = `${OSRM}/${origin.lon},${origin.lat};${destination.lon},${destination.lat}?overview=full&geometries=geojson&alternatives=true&steps=true`;
  const response = await fetch(url, { signal, headers: { Accept: 'application/json' } });
  if (!response.ok) throw new Error('Routing service is busy. Please try again shortly.');
  const data = await response.json();
  if (data.code !== 'Ok' || !data.routes?.length) throw new Error(data.message || 'No drivable route was found between these locations.');
  return data.routes;
}

async function getNearby(lat, lon, category, signal) {
  const filters = {
    all: '[name]', food: '[amenity~"restaurant|cafe|fast_food"]', fuel: '[amenity="fuel"]',
    health: '[amenity~"hospital|clinic|pharmacy"]', shopping: '[shop]', atm: '[amenity="atm"]'
  };
  const filter = filters[category] || filters.all;
  const query = `[out:json][timeout:22];(node(around:1400,${lat},${lon})${filter};way(around:1400,${lat},${lon})${filter};relation(around:1400,${lat},${lon})${filter};);out center tags 60;`;
  const response = await fetch(OVERPASS, { method: 'POST', body: query, signal, headers: { 'Content-Type': 'text/plain;charset=UTF-8' } });
  if (!response.ok) throw new Error('Nearby places service is busy. Please retry in a little while.');
  const data = await response.json();
  return (data.elements || []).map(item => ({
    id: `${item.type}${item.id}`, name: item.tags?.name || item.tags?.brand || 'Unnamed place',
    lat: Number(item.lat ?? item.center?.lat), lon: Number(item.lon ?? item.center?.lon),
    kind: item.tags?.amenity || item.tags?.shop || item.tags?.leisure || 'Place'
  })).filter(item => Number.isFinite(item.lat) && Number.isFinite(item.lon));
}

function MapCamera({ center, route }) {
  const map = useMap();
  useEffect(() => {
    if (route?.geometry?.coordinates?.length) {
      const bounds = L.latLngBounds(route.geometry.coordinates.map(([lon, lat]) => [lat, lon]));
      map.fitBounds(bounds, { padding: [55, 55], maxZoom: 15 });
    } else if (center) map.flyTo([center.lat, center.lon], 14, { duration: 0.65 });
  }, [center, route, map]);
  return null;
}

function App() {
  const [center, setCenter] = useState(KARACHI);
  const [userLocation, setUserLocation] = useState(null);
  const [searchText, setSearchText] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [originText, setOriginText] = useState('');
  const [destinationText, setDestinationText] = useState('');
  const [origin, setOrigin] = useState(null);
  const [destination, setDestination] = useState(null);
  const [nearbyPlaces, setNearbyPlaces] = useState([]);
  const [category, setCategory] = useState('all');
  const [routeOptions, setRouteOptions] = useState([]);
  const [selectedRoute, setSelectedRoute] = useState(0);
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState('Ready to explore');
  const [modalOpen, setModalOpen] = useState(false);
  const [reportPlace, setReportPlace] = useState('');
  const [trafficLevel, setTrafficLevel] = useState('Heavy');
  const [savedPlaces, setSavedPlaces] = useState(() => read('saved'));
  const [history, setHistory] = useState(() => read('history'));
  const [reports, setReports] = useState(() => read('reports'));
  const [trips, setTrips] = useState(() => read('trips'));
  const [online, setOnline] = useState(navigator.onLine);
  const searchController = useRef(null);
  const nearbyController = useRef(null);
  const routeController = useRef(null);
  const searchSequence = useRef(0);
  const currentRoute = routeOptions[selectedRoute];
  const routeCoordinates = currentRoute?.geometry?.coordinates?.map(([lon, lat]) => [lat, lon]) || [];

  useEffect(() => {
    const onlineHandler = () => setOnline(true);
    const offlineHandler = () => setOnline(false);
    window.addEventListener('online', onlineHandler);
    window.addEventListener('offline', offlineHandler);
    return () => {
      window.removeEventListener('online', onlineHandler);
      window.removeEventListener('offline', offlineHandler);
      searchController.current?.abort(); nearbyController.current?.abort(); routeController.current?.abort();
    };
  }, []);

  const routine = useMemo(() => {
    if (!trips.length) return 'Record a few journeys to see your most repeated destinations.';
    const counts = {};
    trips.forEach(trip => { const key = `${trip.label} · around ${trip.hour}:00`; counts[key] = (counts[key] || 0) + 1; });
    const top = Object.entries(counts).sort((a, b) => b[1] - a[1])[0];
    return `Most repeated: ${top[0]} (${top[1]} recorded trips). This is based on your saved history, not a traffic forecast.`;
  }, [trips]);

  const changeSearchText = (value) => {
    searchController.current?.abort(); searchSequence.current += 1; setBusy(false);
    routeController.current?.abort();
    setSearchText(value); setSearchResults([]); setDestination(null); setDestinationText(''); setRouteOptions([]); setSelectedRoute(0);
  };

  const editRoutePoint = (which, value) => {
    routeController.current?.abort(); setBusy(false); setRouteOptions([]); setSelectedRoute(0);
    if (which === 'origin') { setOriginText(value); setOrigin(null); }
    else { setDestinationText(value); setDestination(null); }
  };

  const clearSearch = () => {
    searchController.current?.abort(); nearbyController.current?.abort(); routeController.current?.abort();
    searchSequence.current += 1;
    setBusy(false); setSearchText(''); setSearchResults([]); setDestination(null); setDestinationText('');
    setRouteOptions([]); setSelectedRoute(0); setNearbyPlaces([]);
    setStatus('Search, selected destination and map results cleared.');
  };

  const clearRoute = () => {
    routeController.current?.abort();
    setBusy(false); setRouteOptions([]); setSelectedRoute(0);
    setStatus('Route cleared. Your selected locations are still available.');
  };

  const chooseSearchResult = (place) => {
    routeController.current?.abort(); nearbyController.current?.abort(); setBusy(false); setNearbyPlaces([]);
    const selected = normalisePlace(place);
    if (!Number.isFinite(selected.lat) || !Number.isFinite(selected.lon)) {
      setStatus('This search result does not contain usable coordinates.'); return;
    }
    setDestination(selected); setDestinationText(selected.label); setCenter(selected);
    setRouteOptions([]); setSelectedRoute(0); setNearbyPlaces([]);
    setStatus('Destination selected. Set a start point and find a route.');
  };

  const runSearch = async (event, overrideQuery) => {
    event?.preventDefault?.();
    const query = (overrideQuery ?? searchText).trim();
    if (overrideQuery !== undefined) setSearchText(query);
    if (!query) { setStatus('Enter a place or address to search.'); return; }
    searchController.current?.abort();
    const controller = new AbortController(); searchController.current = controller;
    const sequence = ++searchSequence.current;
    routeController.current?.abort(); nearbyController.current?.abort(); setNearbyPlaces([]);
    setSearchResults([]); setDestination(null); setDestinationText(''); setRouteOptions([]); setSelectedRoute(0);
    setBusy(true); setStatus('Searching places…');
    try {
      const found = await geocode(query, controller.signal);
      if (sequence !== searchSequence.current) return;
      setSearchResults(found);
      if (!found.length) setStatus('No matching places found. Try a more specific name or address.');
      else {
        const nextHistory = [query, ...history.filter(item => item.toLowerCase() !== query.toLowerCase())].slice(0, 12);
        setHistory(nextHistory); save('history', nextHistory);
        setStatus(`${found.length} results found. Select one to use it as your destination.`);
      }
    } catch (error) {
      if (error.name !== 'AbortError') setStatus(error.message || 'Search failed. Please retry.');
    } finally { if (sequence === searchSequence.current) setBusy(false); }
  };

  const useMyLocation = () => {
    if (!navigator.geolocation) { setStatus('This browser does not support location services.'); return; }
    setBusy(true); setStatus('Waiting for browser location permission…');
    navigator.geolocation.getCurrentPosition(position => {
      const point = { lat: position.coords.latitude, lon: position.coords.longitude, label: 'My current location' };
      routeController.current?.abort(); nearbyController.current?.abort(); setNearbyPlaces([]); setRouteOptions([]); setSelectedRoute(0);
      setUserLocation(point); setOrigin(point); setOriginText(point.label); setCenter(point);
      setBusy(false); setStatus('Current location set as the route start.');
    }, error => {
      setBusy(false);
      setStatus(error.code === 1 ? 'Location permission denied. Allow location access in browser settings.' : 'Could not get your location. Check GPS and browser permissions.');
    }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 30000 });
  };

  const resolveRoutePoint = async (textValue, selectedPoint, label, signal) => {
    if (selectedPoint && textValue.trim() === selectedPoint.label) return selectedPoint;
    const query = textValue.trim();
    if (!query) throw new Error(`Enter a ${label.toLowerCase()} location first.`);
    const results = await geocode(query, signal);
    if (!results.length) throw new Error(`Could not find the ${label.toLowerCase()} location: ${query}`);
    return normalisePlace(results[0]);
  };

  const findRoute = async (event) => {
    event?.preventDefault();
    routeController.current?.abort(); nearbyController.current?.abort(); searchController.current?.abort(); searchSequence.current += 1;
    setNearbyPlaces([]); setSearchResults([]);
    const controller = new AbortController(); routeController.current = controller;
    setBusy(true); setStatus('Finding route…');
    try {
      const start = await resolveRoutePoint(originText, origin, 'Start', controller.signal);
      const end = await resolveRoutePoint(destinationText, destination, 'Destination', controller.signal);
      if (controller.signal.aborted) return;
      if (Math.abs(start.lat - end.lat) < 0.00001 && Math.abs(start.lon - end.lon) < 0.00001) throw new Error('Start and destination are the same location.');
      setOrigin(start); setDestination(end); setOriginText(start.label); setDestinationText(end.label);
      const foundRoutes = await getRoute(start, end, controller.signal);
      if (controller.signal.aborted) return;
      setRouteOptions(foundRoutes); setSelectedRoute(0); setCenter(start); setNearbyPlaces([]);
      const nextTrips = [{ label: end.label, hour: new Date().getHours() }, ...trips].slice(0, 100);
      setTrips(nextTrips); save('trips', nextTrips);
      setStatus(`${foundRoutes.length} driving route option(s) found.`);
    } catch (error) {
      if (error.name !== 'AbortError') setStatus(error.message || 'Could not calculate route.');
    } finally { if (!controller.signal.aborted) setBusy(false); }
  };

  const swapLocations = () => {
    routeController.current?.abort(); setBusy(false);
    setOrigin(destination); setDestination(origin);
    setOriginText(destinationText); setDestinationText(originText);
    setRouteOptions([]); setSelectedRoute(0); setStatus('Start and destination swapped. Find route again.');
  };

  const findNearby = async (nextCategory = category) => {
    const point = userLocation || center;
    routeController.current?.abort(); setRouteOptions([]); setSelectedRoute(0);
    searchController.current?.abort(); searchSequence.current += 1; setSearchResults([]);
    nearbyController.current?.abort();
    const controller = new AbortController(); nearbyController.current = controller;
    setCategory(nextCategory); setBusy(true); setStatus('Finding nearby places…');
    try {
      const places = await getNearby(point.lat, point.lon, nextCategory, controller.signal);
      if (controller.signal.aborted) return;
      setNearbyPlaces(places); setSearchResults([]);
      setStatus(`${places.length} nearby places found within about 1.4 km.`);
    } catch (error) {
      if (error.name !== 'AbortError') setStatus(error.message || 'Nearby search failed.');
    } finally { if (!controller.signal.aborted) setBusy(false); }
  };

  const savePlace = () => {
    const point = destination || (searchResults[0] ? normalisePlace(searchResults[0]) : null);
    if (!point) { setStatus('Select a destination before saving a place.'); return; }
    const next = [point, ...savedPlaces.filter(item => item.label !== point.label)].slice(0, 100);
    setSavedPlaces(next); save('saved', next); setStatus('Place saved in this browser.');
  };

  const removeSaved = (place) => {
    const next = savedPlaces.filter(item => item.label !== place.label);
    setSavedPlaces(next); save('saved', next); setStatus('Saved place removed.');
  };

  const selectSaved = (place) => {
    const point = normalisePlace(place);
    setDestination(point); setDestinationText(point.label); setCenter(point);
    setRouteOptions([]); setSelectedRoute(0); setStatus('Saved place loaded as destination.');
  };

  const addTrafficReport = (event) => {
    event.preventDefault();
    if (!reportPlace.trim()) return;
    const next = [{ id: Date.now(), place: reportPlace.trim(), level: trafficLevel, at: Date.now() }, ...reports].slice(0, 40);
    setReports(next); save('reports', next); setReportPlace(''); setModalOpen(false);
    setStatus('Community traffic observation saved locally.');
  };

  const clearHistory = () => { setHistory([]); save('history', []); setStatus('Recent searches cleared.'); };

  return (
    <div className="shell">
      <aside className="sidebar">
        <div className="brand"><div className="brand-icon"><Navigation /></div><div><b>smartmaps<span>.</span></b><small>EXPLORE SMARTER</small></div></div>

        <form className="search" onSubmit={runSearch}>
          <Search size={17} />
          <input value={searchText} onChange={event => changeSearchText(event.target.value)} placeholder="Search places or addresses" aria-label="Search places" />
          {(searchText || searchResults.length > 0) && <button type="button" className="search-clear" title="Clear search" onClick={clearSearch}><X size={15} /></button>}
          <button type="submit" disabled={busy} title="Search"><Search size={16} /></button>
        </form>
        {searchResults.length > 0 && <div className="results">
          <div className="results-head"><b>{searchResults.length} search results</b><button type="button" onClick={() => { setSearchResults([]); setStatus('Search results hidden. Selected destination is unchanged.'); }}>Hide</button></div>
          {searchResults.map((place, index) => <button type="button" key={place.place_id || index} className={destination?.place_id === place.place_id ? 'selected-result' : ''} onClick={() => chooseSearchResult(place)}><MapPin size={15} /><span>{place.display_name}</span></button>)}
        </div>}

        <section><label>QUICK ACTIONS</label><div className="quick">
          <button type="button" onClick={useMyLocation} disabled={busy}><LocateFixed />My location</button>
          <button type="button" onClick={savePlace} disabled={!destination}><Bookmark />Save place</button>
        </div></section>

        <section><label>EXPLORE NEARBY</label><div className="cats">
          {[["all", "Nearby", MapPin], ["food", "Food", Coffee], ["fuel", "Fuel", Fuel], ["health", "Health", HeartPulse], ["shopping", "Shopping", ShoppingBag], ["atm", "ATMs", Banknote]].map(([id, title, Icon]) => <button type="button" className={category === id ? 'active' : ''} key={id} onClick={() => findNearby(id)} disabled={busy}><Icon size={16} />{title}</button>)}
        </div>{nearbyPlaces.length > 0 && <button className="clear-nearby" type="button" onClick={() => { nearbyController.current?.abort(); setBusy(false); setNearbyPlaces([]); setStatus('Nearby results cleared.'); }}>Clear nearby results</button>}</section>

        <section className="routebox">
          <label>PLAN A ROUTE</label>
          <form className="route-form" onSubmit={findRoute}>
            <div className="route-field"><i className="green-dot" /><span>START</span><input value={originText} onChange={event => editRoutePoint('origin', event.target.value)} placeholder="e.g. Gulshan-e-Iqbal, Karachi" /></div>
            <button type="button" className="swap-route" onClick={swapLocations} title="Swap start and destination"><ArrowDownUp size={15} /></button>
            <div className="route-field"><i className="orange-dot" /><span>DESTINATION</span><input value={destinationText} onChange={event => editRoutePoint('destination', event.target.value)} placeholder="e.g. Clifton, Karachi" /></div>
            <div className="route-buttons"><button className="primary" type="submit" disabled={busy}><RouteIcon size={16} /> Find driving route</button><button type="button" className="route-reset" onClick={() => { setOrigin(userLocation || null); setOriginText(userLocation?.label || ''); setDestination(null); setDestinationText(''); clearRoute(); }}>Reset</button></div>
          </form>
          {currentRoute && <div className="route-stats"><b>{(currentRoute.distance / 1000).toFixed(1)} km</b><b>{Math.round(currentRoute.duration / 60)} min est.</b><button type="button" onClick={clearRoute}>Clear route</button></div>}
          {routeOptions.length > 1 && <div className="route-options-inline">{routeOptions.map((item, index) => <button type="button" key={index} className={selectedRoute === index ? 'chosen' : ''} onClick={() => setSelectedRoute(index)}>Route {index + 1} · {(item.distance / 1000).toFixed(1)} km</button>)}</div>}
        </section>

        <section><label>SAVED PLACES <em>{savedPlaces.length}</em></label>
          {savedPlaces.length ? savedPlaces.slice(0, 8).map((place, index) => <div className="saved-row" key={`${place.label}-${index}`}><button className="listitem" type="button" onClick={() => selectSaved(place)}><Bookmark size={14} /><span>{place.label}</span></button><button className="tiny-remove" type="button" title="Remove saved place" onClick={() => removeSaved(place)}><X size={13} /></button></div>) : <p className="empty">Saved places appear here.</p>}
        </section>

        <section><label>RECENT SEARCHES <button className="label-action" type="button" onClick={clearHistory} disabled={!history.length}>Clear</button></label>
          {history.slice(0, 5).map((item, index) => <button className="listitem" type="button" key={`${item}-${index}`} onClick={() => runSearch(null, item)}><Clock3 size={14} /><span>{item}</span></button>)}
          {!history.length && <p className="empty">Your recent searches appear here.</p>}
        </section>

        <section className="traffic"><label>COMMUNITY TRAFFIC NOTES</label><p>Observations are user-submitted, not a verified live traffic feed.</p><button className="outline" type="button" onClick={() => setModalOpen(true)}>＋ Add observation</button>
          {reports.slice(0, 3).map(report => <div className="report" key={report.id}><b>{report.place}</b><span>{report.level} · {new Date(report.at).toLocaleString()}</span></div>)}
        </section>
        <footer><i /> Map services available when online <small>v2.1</small></footer>
      </aside>

      <main>
        <header><div><span>Explore</span><b>/</b><strong>Map</strong></div><div className="online"><i className={online ? '' : 'off'} />{online ? 'Online' : 'Offline'}<span>SM</span></div></header>
        <div className="mapwrap">
          <MapContainer center={[center.lat, center.lon]} zoom={12} zoomControl={false} className="map">
            <MapCamera center={center} route={currentRoute} />
            <TileLayer attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors' url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
            {userLocation && <Marker position={[userLocation.lat, userLocation.lon]} icon={meIcon}><Popup>My current location</Popup></Marker>}
            {origin && <Marker position={[origin.lat, origin.lon]} icon={meIcon}><Popup><b>Start</b><br />{origin.label}</Popup></Marker>}
            {destination && <Marker position={[destination.lat, destination.lon]} icon={pinIcon}><Popup><b>Destination</b><br />{destination.label}</Popup></Marker>}
            {nearbyPlaces.map(place => <Marker key={place.id} position={[place.lat, place.lon]} icon={pinIcon}><Popup><b>{place.name}</b><br />{place.kind}<br /><button type="button" className="popup-action" onClick={() => chooseSearchResult(place)}>Set as destination</button></Popup></Marker>)}
            {routeOptions.filter((_, index) => index !== selectedRoute).map((item, index) => <Polyline key={`alt-${index}`} positions={item.geometry.coordinates.map(([lon, lat]) => [lat, lon])} pathOptions={{ color: '#a8b6c8', weight: 4, dashArray: '7 8' }} />)}
            {routeCoordinates.length > 0 && <Polyline positions={routeCoordinates} pathOptions={{ color: '#246de5', weight: 6, opacity: 0.9 }} />}
          </MapContainer>
          <div className="maplabel"><MapPin size={15} />SmartMaps <small>· OpenStreetMap</small></div>
          <div className="maptools"><button type="button" onClick={useMyLocation} title="My location"><LocateFixed /></button><button type="button" onClick={() => document.querySelector('.leaflet-control-zoom-in')?.click()} title="Zoom in"><Plus /></button><button type="button" onClick={() => document.querySelector('.leaflet-control-zoom-out')?.click()} title="Zoom out"><Minus /></button><button type="button" onClick={() => { setCenter(KARACHI); setStatus('Map returned to Karachi view.'); }} title="Reset map"><RotateCcw /></button></div>
          {busy && <div className="map-loading"><LoaderCircle size={16} /> Working…</div>}
          <small className="attrib">Map data © OpenStreetMap contributors</small>
        </div>
        <div className="cards">
          <article><i className="blue"><Navigation /></i><div><small>YOUR LOCATION</small><b>{userLocation ? 'Location available' : 'Location not set'}</b><span>{userLocation ? `${userLocation.lat.toFixed(4)}, ${userLocation.lon.toFixed(4)}` : 'Use My location to get started'}</span></div></article>
          <article><i className="purple"><RouteIcon /></i><div><small>ROUTE PLANNER</small><b>{currentRoute ? `${(currentRoute.distance / 1000).toFixed(1)} km · ${Math.round(currentRoute.duration / 60)} min` : 'Ready for your journey'}</b><span>OSRM driving estimate · not live traffic</span></div></article>
          <article><i className="amber"><Activity /></i><div><small>TRAFFIC NOTES</small><b>{reports.length} community observations</b><span>Not a live traffic feed</span></div></article>
          <article><i className="green"><Sparkles /></i><div><small>SMART ROUTINE</small><b>{trips.length ? `${trips.length} trips recorded` : 'Learning starts with trips'}</b><span>{routine}</span></div></article>
        </div>
        <div className="status"><i />{status}<span>Free community map services · No paid API key</span></div>
      </main>

      {modalOpen && <div className="overlay" onMouseDown={event => event.target === event.currentTarget && setModalOpen(false)}><form className="modal" onSubmit={addTrafficReport}>
        <button type="button" className="close" onClick={() => setModalOpen(false)}><X /></button><div className="warn"><AlertTriangle /></div><h2>Share a traffic observation</h2><p>This is a community note, not a verified live traffic reading.</p>
        <label>Location<input autoFocus value={reportPlace} onChange={event => setReportPlace(event.target.value)} placeholder="e.g. Hassan Square, Karachi" required /></label>
        <label>Traffic level<select value={trafficLevel} onChange={event => setTrafficLevel(event.target.value)}><option>Light</option><option>Moderate</option><option>Heavy</option><option>Blocked</option></select></label>
        <button className="primary" type="submit">Save observation</button>
      </form></div>}
    </div>
  );
}

export default App;
