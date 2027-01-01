import { ActivityIndicator, StyleSheet, View } from 'react-native';
import { NavigationContainer, DefaultTheme, DarkTheme } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { Ionicons } from '@expo/vector-icons';
import { useAuth } from '../contexts/AuthContext';
import { useTheme } from '../contexts/ThemeContext';
import MapScreen from '../screens/MapScreen';
import SpaceDetailScreen from '../screens/SpaceDetailScreen';
import LoginScreen from '../screens/LoginScreen';
import TimerScreen from '../screens/TimerScreen';
import SpacesListScreen from '../screens/SpacesListScreen';
import HomeScreen from '../screens/HomeScreen';
import { getFavourites, toggleFavourite } from '../services/favourites';

const Tab = createBottomTabNavigator();
const Stack = createNativeStackNavigator();

function SpacesScreen() {
  return (
    <Stack.Navigator>
      <Stack.Screen name="SpacesList" options={{ title: 'Study Spaces' }}>
        {(props) => (
          <SpacesListScreen
            {...props}
            getFavourites={getFavourites}
            toggleFavourite={toggleFavourite}
          />
        )}
      </Stack.Screen>
      <Stack.Screen name="SpaceDetail" component={SpaceDetailScreen} options={({ route }) => ({ title: route.params.space.name })} />
    </Stack.Navigator>
  );
}

export default function AppNavigator() {
  const { session, loading } = useAuth();
  const { theme } = useTheme();

  if (loading) return <View style={[styles.center, { backgroundColor: theme.bg }]}><ActivityIndicator color={theme.accent} /></View>;
  if (!session) return <LoginScreen />;

  const navTheme = {
    ...(theme.dark ? DarkTheme : DefaultTheme),
    colors: { ...(theme.dark ? DarkTheme.colors : DefaultTheme.colors), primary: theme.accent, background: theme.bg, card: theme.card, border: theme.border, text: theme.text },
  };

  return (
    <NavigationContainer theme={navTheme}>
      <Tab.Navigator
        screenOptions={({ route }) => ({
          tabBarStyle: { backgroundColor: theme.tabBar, borderTopColor: theme.border },
          tabBarActiveTintColor: theme.accent,
          tabBarInactiveTintColor: theme.sub,
          tabBarIcon: ({ focused, color, size }) => {
            const icons = {
              Map: focused ? 'map' : 'map-outline',
              Spaces: focused ? 'business' : 'business-outline',
              Home: focused ? 'home' : 'home-outline',
              Timer: focused ? 'timer' : 'timer-outline',
            };
            return <Ionicons name={icons[route.name]} size={size} color={color} />;
          },
        })}
      >
        <Tab.Screen name="Map" component={MapScreen} options={{ headerShown: false }} />
        <Tab.Screen name="Spaces" component={SpacesScreen} options={{ headerShown: false }} />
        <Tab.Screen name="Home" options={{ headerShown: false }}>
          {(props) => <HomeScreen {...props} />}
        </Tab.Screen>
        <Tab.Screen name="Timer" component={TimerScreen} options={{ headerShown: true }} />
      </Tab.Navigator>
    </NavigationContainer>
  );
}

const styles = StyleSheet.create({
  center: { flex: 1, alignItems: 'center', justifyContent: 'center' },
});
