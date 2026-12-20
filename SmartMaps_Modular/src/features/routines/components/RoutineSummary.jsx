import { Sparkles } from 'lucide-react';

export default function RoutineSummary({ trips }) {
  const summary = (() => {
    if (!trips.length) return 'Record a few journeys to see your repeated destinations and usual departure times.';
    const groups = {};
    trips.forEach((trip) => { const key = `${trip.label} · around ${trip.hour}:00`; groups[key] = (groups[key] || 0) + 1; });
    const [label, count] = Object.entries(groups).sort((a, b) => b[1] - a[1])[0];
    return `Most repeated: ${label} (${count} recorded ${count === 1 ? 'trip' : 'trips'}).`;
  })();
  return <section className="insight-card"><div className="insight-icon"><Sparkles size={18} /></div><div><small>ROUTINE SUMMARY</small><b>{trips.length ? `${trips.length} journeys recorded` : 'Learning starts with journeys'}</b><p>{summary} This is based on your history, not a traffic forecast.</p></div></section>;
}
