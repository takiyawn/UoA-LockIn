import AsyncStorage from '@react-native-async-storage/async-storage';
import * as Haptics from 'expo-haptics';

export async function getFavourites() {
  const json = await AsyncStorage.getItem('favourites');
  return json ? JSON.parse(json) : [];
}

export async function toggleFavourite(space) {
  Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light);
  const favs = await getFavourites();
  const exists = favs.find((f) => f.id === space.id);
  const updated = exists ? favs.filter((f) => f.id !== space.id) : [...favs, space];
  await AsyncStorage.setItem('favourites', JSON.stringify(updated));
  return !exists;
}
