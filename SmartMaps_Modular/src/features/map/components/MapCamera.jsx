import { useEffect } from 'react';
import { useMap } from 'react-leaflet';

export default function MapCamera({ center }) {
  const map = useMap();
  useEffect(() => { if (center) map.flyTo([center.lat, center.lon], 14, { duration: 0.7 }); }, [center, map]);
  return null;
}
