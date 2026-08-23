# 1. Project Title

## SF Food Trucks

A full-stack application that helps users find San Francisco food trucks
near a given location, built for the KJBN Labs Python Backend Developer
coding challenge (Full-stack track, Food Trucks functional spec).

---

# 2. Developer

| | |
|---|---|
| **Name** | Kartik Sajeev |
| **Role** | Applicant — Python Backend Developer |
| **Email** | kartiksajeev@gmail.com |
| **GitHub** | https://github.com/Kartiksajeev |
| **LinkedIn** | https://www.linkedin.com/in/kartik-t-sajeev/ |

---

# 3. Live Demo

| | |
|---|---|
| **Live application** | https://food-trucks-1.onrender.com/ |
| **GitHub repository** | https://github.com/Kartiksajeev/food-trucks |
| **Screen recording** | https://drive.google.com/file/d/1LnYa_fnuwU07hq0AmtTfxZWuS1opelj9/view?usp=share_link |


> Both frontend and backend are hosted on Render's free tier, which spins
> down after 15 minutes of inactivity. The first request after idle time
> may take 30–60 seconds to respond while the service wakes up.

---

# 4. Project Overview

**Purpose:** Prototype one of KJBN Labs' three suggested functional specs
for the coding challenge. This project implements **Food Trucks**.

**Problem being solved:** Someone in San Francisco wants to know what food
trucks are currently operating near a specific location, without manually
searching an open-data portal or a spreadsheet of permits.

**How the application works:**
1. The frontend gets a location — either automatically via the browser's
   geolocation API, or by the user clicking a point on the map.
2. That location is sent to the backend API.
3. The backend fetches all currently-approved food trucks from DataSF's
   public API, calculates the distance from the query point to each truck
   using the Haversine formula, filters to those within the search radius,
   and returns them sorted closest-first.
4. The frontend renders the results as markers on a Leaflet map and as a
   scrollable list in a sidebar, each showing distance and food items.

---

# 5. Features

**Main functionality:**
- Live, real-time food truck data (not a static/cached snapshot)
- Distance-based nearby search with a configurable radius
- Results sorted by proximity

**User-facing features:**
- Auto-detects the user's location on page load
- Falls back to downtown San Francisco if geolocation is denied, unsupported, or times out
- Click anywhere on the map to search a different location
- Click a truck in the sidebar list to pan the map to it and open its popup
- "Jump to San Francisco" button — resets the map when auto-detect places the user far from SF (e.g. browsing from another country)
- Friendly error messaging if the backend or DataSF's API is unreachable, instead of a blank/broken UI

---

# 6. Screenshots

- **Main UI** — the full page: header, sidebar list, and map together ( screenshots/main-ui.png )
- **Map** — markers for nearby trucks with a popup open on a different location clicked on the map ( screenshots/different-location-truck-popup.png )

---

# 7. Architecture

```mermaid
flowchart TD
    Browser["Browser<br/>Leaflet map + sidebar list"]
    API["Django REST Framework<br/>views.py"]
    Service["Service Layer<br/>services.py<br/>(distance calc, filtering)"]
    DataSource["Data Source Layer<br/>datasources/<br/>(swappable interface)"]
    DataSF["DataSF Public API<br/>(Socrata)"]

    Browser -- "GET /api/food-trucks/nearby/" --> API
    API -- "validated params" --> Service
    Service -- "get_all_trucks()" --> DataSource
    DataSource -- "HTTP GET" --> DataSF
    DataSF -- "raw truck records" --> DataSource
    DataSource -- "FoodTruckRecord[]" --> Service
    Service -- "sorted NearbyTruck[]" --> API
    API -- "JSON response" --> Browser
```

**Frontend** — Plain TypeScript (no framework), compiled with `tsc`,
served as static files. Leaflet (loaded via CDN, not bundled) renders the
map. Responsible for geolocation, rendering markers/popups, the sidebar
list, and calling the backend API.

**Backend** — Django + Django REST Framework, API-only (no server-rendered
templates). Responsible for routing, input validation, and shaping the
JSON response.

**Service layer** (`services.py`) — Framework-agnostic business logic:
Haversine distance calculation and nearby-filtering/sorting. Has no
knowledge of HTTP, Django, or any specific data source — independently
unit-testable.

**Datasource/external API layer** (`datasources/`) — An abstract
`FoodTruckDataSource` interface with two implementations:
`DataSFFoodTruckDataSource` (the live one, used in production) and
`DummyFoodTruckDataSource` (fixed data, used for offline development and
as a test double). Swapping between them is a single environment variable
change — no other file needs to know or care which one is active.

