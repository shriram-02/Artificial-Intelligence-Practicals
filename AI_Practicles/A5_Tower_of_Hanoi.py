
# A5: Tower of Hanoi using State Space Search

def tower_of_hanoi(n, source, auxiliary, destination, moves):

    if n == 1:
        moves.append((source, destination))
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary, moves)

    moves.append((source, destination))

    tower_of_hanoi(n - 1, auxiliary, source, destination, moves)


# Initial State
n = 3

rods = {
    "A": list(range(n, 0, -1)),
    "B": [],
    "C": []
}

moves = []

print("Initial State:", rods)

# Generate solution using state space search
tower_of_hanoi(n, "A", "B", "C", moves)

# Display each state transition
print("\nState Space Search:")

for step, (source, destination) in enumerate(moves, start=1):

    disk = rods[source].pop()
    rods[destination].append(disk)

    print("\nStep", step)
    print("Move Disk", disk, "from", source, "to", destination)
    print("Current State:", rods)

print("\nFinal State:", rods)
print("Total Moves:", len(moves))
print("Goal State Reached Successfully!")
