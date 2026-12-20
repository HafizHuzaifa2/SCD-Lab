import { MonitorSmartphone, Radio, RadioTower } from 'lucide-react';

export default function DeviceDashboard({ device, location, sharing, onStart, onStop }) {
  const lastSeen = device?.lastSeen ? new Date(device.lastSeen).toLocaleString() : 'No location update yet';
  return (
    <section className="panel-section device-section">
      <div className="section-heading">DEVICE DASHBOARD</div>
      <div className="device-card"><div className="device-icon"><MonitorSmartphone size={20} /></div><div className="device-copy"><b>This browser / device</b><small>{sharing ? 'Sharing location while this page is active' : 'Location sharing is off'}</small><small>Last update: {lastSeen}</small></div><span className={sharing ? 'device-state active' : 'device-state'}>{sharing ? 'ACTIVE' : 'IDLE'}</span></div>
      <button className={sharing ? 'outline-button' : 'action-button'} onClick={sharing ? onStop : onStart} type="button">{sharing ? <Radio size={16} /> : <RadioTower size={16} />}{sharing ? ' Stop sharing' : ' Share this device location'}</button>
      <p className="muted-copy">Requires browser location permission. This is not an offline device-finding network; background updates are controlled by the browser.</p>
      {location && <small className="coordinates">Last coordinates: {location.lat.toFixed(5)}, {location.lon.toFixed(5)}</small>}
    </section>
  );
}
