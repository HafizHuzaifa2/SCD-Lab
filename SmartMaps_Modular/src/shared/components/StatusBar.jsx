import { Wifi, WifiOff } from 'lucide-react';

export default function StatusBar({ message, online }) {
  return (
    <div className="status-bar">
      <span className="status-message">{message}</span>
      <span className="connection-state">
        {online ? <Wifi size={14} /> : <WifiOff size={14} />}
        {online ? 'Online' : 'Offline'}
      </span>
    </div>
  );
}
