# CourierX — Intelligent Courier Planning System

Academic prototype integrating sorting, dynamic programming, graph algorithms, and approximation techniques.

## Features
- Parcel prioritization with Merge Sort
- 0/1 knapsack DP with weight and volume constraints
- Haversine distance-weighted graph
- Dijkstra shortest paths
- Nearest Neighbor route + 2-opt improvement
- Interactive Streamlit dashboard and route map
- Local sorting benchmark

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV schemas
Parcels: `parcel_id,destination_id,weight,volume,priority,value,deadline`
Locations: `location_id,name,latitude,longitude,is_depot`

Priority values: Critical, High, Medium, Low.

## Algorithm notes
- Knapsack DP discretizes weight and volume. Parcel resource usage rounds upward and capacity rounds downward, so the constraint is conservative. Complexity is O(nWV).
- Dijkstra computes shortest paths in a complete graph whose edge weights are Haversine distances.
- Nearest Neighbor creates a feasible closed tour; 2-opt improves it locally but does not guarantee global optimality.
- Runtime benchmark measures sorting algorithms on seeded data. Other runtime values are measured per planning run.

## Limitations
Distances are straight-line geographic distances, not road distances. ETA is distance divided by user-configured average speed and does not include traffic or stop service time. DP capacity discretization may exclude some feasible combinations due to rounding.


## Real road-map routing (optional)
Enable **Trace route on real road maps** in the planner. CourierX sends the ordered stop coordinates to the OSRM driving route API and draws its road-following GeoJSON geometry over OpenStreetMap tiles. It also displays road distance and OSRM's estimated driving duration. Internet access is required.

The Nearest Neighbor + 2-opt algorithms still determine the stop order; OSRM traces that fixed order along roads and does not guarantee an optimal multi-stop road route. The public OSRM demo server is best-effort and subject to usage limits. For production use, deploy your own OSRM instance or use a routing provider under its service terms. If the API is unavailable, the app falls back to straight-line visualization.
