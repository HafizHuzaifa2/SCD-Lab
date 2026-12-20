import { Banknote, Coffee, Fuel, HeartPulse, MapPin, ShoppingBag } from 'lucide-react';

const CATEGORIES = [
  { id: 'all', label: 'Nearby', Icon: MapPin },
  { id: 'food', label: 'Food', Icon: Coffee },
  { id: 'fuel', label: 'Fuel', Icon: Fuel },
  { id: 'health', label: 'Health', Icon: HeartPulse },
  { id: 'shopping', label: 'Shopping', Icon: ShoppingBag },
  { id: 'atm', label: 'ATMs', Icon: Banknote },
];

export default function NearbyPlaces({ activeCategory, onLoad, places, onSelect, busy }) {
  return (
    <section className="panel-section">
      <div className="section-heading">EXPLORE NEARBY</div>
      <div className="category-grid">
        {CATEGORIES.map(({ id, label, Icon }) => (
          <button key={id} className={activeCategory === id ? 'category-button active' : 'category-button'} onClick={() => onLoad(id)} disabled={busy} type="button">
            <Icon size={16} /><span>{label}</span>
          </button>
        ))}
      </div>
      {places.length > 0 && <div className="nearby-list">{places.slice(0, 5).map((place) => <button key={place.id} onClick={() => onSelect(place)} type="button">{place.name}<small>{place.kind}</small></button>)}</div>}
    </section>
  );
}
