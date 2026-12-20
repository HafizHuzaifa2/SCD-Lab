import { readStorage, writeStorage } from '../../../shared/utils/storage';

export function getDeviceRecord() { return readStorage('this_device', { name: 'This browser', lastSeen: null, location: null }); }
export function updateDeviceRecord(location) {
  const record = { name: 'This browser', lastSeen: Date.now(), location: { lat: location.lat, lon: location.lon } };
  writeStorage('this_device', record);
  return record;
}
