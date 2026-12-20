import { OVERPASS_URL } from '../../../shared/constants/map';

const FILTERS = {
  all: '[name]',
  food: '[amenity~"restaurant|cafe|fast_food"]',
  fuel: '[amenity="fuel"]',
  health: '[amenity~"hospital|clinic|pharmacy"]',
  shopping: '[shop]',
  atm: '[amenity="atm"]',
};

export async function fetchNearbyPlaces(latitude, longitude, category = 'all') {
  const filter = FILTERS[category] || FILTERS.all;
  const query = `[out:json][timeout:20];(node(around:1400,${latitude},${longitude})${filter};way(around:1400,${latitude},${longitude})${filter};);out center tags 50;`;
  const response = await fetch(OVERPASS_URL, { method: 'POST', body: query });
  if (!response.ok) throw new Error('Nearby places service is busy. Please retry later.');
  const data = await response.json();
  return (data.elements || []).map((item) => ({
    id: `${item.type}-${item.id}`,
    name: item.tags?.name || 'Unnamed place',
    lat: item.lat ?? item.center?.lat,
    lon: item.lon ?? item.center?.lon,
    kind: item.tags?.amenity || item.tags?.shop || 'Place',
  })).filter((item) => Number.isFinite(item.lat) && Number.isFinite(item.lon));
}
