
export interface Truck {
  external_id: string;
  name: string;
  food_items: string;
  address: string;
  latitude: number;
  longitude: number;
  distance_km: number;
}


export interface NearbyResponse {
  count: number;
  results: Truck[];
}


export interface LatLon {
  lat: number;
  lon: number;
}
