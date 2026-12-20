import { OSRM_URL } from '../../../shared/constants/map';

export async function getDrivingRoutes(start, destination) {
  const url = `${OSRM_URL}/${start.lon},${start.lat};${destination.lon},${destination.lat}?overview=full&geometries=geojson&alternatives=true&steps=false`;
  const response = await fetch(url);
  if (!response.ok) throw new Error('Route service is unavailable. Please try again.');
  const data = await response.json();
  if (data.code !== 'Ok' || !data.routes?.length) throw new Error('No driving route was found for these locations.');
  return data.routes;
}
