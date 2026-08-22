import { fetchNearbyTrucks, NearbyTrucksError } from "./api.js";
import { DEFAULT_LOCATION } from "./config.js";
import { getBrowserLocation } from "./geolocation.js";
import { FoodTruckMap } from "./map.js";
import type { LatLon, Truck } from "./types.js";
import { TruckListPanel } from "./ui.js";

async function loadTrucksFor(
  location: LatLon,
  map: FoodTruckMap,
  panel: TruckListPanel
): Promise<void> {
  panel.showLoading();
  map.setUserLocation(location);

  try {
    const trucks: Truck[] = await fetchNearbyTrucks(location);
    map.setTrucks(trucks);
    panel.showTrucks(trucks);
  } catch (error) {
    const message =
      error instanceof NearbyTrucksError
        ? error.message
        : "Something went wrong loading food trucks.";
    map.setTrucks([]);
    panel.showError(message);
  }
}

async function main(): Promise<void> {
  const map = new FoodTruckMap("map", DEFAULT_LOCATION);
  const panel = new TruckListPanel("truck-list");

  panel.setOnSelect((truck) => map.focusTruck(truck));
  map.setOnClick((location) => loadTrucksFor(location, map, panel));

  const jumpButton = document.getElementById("jump-to-sf");
  jumpButton?.addEventListener("click", () => {
    map.jumpTo(DEFAULT_LOCATION);
    loadTrucksFor(DEFAULT_LOCATION, map, panel);
  });

  // Auto-detect on load; fall back to the default SF location if the
  // browser denies permission, has no geolocation, or times out. The user
  // can always click elsewhere on the map to override either way.
  let startingLocation: LatLon;
  try {
    startingLocation = await getBrowserLocation();
  } catch {
    startingLocation = DEFAULT_LOCATION;
  }

  await loadTrucksFor(startingLocation, map, panel);
}

main();
