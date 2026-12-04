
import random

# GEA - SOLAR PANEL ANGLE OPTIMIZATION

# Parameters
POP_SIZE = 30
GENES = 8
GENERATIONS = 50
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.02

random.seed(42)


# Gene Expression: Binary chromosome to angle
def express(chromosome):
    binary = "".join(map(str, chromosome))
    decimal = int(binary, 2)

    angle = (decimal / (2**GENES - 1)) * 60
    return angle


# Objective function: Maximize efficiency
def fitness(chromosome):
    angle = express(chromosome)
    return 100 - ((angle - 30) / 3)**2


# Generate initial population
population = [
    [random.randint(0, 1) for _ in range(GENES)]
    for _ in range(POP_SIZE)
]


# Selection: Tournament selection
def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)


# Crossover: One-point crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, GENES - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2

    return parent1[:], parent2[:]


# Mutation: Flip a binary gene
def mutation(child):
    for i in range(GENES):
        if random.random() < MUTATION_RATE:
            child[i] = 1 - child[i]

    return child


# Initial evaluation
initial_best = max(population, key=fitness)
initial_fitness = fitness(initial_best)

best_chromosome = initial_best[:]
print("Harsh Bafna - 1BM24CS357")
print("=" * 48)
print("   GEA - SOLAR PANEL OPTIMIZATION")
print("=" * 48)

print("\nINITIAL POPULATION")
print("-" * 48)
print("Population Size:", POP_SIZE)
print("Number of Genes:", GENES)
print("Crossover Rate:", CROSSOVER_RATE)
print("Mutation Rate:", MUTATION_RATE)
print("Generations:", GENERATIONS)

print("\nInitial Best Chromosome:",
      "".join(map(str, initial_best)))
print("Initial Best Angle:", round(express(initial_best), 2))
print("Initial Efficiency:", round(initial_fitness, 4))


# Gene Expression Algorithm
for generation in range(1, GENERATIONS + 1):

    new_population = []

    # Elitism: Preserve the best chromosome
    current_best = max(population, key=fitness)
    new_population.append(current_best[:])

    while len(new_population) < POP_SIZE:

        # Select parents
        parent1 = selection(population)
        parent2 = selection(population)

        # Crossover
        child1, child2 = crossover(parent1, parent2)

        # Mutation
        child1 = mutation(child1)
        child2 = mutation(child2)

        # Add offspring
        new_population.append(child1)

        if len(new_population) < POP_SIZE:
            new_population.append(child2)

    # Replace old population
    population = new_population

    # Evaluate new population
    current_best = max(population, key=fitness)

    # Track the best solution
    if fitness(current_best) > fitness(best_chromosome):
        best_chromosome = current_best[:]

    # Display progress
    if generation % 10 == 0:
        print("\nGeneration", generation,
              "| Best Efficiency:",
              round(fitness(best_chromosome), 4))


# Final results
best_angle = express(best_chromosome)
best_fitness = fitness(best_chromosome)

improvement = (
    (best_fitness - initial_fitness) /
    max(abs(initial_fitness), 0.0001)
) * 100


# FINAL OUTPUT

print("\n" + "=" * 48)
print("          FINAL RESULTS")
print("=" * 48)

print("Best Chromosome:",
      "".join(map(str, best_chromosome)))

print("Optimal Panel Angle:",
      round(best_angle, 2), "degrees")

print("Maximum Efficiency:",
      round(best_fitness, 4), "%")

print("Initial Efficiency:",
      round(initial_fitness, 4), "%")

print("Improvement:",
      round(improvement, 2), "%")

print("Total Generations:", GENERATIONS)

print("\nTHEORETICAL OPTIMUM")
print("-" * 48)
print("Optimal Angle: 30 degrees")
print("Maximum Efficiency: 100%")

print("\nOPTIMIZATION STATUS")
if best_fitness >= 99:
    print("Excellent Optimization!")
else:
    print("Good Solution Found!")

print("=" * 48)
