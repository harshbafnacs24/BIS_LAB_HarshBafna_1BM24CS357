
import random

# PCA - WEATHER FORECASTING

# Historical daily temperatures (in Celsius)
temperature = [
    27, 28, 29, 28, 30, 31, 29, 28, 27, 29,
    30, 32, 31, 30, 29, 28, 30, 31, 33, 32,
    31, 30, 29, 31, 32, 34, 33, 32, 31, 33
]

# PCA parameters
rows = 5
cols = 4
cells = rows * cols
iterations = 50

random.seed(42)


# Exponential smoothing prediction
def predict(alpha):
    level = temperature[0]
    errors = []

    for actual in temperature[1:]:
        forecast = level
        errors.append(abs(actual - forecast))

        level = alpha * actual + (1 - alpha) * level

    # Predict the next day's temperature
    next_temp = level

    # Mean Absolute Error
    mae = sum(errors) / len(errors)

    return mae, next_temp


# Initialize cells with random alpha values
grid = [
    [random.uniform(0, 1) for _ in range(cols)]
    for _ in range(rows)
]


# Evaluate fitness of all cells
def evaluate(grid):
    return [
        [predict(grid[i][j])[0] for j in range(cols)]
        for i in range(rows)
    ]


# Find neighbouring cells (up, down, left, right)
def get_neighbors(i, j):
    neighbors = []

    for di, dj in [(-1, 0), (1, 0),
                   (0, -1), (0, 1)]:

        ni = i + di
        nj = j + dj

        if 0 <= ni < rows and 0 <= nj < cols:
            neighbors.append((ni, nj))

    return neighbors


# Initial fitness evaluation
fitness = evaluate(grid)

initial_best = min(min(row) for row in fitness)
best_alpha = grid[
    min(range(rows), key=lambda i: min(fitness[i]))
][fitness[min(range(rows), key=lambda i: min(fitness[i]))].index(
    min(min(row) for row in fitness)
)]

# PCA optimization
for iteration in range(iterations):

    fitness = evaluate(grid)

    # Store updated states separately
    new_grid = [row[:] for row in grid]

    for i in range(rows):
        for j in range(cols):

            neighbors = get_neighbors(i, j)

            # Find the best neighbouring cell
            best_neighbor = min(
                neighbors,
                key=lambda p: fitness[p[0]][p[1]]
            )

            ni, nj = best_neighbor

            # Update current cell towards best neighbour
            new_alpha = (
                grid[i][j]
                + 0.5 * (grid[ni][nj] - grid[i][j])
                + random.uniform(-0.03, 0.03)
            )

            # Keep alpha between 0 and 1
            new_grid[i][j] = max(0, min(1, new_alpha))

    grid = new_grid


# Final fitness evaluation
fitness = evaluate(grid)

# Find the best cell in the final grid
best_i, best_j = min(
    ((i, j) for i in range(rows) for j in range(cols)),
    key=lambda p: fitness[p[0]][p[1]]
)

best_alpha = grid[best_i][best_j]
final_error, next_temperature = predict(best_alpha)

# Calculate improvement
improvement = (
    (initial_best - final_error) / initial_best
) * 100


# DISPLAY RESULTS
print("Harsh Bafna - 1BM24CS357")
print("=" * 45)
print("     PCA - WEATHER FORECASTING")
print("=" * 45)

print("\nWEATHER DATA")
print("-" * 45)
print("Historical Readings:", len(temperature))
print("Average Temperature:",
      round(sum(temperature) / len(temperature), 2), "C")
print("Last Recorded Temperature:",
      temperature[-1], "C")

print("\nPCA PARAMETERS")
print("-" * 45)
print("Grid Size:", str(rows) + " x " + str(cols))
print("Total Cells:", cells)
print("Iterations:", iterations)
print("Neighbourhood: Up, Down, Left, Right")

print("\nOPTIMIZATION RESULTS")
print("-" * 45)
print("Initial Best MAE:", round(initial_best, 4))
print("Optimized Alpha:", round(best_alpha, 4))
print("Final Prediction Error:", round(final_error, 4))
print("Fitness Value:", round(1 / (1 + final_error), 4))
print("Improvement:", round(improvement, 2), "%")

print("\nNEXT DAY WEATHER FORECAST")
print("-" * 45)
print("Predicted Temperature:",
      round(next_temperature, 2), "C")

print("\nBEST CELL LOCATION")
print("-" * 45)
print("Row:", best_i + 1)
print("Column:", best_j + 1)

print("\nFINAL CELL GRID (ALPHA VALUES)")
print("-" * 45)

for row in grid:
    print("  ".join(round(x, 3).__str__() for x in row))

print("=" * 45)
print("       FORECASTING COMPLETED")
print("=" * 45)
