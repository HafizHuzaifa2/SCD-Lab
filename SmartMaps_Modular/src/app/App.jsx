import { useEffect, useMemo, useState } from 'react';
import { Activity, MapPin, Navigation, Route } from 'lucide-react';
import Sidebar from './Sidebar';
import MapView from '../features/map/components/MapView';
import RoutineSummary from '../features/routines/components/RoutineSummary';
import TrafficReportModal from '../features/traffic/components/TrafficReportModal';
import StatusBar from '../shared/components/StatusBar';
import { DEFAULT_CENTER } from '../shared/constants/map';
import { readStorage } from '../shared/utils/storage';
import { searchPlaces } from '../features/search/services/searchService';
import { fetchNearbyPlaces } from '../features/places/services/placesService';
import { getDrivingRoutes } from '../features/navigation/services/routingService';
import { useBrowserLocation } from '../features/location/hooks/useBrowserLocation';
import { getSavedPlaces, savePlace } from '../features/saved/services/savedRepository';
import { getSearchHistory, getTripHistory, recordSearch, recordTrip } from '../features/history/services/historyRepository';
import { addTrafficReport, getTrafficReports } from '../features/traffic/services/trafficRepository';
import { getDeviceRecord, updateDeviceRecord } from '../features/devices/services/deviceRepository';

