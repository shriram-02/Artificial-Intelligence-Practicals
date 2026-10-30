
# A7: Local Beam Search for Traveling Salesman Problem (TSP)

import random

# Distance matrix between cities
distance = [
    [0, 10, 15, 20, 25],
    [10, 0, 35, 25, 17],
    [15, 35, 0, 30, 28],
    [20, 25, 30, 0, 16],
    [25, 17, 28, 16, 0]
]

cities = len(distance)

# Calculate total tour distance
def calculate_distance(route):
    total = 0

    for i in range(len(route)):
        total += distance[route[i]][route[(i + 1) % len(route)]]

    return total


# Generate neighboring routes
def get_neighbors(route):
    neighbors = []

    for i in range(1, len(route)):
        for j in range(i + 1, len(route)):
            new_route = route[:]
            new_route[i], new_route[j] = new_route[j], new_route[i]
            neighbors.append(new_route)

    return neighbors


# Local Beam Search Algorithm
def local_beam_search(k, max_iterations):
    beam = []

    # Generate initial random routes
    for _ in range(k):
        route = list(range(cities))
        random.shuffle(route)
        beam.append(route)

    best_route = None
    best_distance = float('inf')

    for iteration in range(max_iterations):

        candidates = []

        for route in beam:
            candidates.extend(get_neighbors(route))

        if not candidates:
            break

        # Sort routes based on distance
        candidates.sort(key=calculate_distance)

        # Select best k routes
        beam = candidates[:k]

        current_distance = calculate_distance(beam[0])

        if current_distance < best_distance:
            best_distance = current_distance
            best_route = beam[0][:]

        print("Iteration", iteration + 1,
              "Best Distance:", best_distance)

    return best_route, best_distance


# Main Program
random.seed(42)

k = 3
max_iterations = 20

print("Traveling Salesman Problem")
print("Number of Cities:", cities)
print("Beam Width:", k)

best_route, best_distance = local_beam_search(
    k, max_iterations
)

print("\nBest Route:", best_route)
print("Best Tour Distance:", best_distance)
print("Local Beam Search Completed Successfully!")
