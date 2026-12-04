
import random

def f(x):
    return (x - 5)**2 + 10

n = 10
iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5

pos = [random.uniform(0, 10) for _ in range(n)]
vel = [random.uniform(-1, 1) for _ in range(n)]

pbest = pos[:]
gbest = min(pbest, key=f)

initial_cost = f(gbest)

for step in range(iterations):
    for i in range(n):
        r1 = random.random()
        r2 = random.random()

        vel[i] = (w * vel[i]
                  + c1 * r1 * (pbest[i] - pos[i])
                  + c2 * r2 * (gbest - pos[i]))

        pos[i] += vel[i]
        pos[i] = max(0, min(10, pos[i]))

        if f(pos[i]) < f(pbest[i]):
            pbest[i] = pos[i]

        if f(pbest[i]) < f(gbest):
            gbest = pbest[i]

final_cost = f(gbest)
fitness = 1 / (1 + final_cost)
improvement = ((initial_cost - final_cost)
               / initial_cost) * 100
print("Harsh Bafna - 1BM24CS357")
print("=" * 40)
print(" PARTICLE SWARM OPTIMIZATION")
print("=" * 40)
print("Application: Motor Setting Optimization")
print("Particles:", n)
print("Iterations:", iterations)
print("-" * 40)
print("Initial Best Cost:", round(initial_cost, 4))
print("Optimal Setting:", round(gbest, 4))
print("Minimum Cost:", round(final_cost, 4))
print("Fitness Value:", round(fitness, 6))
print("Improvement:", round(improvement, 2), "%")
print("=" * 40)
