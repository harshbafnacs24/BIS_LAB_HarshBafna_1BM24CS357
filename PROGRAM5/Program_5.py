
import random
import math

# GWO - UAV PATH OPTIMIZATION

# Starting and destination coordinates
start = (0, 0)
goal = (10, 10)

# Obstacles: (x, y, radius)
obstacles = [
    (4, 4, 1.5),
    (7, 7, 1.2)
]

# GWO parameters
wolves = 20
iterations = 100
dimensions = 6       # 3 waypoints, each with x and y
lower = 0
upper = 10

random.seed(42)


# Calculate distance between two points
def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0])**2 +
        (p1[1] - p2[1])**2
    )


# Find minimum distance from a point to a line segment
def segment_distance(a, b, center):
    dx = b[0] - a[0]
    dy = b[1] - a[1]

    if dx == 0 and dy == 0:
        return distance(a, center)

    t = ((center[0] - a[0]) * dx +
         (center[1] - a[1]) * dy) / (dx*dx + dy*dy)

    t = max(0, min(1, t))

    nearest = (a[0] + t * dx, a[1] + t * dy)

    return distance(nearest, center)


# Calculate path cost
def fitness(position):
    points = [start]

    for i in range(0, dimensions, 2):
        points.append((position[i], position[i+1]))

    points.append(goal)

    # Calculate total path length
    total_distance = sum(
        distance(points[i], points[i+1])
        for i in range(len(points)-1)
    )

    # Obstacle avoidance penalty
    penalty = 0
    safety_margin = 0.5

    for i in range(len(points)-1):
        for ox, oy, radius in obstacles:
            d = segment_distance(
                points[i], points[i+1], (ox, oy)
            )

            safe_distance = radius + safety_margin

            if d < safe_distance:
                penalty += 500 * (safe_distance - d)**2

    return total_distance + penalty


# Initialize wolf population
population = [
    [random.uniform(lower, upper)
     for _ in range(dimensions)]
    for _ in range(wolves)
]

initial_best = min(population, key=fitness)
initial_cost = fitness(initial_best)

# Grey Wolf Optimization
for iteration in range(iterations):

    population.sort(key=fitness)

    alpha = population[0][:]
    beta = population[1][:]
    delta = population[2][:]

    # Decrease control parameter from 2 to 0
    a = 2 - 2 * iteration / iterations

    new_population = []

    for wolf in population:

        new_position = []

        for j in range(dimensions):

            r1 = random.random()
            r2 = random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[j] - wolf[j])
            X1 = alpha[j] - A1 * D_alpha

            r1 = random.random()
            r2 = random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[j] - wolf[j])
            X2 = beta[j] - A2 * D_beta

            r1 = random.random()
            r2 = random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[j] - wolf[j])
            X3 = delta[j] - A3 * D_delta

            # Average position guided by three leaders
            new_value = (X1 + X2 + X3) / 3

            new_value = max(lower, min(upper, new_value))
            new_position.append(new_value)

        new_population.append(new_position)

    population = new_population


# Find final best solution
population.sort(key=fitness)
best = population[0]

best_cost = fitness(best)

# Construct final route
route = [start]

for i in range(0, dimensions, 2):
    route.append((best[i], best[i+1]))

route.append(goal)

# Calculate actual distance
path_distance = sum(
    distance(route[i], route[i+1])
    for i in range(len(route)-1)
)

# Calculate minimum clearance from obstacles
minimum_clearance = float("inf")

for i in range(len(route)-1):
    for ox, oy, radius in obstacles:
        d = segment_distance(
            route[i], route[i+1], (ox, oy)
        )
        minimum_clearance = min(
            minimum_clearance, d - radius
        )

# Calculate fitness and improvement
fitness_value = 1 / (1 + best_cost)

improvement = (
    (initial_cost - best_cost) / initial_cost
) * 100

# Identify final leaders
population.sort(key=fitness)

alpha_cost = fitness(population[0])
beta_cost = fitness(population[1])
delta_cost = fitness(population[2])


# DISPLAY RESULTS
print("Harsh Bafna - 1BM24CS357")
print("=" * 48)
print("       GREY WOLF OPTIMIZER - UAV")
print("             PATH OPTIMIZATION")
print("=" * 48)

print("\nUAV MISSION DETAILS")
print("-" * 48)
print("Starting Position :", start)
print("Destination       :", goal)
print("Number of Obstacles:", len(obstacles))
print("Number of Waypoints:", dimensions // 2)

print("\nGWO PARAMETERS")
print("-" * 48)
print("Number of Wolves  :", wolves)
print("Iterations        :", iterations)
print("Dimensions        :", dimensions)
print("Search Range      :", lower, "to", upper)

print("\nWOLF HIERARCHY - FINAL GENERATION")
print("-" * 48)
print("Alpha Wolf Cost   :", round(alpha_cost, 4))
print("Beta Wolf Cost    :", round(beta_cost, 4))
print("Delta Wolf Cost   :", round(delta_cost, 4))

print("\nOPTIMIZATION RESULTS")
print("-" * 48)
print("Initial Best Cost :", round(initial_cost, 4))
print("Optimized Cost    :", round(best_cost, 4))
print("Path Distance     :", round(path_distance, 4))
print("Fitness Value     :", round(fitness_value, 6))
print("Improvement       :", round(improvement, 2), "%")

print("\nOPTIMIZED UAV ROUTE")
print("-" * 48)

for i, point in enumerate(route):
    if i == 0:
        print("START :", tuple(round(v, 2) for v in point))
    elif i == len(route)-1:
        print("GOAL  :", tuple(round(v, 2) for v in point))
    else:
        print("WP", i, "  :", tuple(round(v, 2) for v in point))

print("\nOBSTACLE SAFETY")
print("-" * 48)
print("Minimum Obstacle Clearance:",
      round(minimum_clearance, 3))

if minimum_clearance >= 0.5:
    print("Status: SAFE ROUTE")
elif minimum_clearance >= 0:
    print("Status: NO COLLISION, BUT SAFETY MARGIN NOT MET")
else:
    print("Status: OBSTACLE VIOLATION")

print("=" * 48)
print("          OPTIMIZATION COMPLETED")
print("=" * 48)