**Request/response flow:** `Browser -> urls.py -> views.py -> services.py ->
datasources/ -> DataSF API`, then the same path in reverse, with
`serializers.py` shaping the final JSON on the way out.

---

# 8. Technology Stack

**Backend:**
- Python 3
- Django 6.1
- Django REST Framework
- `requests` (calling the DataSF API)
- `python-dotenv` (environment variable loading)
- `django-cors-headers` (CORS)
- `gunicorn` (production WSGI server)

**Frontend:**
- TypeScript (compiled with `tsc`, no framework, no bundler)
- Native browser DOM APIs
- Native browser Geolocation API
- Native `fetch()` for HTTP requests

**Database:**
- SQLite — used only for Django's own internal tables (admin, sessions,
  auth). Food truck data is never persisted; it's fetched live from DataSF
  on every request, so there's no application-specific database schema.

**Mapping:**
- Leaflet.js + OpenStreetMap tiles (free, no API key required)

**Testing:**
- `pytest` + `pytest-django`
- `unittest.mock` for mocking the external DataSF HTTP call in tests

**Deployment:**
- Render — Web Service (backend) + Static Site (frontend)

---

# 9. Project Structure

```
kjbn-food-trucks/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── pytest.ini
│   ├── .env.example
│   ├── config/                    # Django project-level config
│   │   ├── settings.py            # env-driven settings, CORS, logging
│   │   ├── urls.py                # top-level routing
│   │   └── wsgi.py                # gunicorn entry point
│   └── trucks/                    # the food trucks app
│       ├── datasources/
│       │   ├── base.py            # FoodTruckDataSource interface, FoodTruckRecord
│       │   ├── dummy_source.py    # fixed dev/test data
│       │   └── datasf_source.py   # live DataSF API client
│       ├── services.py            # distance calc + nearby-trucks logic
│       ├── api_params.py          # query param validation
│       ├── serializers.py         # response shaping
│       ├── views.py               # the API endpoint
│       ├── urls.py                # app-level routing
│       └── tests/                 # 12 tests across services, views, datasf_source
│
└── frontend/
    ├── index.html
    ├── styles.css
    ├── package.json
    ├── tsconfig.json
    └── src/
        ├── types.ts               # shared Truck/LatLon shapes
        ├── config.ts              # backend URL, radius, default location
        ├── api.ts                 # backend API client
        ├── geolocation.ts         # browser geolocation wrapper
        ├── map.ts                 # Leaflet map wrapper (markers, popups, click handling)
        ├── ui.ts                  # sidebar list rendering
        └── main.ts                # orchestrator — wires everything together
```

**Key directories/modules:**
- `trucks/datasources/` is the single point of change to swap data sources — see Architecture and Design Decisions.
- `trucks/services.py` contains all the "nearby trucks" logic and has zero Django/HTTP imports, by design.
- `frontend/src/main.ts` is the only file that knows about all the other frontend modules; each of the others is independently focused (map, list, API, geolocation).

---

# 10. API Documentation

## `GET /api/food-trucks/nearby/`

Returns food trucks within `radius_km` of the given point, sorted by
distance ascending.

**HTTP Method:** `GET`

**Parameters (query string):**

| Param | Type | Required | Default | Constraints |
|---|---|---|---|---|
| `lat` | float | yes | — | -90.0 to 90.0 |
| `lon` | float | yes | — | -180.0 to 180.0 |
| `radius_km` | float | no | 2.0 | 0.1 to 50.0 |

**Request example:**
```
GET /api/food-trucks/nearby/?lat=37.7749&lon=-122.4194&radius_km=2
```

**Response example (200 OK):**
```json
{
  "count": 2,
  "results": [
    {
      "external_id": "1926779",
      "name": "Bay Area Mobile Catering, Inc. dba. Taqueria Angelica's",
      "food_items": "Tacos: burritos: soda & juice",
      "address": "1455 MARKET ST",
      "latitude": 37.7752,
      "longitude": -122.4175,
      "distance_km": 0.174
    },
    {
      "external_id": "1996716",
      "name": "Senor Sisig",
      "food_items": "Filipino fusion food: tacos: burritos: nachos: rice plates",
      "address": "8 10TH ST",
      "latitude": 37.7758,
      "longitude": -122.4172,
      "distance_km": 0.215
    }
  ]
}
```

**Error response example (400 Bad Request — missing `lat`):**
```json
{
  "lat": ["This field is required."]
}
```

