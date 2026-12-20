import { MapContainer, Marker, Polyline, Popup, TileLayer, ZoomControl } from 'react-leaflet';
import L from 'leaflet';
import { MAP_TILE_URL } from '../../../shared/constants/map';
import MapCamera from './MapCamera';

const placeIcon = L.divIcon({ className: 'custom-pin-wrap', html: '<span class="custom-pin"></span>', iconSize: [24, 32], iconAnchor: [12, 30] });
const currentIcon = L.divIcon({ className: 'current-pin-wrap', html: '<span class="current-pin"></span>', iconSize: [22, 22], iconAnchor: [11, 11] });

export default function MapView({ center, currentLocation, results, nearby, routes, selectedRoute, onSelectPlace }) {
  const activeRoute = routes[selectedRoute];
  const routeLine = activeRoute?.geometry?.coordinates?.map(([longitude, latitude]) => [latitude, longitude]) || [];
  return (
    <div className="map-frame">
      <MapContainer center={[center.lat, center.lon]} zoom={12} zoomControl={false} className="leaflet-map">
        <MapCamera center={center} />
        <ZoomControl position="bottomright" />
        <TileLayer url={MAP_TILE_URL} attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors' />
        {currentLocation && <Marker position={[currentLocation.lat, currentLocation.lon]} icon={currentIcon}><Popup>You are here</Popup></Marker>}
        {results.map((place) => <Marker key={place.place_id || place.id} position={[Number(place.lat), Number(place.lon)]} icon={placeIcon} eventHandlers={{ click: () => onSelectPlace(place) }}><Popup>{place.display_name || place.name || place.label}</Popup></Marker>)}
        {nearby.map((place) => <Marker key={place.id} position={[place.lat, place.lon]} icon={placeIcon} eventHandlers={{ click: () => onSelectPlace(place) }}><Popup><b>{place.name}</b><br />{place.kind}</Popup></Marker>)}
        {routes.filter((_, index) => index !== selectedRoute).map((route, index) => <Polyline key={`alt-${index}`} positions={route.geometry.coordinates.map(([lon, lat]) => [lat, lon])} pathOptions={{ color: '#9aa9bd', weight: 4, dashArray: '7 8' }} />)}
        {routeLine.length > 0 && <Polyline positions={routeLine} pathOptions={{ color: '#2563eb', weight: 6 }} />}
      </MapContainer>
      <div className="map-caption">Karachi, Pakistan <span>· OpenStreetMap</span></div>
      <div className="map-attribution">Map data © OpenStreetMap contributors</div>
    </div>
  );
}
