import { API_BASE_URL, SEARCH_RADIUS_KM } from "./config.js";
import type { LatLon, NearbyResponse, Truck } from "./types.js";

/** Thrown when the backend request fails or returns an error status. */
export class NearbyTrucksError extends Error {}

/**
 * Fetches food trucks near the given point from the backend.
 * Throws NearbyTrucksError on any network failure or non-2xx response,
 * so callers can show a clear message instead of a silent empty list.
 */
export async function fetchNearbyTrucks(location: LatLon): Promise<Truck[]> {
  const url = new URL(`${API_BASE_URL}/food-trucks/nearby/`);
  url.searchParams.set("lat", String(location.lat));
  url.searchParams.set("lon", String(location.lon));
  url.searchParams.set("radius_km", String(SEARCH_RADIUS_KM));

  let response: Response;
  try {
    response = await fetch(url.toString());
  } catch (networkError) {
    throw new NearbyTrucksError(
      "Couldn't reach the food truck service. Is the backend running?"
    );
  }

  if (!response.ok) {
    throw new NearbyTrucksError(
      `Backend returned an error (status ${response.status}).`
    );
  }

  const data = (await response.json()) as NearbyResponse;
  return data.results;
}
