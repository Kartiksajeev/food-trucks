import type { Truck } from "./types.js";

export class TruckListPanel {
  private container: HTMLElement;
  private onSelect: ((truck: Truck) => void) | null = null;

  constructor(containerId: string) {
    const element = document.getElementById(containerId);
    if (!element) {
      throw new Error(`Missing element #${containerId} in the page`);
    }
    this.container = element;
  }

  /** Registers a callback fired when the user clicks a truck in the list. */
  setOnSelect(callback: (truck: Truck) => void): void {
    this.onSelect = callback;
  }

  showLoading(): void {
    this.container.innerHTML = `<p class="status">Finding nearby food trucks...</p>`;
  }

  showError(message: string): void {
    this.container.innerHTML = `<p class="status status-error">${escapeHtml(message)}</p>`;
  }

  showTrucks(trucks: Truck[]): void {
    if (trucks.length === 0) {
      this.container.innerHTML = `<p class="status">No food trucks found nearby. Try clicking elsewhere on the map.</p>`;
      return;
    }

    this.container.innerHTML = "";
    const list = document.createElement("ul");
    list.className = "truck-list";

    for (const truck of trucks) {
      const item = document.createElement("li");
      item.className = "truck-card";
      item.innerHTML = `
        <div class="truck-card-header">
          <span class="truck-name">${escapeHtml(truck.name)}</span>
          <span class="truck-distance">${truck.distance_km.toFixed(2)} km</span>
        </div>
        <p class="truck-food">${escapeHtml(truck.food_items)}</p>
        <p class="truck-address">${escapeHtml(truck.address)}</p>
      `;
      item.addEventListener("click", () => this.onSelect?.(truck));
      list.appendChild(item);
    }

    this.container.appendChild(list);
  }
}

function escapeHtml(value: string): string {
  const div = document.createElement("div");
  div.textContent = value;
  return div.innerHTML;
}
