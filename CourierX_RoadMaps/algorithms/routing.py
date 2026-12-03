"""Approximate multi-stop route using nearest neighbor and 2-opt."""
def route_distance(route: list[str], distances: dict[tuple[str, str], float]) -> float:
    return sum(distances[(route[i], route[i+1])] for i in range(len(route)-1))

def nearest_neighbor(nodes: list[str], depot: str, distances: dict[tuple[str, str], float]) -> list[str]:
    unvisited = set(nodes)
    unvisited.discard(depot)
    route = [depot]
    current = depot
    while unvisited:
        nxt = min(unvisited, key=lambda node: distances[(current, node)])
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    route.append(depot)
    return route

def two_opt(route: list[str], distances: dict[tuple[str, str], float]) -> list[str]:
    """First-improvement 2-opt; depot remains at both ends."""
    best = route.copy()
    improved = True
    while improved:
        improved = False
        for i in range(1, len(best)-2):
            for j in range(i+1, len(best)-1):
                a, b = best[i-1], best[i]
                c, d = best[j], best[j+1]
                old = distances[(a,b)] + distances[(c,d)]
                new = distances[(a,c)] + distances[(b,d)]
                if new + 1e-9 < old:
                    best[i:j+1] = reversed(best[i:j+1])
                    improved = True
                    break
            if improved:
                break
    return best
