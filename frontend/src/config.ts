/**
 * Base URL of the backend API. 
 */
export const API_BASE_URL = "https://food-trucks-5081.onrender.com/api";

/** Search radius sent to the backend, in kilometers. */
export const SEARCH_RADIUS_KM = 2.0;

/** Fallback location used if the browser denies or lacks geolocation — downtown SF. */
export const DEFAULT_LOCATION = { lat: 37.7749, lon: -122.4194 };
