
import random

routers = ["R1", "R2", "R3", "R4", "R5"]
start, end = 0, 4

dist = [
    [0, 2, 5, 7, 8],
    [2, 0, 3, 6, 4],
    [5, 3, 0, 2, 6],
    [7, 6, 2, 0, 3],
    [8, 4, 6, 3, 0]
]

n = len(routers)
ants = 10
iterations = 50
alpha = 1
beta = 2
rho = 0.1
Q = 1

pheromone = [[1.0] * n for _ in range(n)]
best_route = None
best_cost = float("inf")

for _ in range(iterations):
    for ant in range(ants):
        route = [start]
        current = start

        while current != end:
            choices = [j for j in range(n)
                       if j not in route and dist[current][j] > 0]

            if not choices:
                break

            weights = [
                pheromone[current][j]**alpha *
                (1 / dist[current][j])**beta
                for j in choices
            ]

            next_city = random.choices(
                choices, weights=weights
            )[0]

            route.append(next_city)
            current = next_city

        if current != end:
            continue

        cost = sum(dist[route[i]][route[i+1]]
                   for i in range(len(route)-1))

        if cost < best_cost:
            best_cost = cost
            best_route = route[:]

        for i in range(len(route)-1):
            a, b = route[i], route[i+1]
            pheromone[a][b] += Q / cost
            pheromone[b][a] += Q / cost

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

print("Harsh Bafna - 1BM24CS357")
print("=" * 38)
print("   ACO - NETWORK ROUTING")
print("=" * 38)
print("Source Router:", routers[start])
print("Destination Router:", routers[end])
print("Best Route:",
      " -> ".join(routers[i] for i in best_route))
print("Minimum Routing Cost:", best_cost)
print("Fitness Value:", round(1 / best_cost, 4))
print("Alpha:", alpha)
print("Beta:", beta)
print("Evaporation Rate:", rho)
print("Ants:", ants)
print("Iterations:", iterations)
print("=" * 38)
