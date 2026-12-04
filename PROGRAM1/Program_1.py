
import random
import math

# Cities and their coordinates
cities = {
    "Bengaluru": (0, 0),
    "Mysuru": (2, 3),
    "Chennai": (6, 1),
    "Hyderabad": (5, 5),
    "Pune": (1, 7),
    "Mumbai": (0, 5)
}

START = "Bengaluru"
others = [city for city in cities if city != START]

POP_SIZE = 50
GENERATIONS = 100
MUTATION_RATE = 0.1


# Calculate distance between two cities
def distance(a, b):
    x1, y1 = cities[a]
    x2, y2 = cities[b]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)


# Calculate total distance of a route
def route_distance(route):
    full_route = [START] + route + [START]
    total = 0

    for i in range(len(full_route) - 1):
        total += distance(full_route[i], full_route[i + 1])

    return total


# Fitness: shorter routes have higher fitness
def fitness(route):
    return 1 / route_distance(route)


# Create random population
population = [
    random.sample(others, len(others))
    for _ in range(POP_SIZE)
]

initial_best = min(population, key=route_distance)


# Genetic Algorithm
for generation in range(GENERATIONS):

    # Selection: choose the best individuals
    population.sort(key=fitness, reverse=True)
    new_population = population[:2]  # Elitism

    while len(new_population) < POP_SIZE:

        parent1 = random.choice(population[:POP_SIZE // 2])
        parent2 = random.choice(population[:POP_SIZE // 2])

        # Crossover: combine two parents
        point = random.randint(1, len(others) - 1)
        child = parent1[:point]

        for city in parent2:
            if city not in child:
                child.append(city)

        # Mutation: swap two cities
        if random.random() < MUTATION_RATE:
            i, j = random.sample(range(len(child)), 2)
            child[i], child[j] = child[j], child[i]

        new_population.append(child)

    population = new_population


# Display the best route
best_route = min(population, key=route_distance)
final_route = [START] + best_route + [START]

print("Harsh Bafna - 1BM24CS357")
print("GENETIC ALGORITHM - ROUTE OPTIMIZATION")
print("-" * 40)
print("Initial Best Distance:",
      round(route_distance(initial_best), 2))

print("\nOptimized Route:")
print(" -> ".join(final_route))

print("\nMinimum Distance:",
      round(route_distance(best_route), 2))
print("Fitness Value:",
      round(fitness(best_route), 4))