**HTTP status codes:**
| Code | Meaning |
|---|---|
| `200` | Success — includes the case where DataSF is unreachable (returns an empty `results` list rather than failing) |
| `400` | Missing or invalid `lat`/`lon`/`radius_km` |
| `405` | Wrong HTTP method (only `GET` is supported) |

---

# 11. External API

**DataSF API** — San Francisco's open data portal, "Mobile Food Facility
Permit" dataset (Socrata platform).

**Endpoint:** `https://data.sfgov.org/resource/rqzj-sfat.json`

**Request handling:** The backend queries with a `$where` filter for
`status='APPROVED' AND latitude IS NOT NULL AND latitude != '0'` (some
records in this dataset have unresolved `0,0` coordinates) and `$limit=1000`.

**Response transformation:** Raw DataSF records (fields like `applicant`,
`fooditems`, `address`, `latitude`, `longitude`) are parsed into the
internal `FoodTruckRecord` shape used throughout the rest of the app —
this is the one place external field names are translated into our own.

**Timeout handling:** Requests use an 8-second timeout
(`REQUEST_TIMEOUT_SECONDS = 8`) to avoid hanging indefinitely if DataSF is
slow.

**Error handling:** Any `requests.RequestException` (timeout, connection
error, non-2xx status) is caught, logged via `logger.exception(...)`, and
results in an empty truck list rather than crashing the endpoint — the API
still returns `200 OK` with `"results": []`.

**Rate limiting:** Not explicitly implemented on our side. DataSF's own
API has generous default rate limits for unauthenticated requests; an
optional `DATASF_APP_TOKEN` environment variable is supported to raise
that limit further if needed (free to request from DataSF).

---

# 12. Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `DJANGO_SECRET_KEY` | yes (prod) | dev-only fallback | Django's cryptographic signing key |
| `DJANGO_DEBUG` | no | `true` | Set to `false` in production |
| `DJANGO_ALLOWED_HOSTS` | yes (prod) | `localhost,127.0.0.1` | Comma-separated allowed hostnames |
| `FOOD_TRUCK_DATA_SOURCE` | no | `datasf_source.DataSFFoodTruckDataSource` | Which data source class to use |
| `DATASF_APP_TOKEN` | no | empty | Optional — raises DataSF's API rate limit |
| `CORS_ALLOWED_ORIGINS` | yes (prod) | localhost dev ports | Comma-separated frontend origin(s) allowed to call the API |

**`.env` setup:** Copy the template and fill in real values:
```bash
cp .env.example .env
```

**`.env.example`** is committed to the repo (safe placeholder values) so
anyone cloning it knows exactly what to configure. `.env` itself is
git-ignored and never committed.

---

# 13. Local Development

## Prerequisites
- Python 3.10+
- Node.js 18+ and npm
- Git

## Backend setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
```

## Frontend setup
```bash
cd frontend
npm install
npm run build
```

## Database setup
No separate database setup is needed — `python manage.py migrate` creates
a local SQLite file for Django's internal tables only (no food truck data
is stored there).

## Running the application
In one terminal:
```bash
cd backend && source venv/bin/activate && python manage.py runserver
```
In a second terminal:
```bash
cd frontend && python3 -m http.server 5500
```
Open `http://127.0.0.1:5500/index.html`.

---


# 14. Testing

**Testing framework:** `pytest` + `pytest-django`

