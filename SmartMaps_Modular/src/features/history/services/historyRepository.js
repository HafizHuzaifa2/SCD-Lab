import { readStorage, writeStorage } from '../../../shared/utils/storage';

export const getSearchHistory = () => readStorage('search_history', []);
export const getTripHistory = () => readStorage('trip_history', []);
export function recordSearch(query) {
  const next = [query, ...getSearchHistory().filter((item) => item !== query)].slice(0, 12);
  writeStorage('search_history', next);
  return next;
}
export function recordTrip(destination) {
  const next = [{ label: destination.label, hour: new Date().getHours(), at: Date.now() }, ...getTripHistory()].slice(0, 100);
  writeStorage('trip_history', next);
  return next;
}
