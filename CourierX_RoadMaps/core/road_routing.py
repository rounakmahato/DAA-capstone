"""OSRM road-network routing integration."""
import requests

OSRM_BASE_URL = "https://router.project-osrm.org"

class RoadRoutingError(RuntimeError):
    pass

def get_osrm_route(locations, timeout=15):
    """Trace an already ordered list of stops along drivable roads."""
    if len(locations) < 2:
        raise RoadRoutingError("At least two locations are required.")
    coords = ";".join(
        f"{float(p['longitude']):.6f},{float(p['latitude']):.6f}" for p in locations
    )
    try:
        response = requests.get(
            f"{OSRM_BASE_URL}/route/v1/driving/{coords}",
            params={"overview":"full","geometries":"geojson","steps":"false"},
            timeout=timeout,
            headers={"User-Agent":"CourierX-Academic-Prototype/1.0"},
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise RoadRoutingError(f"Road routing API request failed: {exc}") from exc
    except ValueError as exc:
        raise RoadRoutingError("Road routing API returned invalid JSON.") from exc
    if payload.get("code") != "Ok" or not payload.get("routes"):
        raise RoadRoutingError(payload.get("message","No driving route found."))
    route=payload["routes"][0]
    coords=route.get("geometry",{}).get("coordinates",[])
    if not coords:
        raise RoadRoutingError("The API returned no road geometry.")
    return {"coordinates":coords, "distance_km":float(route["distance"])/1000,
            "duration_minutes":float(route["duration"])/60, "source":"OSRM"}
