
# B2: Water Jug Problem using Depth-First Search (DFS)

# Jug capacities
JUG1 = 4
JUG2 = 3

# Target amount
TARGET = 2


def dfs(start):
    stack = [(start, [start])]
    visited = set()

    while stack:
        (x, y), path = stack.pop()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        # Check goal state
        if x == TARGET or y == TARGET:
            return path

        # Generate possible states
        next_states = [
            (JUG1, y),                       # Fill Jug 1
            (x, JUG2),                       # Fill Jug 2
            (0, y),                          # Empty Jug 1
            (x, 0),                          # Empty Jug 2
            (x - min(x, JUG2 - y),           # Pour Jug 1 into Jug 2
             y + min(x, JUG2 - y)),
            (x + min(y, JUG1 - x),           # Pour Jug 2 into Jug 1
             y - min(y, JUG1 - x))
        ]

        for state in next_states:
            if state not in visited:
                stack.append((state, path + [state]))

    return None


# Main Program
print("Water Jug Problem using DFS")

start = (0, 0)

print("Jug 1 Capacity:", JUG1, "Litres")
print("Jug 2 Capacity:", JUG2, "Litres")
print("Target Amount:", TARGET, "Litres")

solution = dfs(start)

if solution:
    print("\nSolution Found!")
    print("Sequence of States:")

    for step, state in enumerate(solution):
        print("Step", step, ":", state)

    print("\nTotal Steps:", len(solution) - 1)

else:
    print("\nNo Solution Found!")

print("\nDFS Execution Completed Successfully!")
