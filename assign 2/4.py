# Travelling Salesman Problem using Brute Force
# 5 cities: A, B, C, D, E

# Step 1: Distance matrix
dist = [
    [0, 10, 15, 20, 8],
    [10, 0, 35, 25, 5],
    [15, 35, 0, 30, 12],
    [20, 25, 30, 0, 6],
    [8, 5, 12, 6, 0]
]

cities = ['A', 'B', 'C', 'D', 'E']
n = len(cities)

# Step 2: Function to find permutations (manual)
def permutations(lst):
    if len(lst) == 1:
        return [lst]
    result = []
    for i in range(len(lst)):
        current = lst[i]
        remaining = lst[:i] + lst[i+1:]
        for p in permutations(remaining):
            result.append([current] + p)
    return result


# Step 3: Calculate the cost of a given route
def route_cost(route):
    cost = 0
    for i in range(len(route) - 1):
        cost += dist[route[i]][route[i + 1]]
    cost += dist[route[-1]][route[0]]  # return to start
    return cost


# Step 4:  brute-force TSP 
def tsp():
    all_routes = permutations([1, 2, 3, 4])  # exclude city A (0)
    min_cost = 999999
    best_route = []

    for route in all_routes:
        full_route = [0] + route  # start from A
        cost = route_cost(full_route)
        if cost < min_cost:
            min_cost = cost
            best_route = full_route

    return best_route, min_cost


# Step 5: Run and display result
best_route, min_cost = tsp()

# Print route using city names
print("Shortest Path:", end=" ")
for i in range(len(best_route)):
    print(cities[best_route[i]], end=" -> ")
print(cities[best_route[0]])  # return to start
print("Minimum Cost:", min_cost)
