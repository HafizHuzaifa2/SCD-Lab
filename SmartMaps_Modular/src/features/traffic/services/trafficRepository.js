import { readStorage, writeStorage } from '../../../shared/utils/storage';

export const getTrafficReports = () => readStorage('traffic_reports', []);
export function addTrafficReport(place, level) {
  const next = [{ id: `${Date.now()}-${Math.random().toString(16).slice(2)}`, place, level, at: Date.now() }, ...getTrafficReports()].slice(0, 60);
  writeStorage('traffic_reports', next);
  return next;
}