export default function App() {
  const [center, setCenter] = useState(DEFAULT_CENTER);
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [nearby, setNearby] = useState([]);
  const [category, setCategory] = useState('all');
  const [destination, setDestination] = useState(null);
  const [routes, setRoutes] = useState([]);
  const [selectedRoute, setSelectedRoute] = useState(0);
  const [savedPlaces, setSavedPlaces] = useState(getSavedPlaces);
  const [history, setHistory] = useState(getSearchHistory);
  const [trips, setTrips] = useState(getTripHistory);
  const [reports, setReports] = useState(getTrafficReports);
  const [device, setDevice] = useState(getDeviceRecord);
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState('Ready to explore Karachi');
  const [showReportModal, setShowReportModal] = useState(false);
  const [online, setOnline] = useState(navigator.onLine);
  const { location, setLocation, sharing, error, locateOnce, startSharing, stopSharing } = useBrowserLocation();

  useEffect(() => {
    const handleOnline = () => setOnline(true);
    const handleOffline = () => setOnline(false);
    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);
    return () => { window.removeEventListener('online', handleOnline); window.removeEventListener('offline', handleOffline); };
  }, []);

  useEffect(() => { if (error) setStatus(error); }, [error]);
  useEffect(() => { if (sharing && location) setDevice(updateDeviceRecord(location)); }, [sharing, location]);

  const routineCount = useMemo(() => trips.length, [trips]);

  function selectPlace(place) {
    const point = { lat: Number(place.lat), lon: Number(place.lon), label: place.name || place.display_name || place.label || 'Selected place' };
    if (!Number.isFinite(point.lat) || !Number.isFinite(point.lon)) return;
    setCenter(point); setDestination(point); setResults([place]); setRoutes([]);
    setStatus('Place selected. Save it or plan a driving route.');
  }

  async function handleSearch(event) {
    event?.preventDefault();
    if (!query.trim()) return;
    setBusy(true); setStatus('Searching places…');
    try {
      const data = await searchPlaces(query.trim());
      setResults(data);
      setHistory(recordSearch(query.trim()));
      if (data[0]) selectPlace(data[0]);
      setStatus(`${data.length} search result(s) found`);
    } catch (problem) { setStatus(problem.message); }
    finally { setBusy(false); }
  }

  async function handleHistorySearch(value) {
    setQuery(value); setBusy(true);
    try { const data = await searchPlaces(value); setResults(data); if (data[0]) selectPlace(data[0]); setStatus(`${data.length} result(s) for recent search`); }
    catch (problem) { setStatus(problem.message); }
    finally { setBusy(false); }
  }

  async function handleLocate() {
    setBusy(true); setStatus('Requesting browser location permission…');
    try { const point = await locateOnce(); setCenter(point); setStatus('Current location found.'); }
    catch (problem) { setStatus(problem.message); }
    finally { setBusy(false); }
  }

  async function handleNearbyLoad(nextCategory) {
    setCategory(nextCategory); setBusy(true); setStatus('Loading nearby places…');
    const reference = location || center;
    try { const data = await fetchNearbyPlaces(reference.lat, reference.lon, nextCategory); setNearby(data); setStatus(`${data.length} nearby place(s) found`); }
    catch (problem) { setStatus(problem.message); }
    finally { setBusy(false); }
  }

  async function handlePlanRoute() {
    if (!location) { setStatus('Click My location first and allow browser location access.'); return; }
    if (!destination) { setStatus('Search and select a destination first.'); return; }
    setBusy(true); setStatus('Finding a driving route…');
    try {
      const data = await getDrivingRoutes(location, destination);
      setRoutes(data); setSelectedRoute(0); setTrips(recordTrip(destination));
      setStatus(`${data.length} route option(s) returned by OSRM`);
    } catch (problem) { setStatus(problem.message); }
    finally { setBusy(false); }
  }

  function handleSavePlace() {
    if (!destination) return;
    setSavedPlaces(savePlace(destination)); setStatus('Place saved in this browser.');
  }

  function handleAddReport(place, level) {
    setReports(addTrafficReport(place, level)); setShowReportModal(false); setStatus('Community traffic note saved locally.');
  }

  function handleStartSharing() {
    startSharing();
    setStatus('Requesting location permission for this device…');
  }

  const sidebarProps = {
    busy,
    onLocate: handleLocate,
    onSave: handleSavePlace,
    destination,
    search: { query, onQueryChange: setQuery, onSearch: handleSearch, results, history, busy, onSelect: selectPlace, onHistorySelect: handleHistorySearch },
    nearby: { activeCategory: category, onLoad: handleNearbyLoad, places: nearby, onSelect: selectPlace, busy },
    navigation: { userLocation: location, destination, routes, selectedRoute, onPlan: handlePlanRoute, onSelectRoute: setSelectedRoute, onClear: () => setRoutes([]), busy },
    saved: { places: savedPlaces, onSave: handleSavePlace, onSelect: selectPlace, canSave: Boolean(destination) },
    traffic: { reports, onAdd: () => setShowReportModal(true) },
    devices: { device, location, sharing, onStart: handleStartSharing, onStop: () => { stopSharing(); setStatus('Device location sharing stopped.'); } },
  };

  return (
    <div className="app-shell">
      <Sidebar {...sidebarProps} />
      <main className="main-content">
        <header className="topbar"><div><span>Workspace</span><b>/</b><strong>Map explorer</strong></div><div className="topbar-brand"><span className={online ? 'online-dot' : 'online-dot offline'} />{online ? 'Online' : 'Offline'}<i>SM</i></div></header>
        <div className="map-area"><MapView center={center} currentLocation={location} results={results} nearby={nearby} routes={routes} selectedRoute={selectedRoute} onSelectPlace={selectPlace} /></div>
        <div className="overview-grid">
          <article className="overview-card"><span className="overview-icon blue"><MapPin size={18} /></span><div><small>YOUR LOCATION</small><b>{location ? 'Location available' : 'Location not set'}</b><p>{location ? 'Browser location permission granted' : 'Use My location to get started'}</p></div></article>
          <article className="overview-card"><span className="overview-icon purple"><Route size={18} /></span><div><small>ROUTE PLANNER</small><b>{routes.length ? `${routes.length} route option(s)` : 'Ready for your journey'}</b><p>OSRM driving estimate</p></div></article>
          <article className="overview-card"><span className="overview-icon amber"><Activity size={18} /></span><div><small>TRAFFIC NOTES</small><b>{reports.length} community observation(s)</b><p>Not a live traffic feed</p></div></article>
          <RoutineSummary trips={trips} />
        </div>
        <StatusBar message={status} online={online} />
      </main>
      {showReportModal && <TrafficReportModal onClose={() => setShowReportModal(false)} onSubmit={handleAddReport} />}
    </div>
  );
}
