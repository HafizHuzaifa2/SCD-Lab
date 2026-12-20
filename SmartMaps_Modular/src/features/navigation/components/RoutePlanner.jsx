import { Route, X } from 'lucide-react';
import { formatDistance, formatDuration } from '../../../shared/utils/format';

export default function RoutePlanner({ userLocation, destination, routes, selectedRoute, onPlan, onSelectRoute, onClear, busy }) {
  return (
    <section className="panel-section route-section">
      <div className="section-heading">PLAN A ROUTE</div>
      <div className="route-endpoints">
        <div><i className="endpoint-dot start" /><span><small>START</small><b>{userLocation?.label || 'Set your current location'}</b></span></div>
        <div><i className="endpoint-dot end" /><span><small>DESTINATION</small><b>{destination?.label || 'Choose a search result'}</b></span></div>
      </div>
      <button className="primary-button" onClick={onPlan} disabled={busy || !userLocation || !destination} type="button"><Route size={16} /> Find driving route</button>
      {routes.length > 0 && <div className="route-options">
        <div className="route-summary"><b>{formatDistance(routes[selectedRoute].distance)}</b><b>{formatDuration(routes[selectedRoute].duration)}</b><button onClick={onClear} type="button" aria-label="Clear route"><X size={15} /></button></div>
        {routes.map((route, index) => <button key={`${route.distance}-${index}`} className={selectedRoute === index ? 'route-option selected' : 'route-option'} onClick={() => onSelectRoute(index)} type="button">Route {index + 1}<span>{formatDistance(route.distance)} · {formatDuration(route.duration)}</span></button>)}
        <small>OSRM estimate; not adjusted for live traffic.</small>
      </div>}
    </section>
  );
}
