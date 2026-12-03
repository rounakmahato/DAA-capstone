"""Integrated courier planning pipeline."""
from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack_2d
from algorithms.dijkstra import dijkstra, reconstruct_path
from algorithms.routing import nearest_neighbor, two_opt, route_distance
from core.distance import haversine_km
from core.validation import validate_data
import time

def priority_key(p):
    rank = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}
    return (rank.get(str(p.get("priority")), 2), p.get("deadline") or "9999-12-31", -float(p.get("value", 0)))

def plan(parcels, locations, depot_id, weight_capacity, volume_capacity, speed_kmh=30):
    errors = validate_data(parcels, locations)
    if errors: raise ValueError("\\n".join(errors))
    loc_map = {str(x["location_id"]): x for x in locations}
    if depot_id not in loc_map: raise ValueError("Selected depot is not in locations.")
    t0 = time.perf_counter()
    sorted_parcels = merge_sort(parcels, priority_key)
    sorting_time = time.perf_counter() - t0
    t0 = time.perf_counter()
    packing = knapsack_2d(sorted_parcels, weight_capacity, volume_capacity)
    packing_time = time.perf_counter() - t0
    stop_ids = sorted(set(str(p["destination_id"]) for p in packing.selected) - {depot_id})
    nodes = [depot_id] + stop_ids
    distance_matrix = {}
    graph = {n: {} for n in nodes}
    for i, a in enumerate(nodes):
        for b in nodes[i+1:]:
            d = haversine_km(loc_map[a], loc_map[b])
            distance_matrix[(a,b)] = distance_matrix[(b,a)] = d
            graph[a][b] = graph[b][a] = d
    t0 = time.perf_counter()
    dijkstra_result = dijkstra(graph, depot_id)
    shortest_paths = {node: reconstruct_path(dijkstra_result[1], node) for node in nodes}
    dijkstra_time = time.perf_counter() - t0
    if len(nodes) == 1:
        initial_route = final_route = [depot_id, depot_id]
    else:
        t0 = time.perf_counter()
        initial_route = nearest_neighbor(nodes, depot_id, distance_matrix)
        nn_time = time.perf_counter() - t0
        t0 = time.perf_counter()
        final_route = two_opt(initial_route, distance_matrix)
        two_opt_time = time.perf_counter() - t0
    if len(nodes) == 1:
        nn_time = two_opt_time = 0.0
    initial_distance = route_distance(initial_route, distance_matrix) if len(nodes) > 1 else 0.0
    final_distance = route_distance(final_route, distance_matrix) if len(nodes) > 1 else 0.0
    return {
        "sorted_parcels": sorted_parcels, "packing": packing,
        "locations": loc_map, "route": final_route, "initial_route": initial_route,
        "initial_distance": initial_distance, "final_distance": final_distance,
        "estimated_hours": final_distance / speed_kmh if speed_kmh > 0 else None,
        "distance_matrix": distance_matrix, "graph": graph,
        "shortest_paths": shortest_paths,
        "timings": {"sorting": sorting_time, "packing_dp": packing_time,
                    "dijkstra": dijkstra_time, "nearest_neighbor": nn_time, "two_opt": two_opt_time}
    }
