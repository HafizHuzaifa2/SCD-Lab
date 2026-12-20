import { readStorage, writeStorage } from '../../../shared/utils/storage';

export const getSavedPlaces = () => readStorage('saved_places', []);
export const savePlace = (place) => {
  const current = getSavedPlaces();
  const next = [place, ...current.filter((item) => item.label !== place.label)].slice(0, 100);
  writeStorage('saved_places', next);
  return next;
};
