"""Dijkstra shortest paths, implemented with a min-priority heap."""
import heapq
import math

def dijkstra(graph: dict[str, dict[str, float]], source: str):
    if source not in graph:
        raise ValueError(f"Unknown source node: {source}")
    distances = {node: math.inf for node in graph}
    previous = {node: None for node in graph}
    distances[source] = 0.0
    heap = [(0.0, source)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires nonnegative edge weights.")
            candidate = dist + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(heap, (candidate, neighbor))
    return distances, previous

def reconstruct_path(previous: dict, target: str) -> list[str]:
    if target not in previous:
        raise ValueError(f"Unknown target node: {target}")
    path, node = [], target
    while node is not None:
        path.append(node)
        node = previous[node]
    return list(reversed(path)) if path and path[-1] is not None else []
