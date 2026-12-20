import { NOMINATIM_URL } from '../../../shared/constants/map';

export async function searchPlaces(query) {
  const url = `${NOMINATIM_URL}/search?format=jsonv2&limit=8&q=${encodeURIComponent(query)}`;
  const response = await fetch(url, { headers: { Accept: 'application/json' } });
  if (!response.ok) throw new Error('Search service is busy. Please try again shortly.');
  return response.json();
}
