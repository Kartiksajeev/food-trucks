/** Shape of a single truck as returned by the backend's /nearby/ endpoint. */
export interface Truck {
  external_id: string;
  name: string;
  food_items: string;
  address: string;
  latitude: number;
  longitude: number;
  distance_km: number;
}

/** Shape of the full response envelope from /nearby/. */
export interface NearbyResponse {
  count: number;
  results: Truck[];
}

/** A simple lat/lon pair — used for both the user's location and clicks. */
export interface LatLon {
  lat: number;
  lon: number;
}
