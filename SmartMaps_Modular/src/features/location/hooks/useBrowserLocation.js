import { useCallback, useEffect, useRef, useState } from 'react';

export function useBrowserLocation() {
  const [location, setLocation] = useState(null);
  const [sharing, setSharing] = useState(false);
  const [error, setError] = useState('');
  const watchId = useRef(null);

  const locateOnce = useCallback(() => new Promise((resolve, reject) => {
    if (!navigator.geolocation) {
      const message = 'This browser does not support location services.';
      setError(message); reject(new Error(message)); return;
    }
    navigator.geolocation.getCurrentPosition((position) => {
      const point = { lat: position.coords.latitude, lon: position.coords.longitude, label: 'Your current location' };
      setLocation(point); setError(''); resolve(point);
    }, (problem) => {
      const message = problem.code === 1 ? 'Location permission was denied. Allow it in browser settings.' : 'Could not get your location. Check device location and try again.';
      setError(message); reject(new Error(message));
    }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 10000 });
  }), []);

  const startSharing = useCallback(() => {
    if (!navigator.geolocation) { setError('This browser does not support location services.'); return; }
    if (watchId.current !== null) return;
    watchId.current = navigator.geolocation.watchPosition((position) => {
      setLocation({ lat: position.coords.latitude, lon: position.coords.longitude, label: 'This device' });
      setError('');
    }, (problem) => {
      setError(problem.code === 1 ? 'Location permission was denied.' : 'Device location update failed.');
    }, { enableHighAccuracy: true, maximumAge: 15000, timeout: 20000 });
    setSharing(true);
  }, []);

  const stopSharing = useCallback(() => {
    if (watchId.current !== null) navigator.geolocation.clearWatch(watchId.current);
    watchId.current = null;
    setSharing(false);
  }, []);

  useEffect(() => () => {
    if (watchId.current !== null && navigator.geolocation) navigator.geolocation.clearWatch(watchId.current);
  }, []);

  return { location, setLocation, sharing, error, locateOnce, startSharing, stopSharing };
}
