import { Bookmark, MapPinned, Navigation } from 'lucide-react';
import SearchPanel from '../features/search/components/SearchPanel';
import NearbyPlaces from '../features/places/components/NearbyPlaces';
import RoutePlanner from '../features/navigation/components/RoutePlanner';
import SavedPlaces from '../features/saved/components/SavedPlaces';
import TrafficDashboard from '../features/traffic/components/TrafficDashboard';
import DeviceDashboard from '../features/devices/components/DeviceDashboard';
import LocationActions from '../features/location/components/LocationActions';

export default function Sidebar(props) {
  return (
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark"><MapPinned size={21} /></div><div><b>smartmaps<span>.</span></b><small>EXPLORE SMARTER</small></div></div>
      <SearchPanel {...props.search} />
      <section className="panel-section"><div className="section-heading">QUICK ACTIONS</div><div className="quick-actions"><LocationActions onLocate={props.onLocate} busy={props.busy} /><button className="action-button" onClick={props.onSave} disabled={!props.destination} type="button"><Bookmark size={16} /> Save selected place</button></div></section>
      <NearbyPlaces {...props.nearby} />
      <RoutePlanner {...props.navigation} />
      <SavedPlaces {...props.saved} />
      <TrafficDashboard {...props.traffic} />
      <DeviceDashboard {...props.devices} />
      <div className="sidebar-footer"><Navigation size={14} /> Free community map services <small>v1.0</small></div>
    </aside>
  );
}
