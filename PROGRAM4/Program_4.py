
import math
import random

# SOLAR PANEL TILT OPTIMIZATION
# Using Cuckoo Search Algorithm

random.seed(7)

# Solar data: (sun elevation, solar irradiance)
solar_data = [
    (15, 250),
    (25, 450),
    (38, 650),
    (50, 800),
    (58, 850),
    (52, 750),
    (40, 550),
    (25, 300)
]

# CSA PARAMETERS
N = 25
PA = 0.25
ITERATIONS = 150
STEP_SIZE = 5
BETA = 1.5

# Calculate Levy distribution parameter
sigma = (
    math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2) /
    (math.gamma((1 + BETA) / 2) * BETA *
     2 ** ((BETA - 1) / 2))
) ** (1 / BETA)


# FITNESS FUNCTION
def energy(tilt):
    total = 0

    for elevation, irradiance in solar_data:
        angle = tilt - (90 - elevation)

        # Calculate effective sunlight received
        sunlight = max(0, math.cos(math.radians(angle)))

        total += irradiance * sunlight

    return total


# LEVY FLIGHT
def levy_flight():
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / BETA))


# INITIALIZE NESTS
nests = [random.uniform(0, 90) for _ in range(N)]

best_nest = max(nests, key=energy)
best_score = energy(best_nest)

print("=" * 55)
print("       SOLAR PANEL OPTIMIZATION USING CUCKOO SEARCH")
print("=" * 55)

print("\nInitial population:", N)
print("Discovery probability:", PA)
print("Maximum iterations:", ITERATIONS)

print("\nStarting optimization...\n")


# MAIN CUCKOO SEARCH LOOP
for iteration in range(1, ITERATIONS + 1):

    # Generate new solutions using Levy Flight
    for i in range(N):

        new_nest = nests[i] + STEP_SIZE * levy_flight()

        # Keep tilt within 0 to 90 degrees
        new_nest = max(0, min(90, new_nest))

        # Select a random existing nest
        j = random.randrange(N)

        # Replace if the new solution is better
        if energy(new_nest) > energy(nests[j]):
            nests[j] = new_nest

    # Sort nests by fitness
    nests.sort(key=energy, reverse=True)

    # Abandon the worst nests
    abandon_count = int(PA * N)

    for i in range(N - abandon_count, N):
        nests[i] = random.uniform(0, 90)

    # Update best solution
    current_best = max(nests, key=energy)

    if energy(current_best) > best_score:
        best_nest = current_best
        best_score = energy(best_nest)

    # Display progress
    if iteration % 30 == 0:
        print(
            f"Iteration {iteration:3d} | "
            f"Best Tilt: {best_nest:6.2f} degrees | "
            f"Energy: {best_score:9.2f} Wh/m2"
        )


# FINAL RESULTS
print("Harsh Bafna - 1BM24CS357")
print("\n" + "=" * 55)
print("                 OPTIMIZATION RESULTS")
print("=" * 55)

print(f"\n  Optimal Panel Tilt : {best_nest:.2f} degrees")
print(f"  Maximum Energy     : {best_score:.2f} Wh/m2")

print("\n" + "-" * 55)
print("           COMPARISON OF PANEL TILT ANGLES")
print("-" * 55)

print(f"{'Tilt':<12}{'Energy (Wh/m2)':<20}{'Performance'}")
print("-" * 55)

angles = [0, 15, 30, 45, 60, 75, 90]

for angle in angles:
    score = energy(angle)
    bar = "#" * int((score / best_score) * 25)

    print(f"{angle:<12}{score:<20.2f}{bar}")

print("-" * 55)

print("\nRecommended tilt angle:",
      f"{best_nest:.2f} degrees")

print("Optimization completed successfully!")
print("=" * 55)
