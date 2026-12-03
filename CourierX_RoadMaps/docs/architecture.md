# Architecture

`app.py`` is the Streamlit presentation layer. It manages session data and invokes `core.planner.plan`.

`core/` contains validation, geographic distance, integrated planning, and benchmarking.

`algorithms/` contains standalone algorithm implementations: sorting, knapsack, Dijkstra, and route heuristics.

The planning pipeline validates input, sorts parcels, packs parcels, builds a graph for selected destinations, computes shortest paths, creates a Nearest Neighbor tour, and applies 2-opt.


## Road-map API integration
After the heuristic selects the stop order, `core/road_routing.py` requests a driving route from OSRM. The response provides GeoJSON road geometry, road distance, and estimated duration. Plotly renders that road trace over OpenStreetMap tiles. API failures are caught and the straight-line route remains available.
