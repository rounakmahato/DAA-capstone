# Algorithm Explanation

## Parcel sorting
Merge Sort gives stable O(n log n) sorting. Insertion Sort is also implemented for comparison and is efficient on small or nearly sorted input.

## 0/1 Knapsack Dynamic Programming
Each parcel is either selected once or not selected. The DP maximizes priority utility under discretized weight and volume limits. Complexity O(nWV), where W and V are capacity units.

## Dijkstra
The graph has delivery points as vertices and nonnegative Haversine distances as edge weights. A min-heap selects the closest unsettled vertex. With a binary heap, complexity is O((V+E) log V).

## Nearest Neighbor
Starting from the depot, repeatedly visit the nearest unvisited stop. This creates a valid closed tour but may be suboptimal.

## 2-opt
Try reversing route segments when it reduces total distance. This is a local improvement heuristic and does not guarantee a global optimum.
