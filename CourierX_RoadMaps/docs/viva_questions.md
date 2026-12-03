# Viva Questions and Answers

1. **What is the project objective?** To select parcels within vehicle capacity and plan a low-distance delivery route.
2. **Why use sorting?** To rank parcels consistently by priority, deadline, and value.
3. **Why Merge Sort?** It offers stable O(n log n) performance.
4. **What is Insertion Sort's best case?** O(n) for nearly sorted input.
5. **What is 0/1 Knapsack?** Each item can be selected at most once.
6. **Why Dynamic Programming?** It reuses optimal subproblem results.
7. **What is parcel utility?** A numeric score representing delivery importance.
8. **Why include volume?** Parcels occupy space as well as having weight.
9. **Why discretize capacity?** DP requires finite integer state dimensions.
10. **What is the discretization tradeoff?** It can conservatively exclude some feasible combinations.
11. **What is a graph?** A structure of vertices connected by edges.
12. **What are vertices here?** The depot and delivery locations.
13. **What are edge weights?** Geographic distances between locations.
14. **Why Haversine?** It estimates great-circle distance from latitude and longitude.
15. **What is Dijkstra used for?** Finding shortest paths with nonnegative edge weights.
16. **Can Dijkstra handle negative edges?** No.
17. **What is a priority queue?** A structure that retrieves the minimum-priority item efficiently.
18. **What is TSP?** Finding a shortest tour visiting each required location and returning to start.
19. **Why approximation?** Exact TSP becomes expensive as stop count grows.
20. **What is Nearest Neighbor?** A heuristic that chooses the nearest unvisited stop.
21. **Does Nearest Neighbor guarantee optimality?** No.
22. **What is 2-opt?** A local search that reverses route segments to reduce distance.
23. **What is a closed tour?** A route that returns to the depot.
24. **How is route distance computed?** Sum of distances between consecutive stops.
25. **What is packing efficiency?** Used capacity divided by available capacity.
26. **Why validate data?** To prevent invalid references and algorithm failures.
27. **Why separate UI and algorithms?** To improve testing, reuse, and maintainability.
28. **How is runtime measured?** With `time.perf_counter()`.
29. **Why are measured times variable?** Hardware, process load, and input characteristics differ.
30. **What are project limitations?** Straight-line distance, simplified ETA, and heuristic routing.
31. **How could it be improved?** Road-network routing, traffic-aware ETA, time windows, and multi-vehicle planning.
32. **What is scalability concern for DP?** Runtime and memory grow with discretized capacities.
33. **Why benchmark sorting?** To compare empirical performance on identical data.
34. **What happens if several parcels share a destination?** The route visits that destination once.
35. **What is future scope?** Real road maps, fleet allocation, and live parcel tracking.