**Test strategy:** Unit tests for the framework-agnostic logic
(`services.py`), integration-style tests for the API endpoint itself
(`views.py`, via DRF's `APIClient`), and tests for the DataSF client with
the real HTTP call mocked out (`unittest.mock`) — no test makes a real
network request.

**What is tested:**
- Haversine distance calculation correctness (known-distance pairs, zero-distance case)
- Nearby-trucks filtering and sorting logic
- API endpoint: valid requests, default radius, missing `lat`, out-of-range `lat`
- DataSF data source: correct parsing, handling of missing/invalid coordinates, handling of missing `fooditems` field, graceful handling of a failed request

**Running tests:**
```bash
cd backend
source venv/bin/activate
pytest
```

**Coverage:** 12 tests, all passing. No formal coverage percentage was
measured (no `coverage.py` run), but the service layer, API layer, and
external-API client each have dedicated test files.

---

# 15. Error Handling

**Validation errors:** DRF serializers (`NearbyQueryParamsSerializer`)
validate `lat`/`lon`/`radius_km` before any business logic runs — invalid
input returns `400` with a clear field-level error message, never reaches
the service layer.

**External API errors:** Any failure calling DataSF (timeout, connection
error, bad response) is caught in `datasf_source.py` and results in an
empty result set rather than a `500` error — the frontend shows "no trucks
found" instead of crashing.

**Timeout handling:** An 8-second timeout is set on the DataSF request to
avoid the endpoint hanging indefinitely.

**Unexpected exceptions:** Not explicitly caught beyond Django/DRF's
default exception handling, which converts unhandled exceptions into
appropriate HTTP error responses.

**Frontend error states:** `api.ts` throws a specific `NearbyTrucksError`
with a human-readable message on network failure or a non-2xx response.
`main.ts` catches this and shows it in the sidebar (`panel.showError(...)`)
instead of leaving the UI in a broken/loading state indefinitely.

---

# 17. Logging

**Logging framework:** Python's built-in `logging` module, configured in
`settings.py` with a console handler.

**Log levels:** `INFO` for normal request/response events, `ERROR`
(via `logger.exception`) for DataSF request failures.

**Important events logged:**
- Every nearby-trucks query (location + radius requested)
- The count of trucks returned
- Every DataSF API call's success (record count) or failure

**Error/exception logging:** `logger.exception(...)` is used for DataSF
failures specifically, so the full traceback is captured in the logs for
debugging, even though the API itself degrades gracefully to the caller.

**Sensitive data handling:** No sensitive/personal data is logged — only
coordinates, counts, and API call outcomes. No secrets, tokens, or user
data are ever written to logs.

---

# 18. Security

**Secrets/environment variables:** `DJANGO_SECRET_KEY` and
`DATASF_APP_TOKEN` are read from environment variables, never hardcoded.
`.env` is git-ignored; only `.env.example` (safe placeholders) is
committed.

**Input validation:** All incoming query parameters are validated via DRF
serializers before use — type-checked and range-checked (`lat`/`lon`
bounds, `radius_km` bounds).

**Production security settings:** `DJANGO_DEBUG=false` in production
(never exposes Django's debug error pages), `DJANGO_ALLOWED_HOSTS`
restricted to the actual deployed hostname.

**CORS/CSRF:** `django-cors-headers` restricts which frontend origin(s)
may call the API (`CORS_ALLOWED_ORIGINS`), rather than allowing all
origins. CSRF protection is Django's default (relevant mainly to the admin
panel, since this API is a public read-only `GET` endpoint with no
state-changing requests).

**HTTPS:** Enforced by Render's platform for both the backend and frontend
in production (Render terminates TLS automatically); local development
uses plain HTTP as normal.

---

# 19. Deployment

**Deployment platform:** Render

**Backend deployment:** Render Web Service, Python runtime.
- Root directory: `backend`
- Build command: `pip install -r requirements.txt && python manage.py migrate`
- Start command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`

**Frontend deployment:** Render Static Site.
- Root directory: `frontend`
- Build command: `npm install && npm run build`
- Publish directory: `.`

**Production configuration:** `DJANGO_DEBUG=false`, `DJANGO_ALLOWED_HOSTS`
restricted to the Render domain, `CORS_ALLOWED_ORIGINS` set to the deployed
frontend's URL specifically (not left wide open).

**Environment variables:** Set directly in Render's dashboard for each
service (see Section 12 for the full list) — never committed to the repo.

**Live URL:**  https://food-trucks-1.onrender.com/

---

# 20. Design Decisions

**Framework choices:** Django REST Framework over Flask/FastAPI — chosen
partly because the role is titled "Python Backend Developer" and DRF is
explicitly listed among KJBN's familiar technologies, and partly for its
batteries-included validation/serialization tooling.

**Architecture choices:** No Django Models, no Templates — this is
intentionally an API-only backend paired with a genuinely separate
frontend app (per the Full-stack track), so server-rendered HTML would
have been redundant, and there's no local data to persist since results
are always fetched live.

**Service layer:** Split out from `views.py` specifically so the "nearby
trucks" logic has zero HTTP/Django dependencies — independently
unit-testable, and reusable outside the API context if ever needed.

**Datasource layer:** Abstracted behind an interface primarily to support
a clean test double (`DummyFoodTruckDataSource`) for fast, network-free
tests — not because multiple production data sources were expected. A
deliberate, small amount of extra structure that paid for itself in
testability.

**Mapping solution:** Leaflet + OpenStreetMap over Google Maps — no API
key or billing account required, fully free, sufficient for this scope.

**Other important decisions:** Live DataSF fetch on every request instead
of caching in a local database — simpler, always-current data, at the cost
of slightly higher latency per request and dependency on DataSF's uptime.
See Trade-offs below.

---
