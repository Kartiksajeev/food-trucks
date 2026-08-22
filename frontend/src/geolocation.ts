import type { LatLon } from "./types.js";

/**
 * Resolves with the browser's geolocation, or rejects if it's unavailable,
 * denied, or times out. Callers should catch and fall back to a default.
 */
export function getBrowserLocation(): Promise<LatLon> {
  return new Promise((resolve, reject) => {
    if (!("geolocation" in navigator)) {
      reject(new Error("Geolocation is not supported by this browser."));
      return;
    }

    navigator.geolocation.getCurrentPosition(
      (position) => {
        resolve({
          lat: position.coords.latitude,
          lon: position.coords.longitude,
        });
      },
      (error) => {
        reject(new Error(`Geolocation failed: ${error.message}`));
      },
      { timeout: 8000 }
    );
  });
}
