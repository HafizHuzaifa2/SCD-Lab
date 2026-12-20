import { Bookmark } from 'lucide-react';

export default function SavedPlaces({ places, onSave, onSelect, canSave }) {
  return (
    <section className="panel-section">
      <div className="section-heading heading-with-action"><span>SAVED PLACES <em>{places.length}</em></span><button onClick={onSave} disabled={!canSave} type="button"><Bookmark size={15} /> Save selected</button></div>
      {places.length ? <div className="saved-list">{places.slice(0, 6).map((place, index) => <button key={`${place.label}-${index}`} onClick={() => onSelect(place)} type="button"><Bookmark size={14} /><span>{place.label}</span></button>)}</div> : <p className="muted-copy">Your saved places will appear here.</p>}
    </section>
  );
}
