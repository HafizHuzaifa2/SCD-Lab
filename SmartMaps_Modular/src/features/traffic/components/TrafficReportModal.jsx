import { useState } from 'react';
import { AlertTriangle, X } from 'lucide-react';

export default function TrafficReportModal({ onClose, onSubmit }) {
  const [place, setPlace] = useState('');
  const [level, setLevel] = useState('Heavy');
  function handleSubmit(event) { event.preventDefault(); if (place.trim()) onSubmit(place.trim(), level); }
  return (
    <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget) onClose(); }}>
      <form className="report-modal" onSubmit={handleSubmit}>
        <button className="modal-close" type="button" onClick={onClose} aria-label="Close"><X size={18} /></button>
        <div className="modal-icon"><AlertTriangle /></div>
        <h2>Add a traffic note</h2>
        <p>This is a community observation and is not independently verified.</p>
        <label>Location<input autoFocus required value={place} onChange={(event) => setPlace(event.target.value)} placeholder="e.g. Hassan Square, Karachi" /></label>
        <label>Observed traffic<select value={level} onChange={(event) => setLevel(event.target.value)}><option>Light</option><option>Moderate</option><option>Heavy</option><option>Blocked</option></select></label>
        <button className="primary-button" type="submit">Save observation</button>
      </form>
    </div>
  );
}
