// Leaflet is loaded globally via a <script> tag in index.html (not bundled),
// so we declare its type here rather than importing the module at runtime.
declare const L: typeof import("leaflet");

import type { LatLon, Truck } from "./types.js";

const TILE_URL = "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png";
const TILE_ATTRIBUTION =
  '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors';

/**
 * Thin wrapper around a Leaflet map instance. Leaflet itself (the global
 * `L`) is loaded via a plain <script> tag in index.html — we're not
 * bundling it, so this class just orchestrates markers on top of it.
 */
export class FoodTruckMap {
  private map: L.Map;
  private userMarker: L.Marker | null = null;
  private truckMarkers: L.Marker[] = [];
  private onMapClick: ((location: LatLon) => void) | null = null;

  constructor(containerId: string, initialLocation: LatLon) {
    this.map = L.map(containerId).setView(
      [initialLocation.lat, initialLocation.lon],
      14
    );

    L.tileLayer(TILE_URL, {
      attribution: TILE_ATTRIBUTION,
      maxZoom: 19,
    }).addTo(this.map);

    this.map.on("click", (event: L.LeafletMouseEvent) => {
      const location = { lat: event.latlng.lat, lon: event.latlng.lng };
      this.onMapClick?.(location);
    });
  }

  /** Registers a callback fired whenever the user clicks the map. */
  setOnClick(callback: (location: LatLon) => void): void {
    this.onMapClick = callback;
  }

  /** Animates the map to a location and zoom level — used by "Jump to San Francisco". */
  jumpTo(location: LatLon, zoom = 14): void {
    this.map.flyTo([location.lat, location.lon], zoom);
  }

  /** Moves/creates the marker representing the searched location. */
  setUserLocation(location: LatLon): void {
    if (this.userMarker) {
      this.userMarker.setLatLng([location.lat, location.lon]);
    } else {
      this.userMarker = L.marker([location.lat, location.lon], {
        title: "Search location",
        zIndexOffset: 1000,
      }).addTo(this.map);
    }
    this.map.panTo([location.lat, location.lon]);
  }

  /** Clears existing truck markers and adds one per truck in the list. */
  setTrucks(trucks: Truck[]): void {
    this.truckMarkers.forEach((marker) => marker.remove());
    this.truckMarkers = trucks.map((truck) => {
      const marker = L.marker([truck.latitude, truck.longitude]).addTo(
        this.map
      );
      marker.bindPopup(this.popupHtml(truck));
      return marker;
    });
  }

  /** Centers the map on a specific truck and opens its popup. */
  focusTruck(truck: Truck): void {
    this.map.panTo([truck.latitude, truck.longitude]);
    const marker = this.truckMarkers.find(
      (m) =>
        m.getLatLng().lat === truck.latitude &&
        m.getLatLng().lng === truck.longitude
    );
    marker?.openPopup();
  }

  private popupHtml(truck: Truck): string {
    // Escaped via textContent-safe construction — see escapeHtml below.
    return `
      <strong>${escapeHtml(truck.name)}</strong><br>
      ${escapeHtml(truck.food_items)}<br>
      <span class="popup-distance">${truck.distance_km.toFixed(2)} km away</span>
    `;
  }
}

/** Minimal HTML-escaping so truck names/food items can't inject markup. */
function escapeHtml(value: string): string {
  const div = document.createElement("div");
  div.textContent = value;
  return div.innerHTML;
}
