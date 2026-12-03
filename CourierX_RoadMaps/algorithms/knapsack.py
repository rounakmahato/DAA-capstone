"""Exact 0/1 knapsack with discretized weight and volume capacities."""
from dataclasses import dataclass

@dataclass
class PackingResult:
    selected: list[dict]
    rejected: list[dict]
    utility: int
    total_weight: float
    total_volume: float
    weight_capacity: float
    volume_capacity: float
    weight_unit: float
    volume_unit: float

def parcel_utility(parcel: dict) -> int:
    """Priority-driven utility, with a small urgency bonus for deadlines."""
    base = {"Critical": 100, "High": 70, "Medium": 40, "Low": 15}.get(
        str(parcel.get("priority", "Medium")), 40)
    if parcel.get("deadline"):
        base += 10
    return base

def knapsack_2d(parcels: list[dict], weight_capacity: float, volume_capacity: float,
                weight_unit: float = 0.1, volume_unit: float = 0.1) -> PackingResult:
    """
    0/1 DP over discretized weight and volume.
    Units are rounded UP per parcel, capacities DOWN, so feasibility is conservative.
    Runtime O(n * W * V); memory O(W * V), plus reconstruction decisions.
    """
    if weight_capacity < 0 or volume_capacity < 0 or weight_unit <= 0 or volume_unit <= 0:
        raise ValueError("Capacities must be nonnegative and units must be positive.")
    W = int(weight_capacity / weight_unit + 1e-9)
    V = int(volume_capacity / volume_unit + 1e-9)
    # dp[w][v] = maximum utility; store choice snapshots for reconstruction.
    dp = [[0] * (V + 1) for _ in range(W + 1)]
    decisions = []
    for p in parcels:
        wt = float(p["weight"]); vol = float(p["volume"])
        if wt < 0 or vol < 0:
            raise ValueError("Parcel weight and volume must be nonnegative.")
        wi = int((wt + weight_unit - 1e-12) / weight_unit)
        vi = int((vol + volume_unit - 1e-12) / volume_unit)
        util = parcel_utility(p)
        chosen = [[False] * (V + 1) for _ in range(W + 1)]
        if wi <= W and vi <= V:
            for w in range(W, wi - 1, -1):
                for v in range(V, vi - 1, -1):
                    candidate = dp[w-wi][v-vi] + util
                    if candidate > dp[w][v]:
                        dp[w][v] = candidate
                        chosen[w][v] = True
        decisions.append((wi, vi, chosen))
    w, v = W, V
    selected_ids = set()
    for idx in range(len(parcels)-1, -1, -1):
        wi, vi, chosen = decisions[idx]
        if wi <= w and vi <= v and chosen[w][v]:
            selected_ids.add(str(parcels[idx]["parcel_id"]))
            w -= wi; v -= vi
    selected = [p for p in parcels if str(p["parcel_id"]) in selected_ids]
    rejected = [p for p in parcels if str(p["parcel_id"]) not in selected_ids]
    total_w = sum(float(p["weight"]) for p in selected)
    total_v = sum(float(p["volume"]) for p in selected)
    return PackingResult(selected, rejected, sum(parcel_utility(p) for p in selected),
                        total_w, total_v, weight_capacity, volume_capacity,
                        weight_unit, volume_unit)
