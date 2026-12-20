import { LocateFixed } from 'lucide-react';

export default function LocationActions({ onLocate, busy }) {
  return <button className="action-button" onClick={onLocate} disabled={busy} type="button"><LocateFixed size={17} /> My location</button>;
}
