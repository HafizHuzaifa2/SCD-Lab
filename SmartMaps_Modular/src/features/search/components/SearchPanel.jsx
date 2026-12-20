import { Clock3, MapPin, Search } from 'lucide-react';

export default function SearchPanel({ query, onQueryChange, onSearch, results, history, busy, onSelect, onHistorySelect }) {
  return (
    <section className="panel-section">
      <div className="section-heading">FIND A PLACE</div>
      <form className="search-form" onSubmit={onSearch}>
        <Search size={17} />
        <input value={query} onChange={(event) => onQueryChange(event.target.value)} placeholder="Search places or addresses" aria-label="Search places or addresses" />
        <button type="submit" disabled={busy || !query.trim()} aria-label="Search"><Search size={16} /></button>
      </form>
      {results.length > 0 && (
        <div className="search-results">
          {results.map((place) => (
            <button key={place.place_id} className="result-row" onClick={() => onSelect(place)} type="button">
              <MapPin size={15} /><span>{place.display_name}</span>
            </button>
          ))}
        </div>
      )}
      {history.length > 0 && (
        <div className="history-list">
          <div className="subheading"><Clock3 size={13} /> RECENT SEARCHES</div>
          {history.slice(0, 4).map((item) => <button key={item} onClick={() => onHistorySelect(item)} type="button">{item}</button>)}
        </div>
      )}
    </section>
  );
}
