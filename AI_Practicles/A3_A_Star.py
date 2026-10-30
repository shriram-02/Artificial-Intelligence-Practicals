
# A3: A* Search Algorithm for 8 Puzzle Problem

import heapq

# Initial and Goal States
initial_state = (1, 2, 3,
                 4, 0, 6,
                 7, 5, 8)

goal_state = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)


# Calculate Manhattan Distance Heuristic
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_index = goal_state.index(state[i])

            current_row = i // 3
            current_col = i % 3

            goal_row = goal_index // 3
            goal_col = goal_index % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


# Generate Possible Next States
def get_neighbors(state):

    neighbors = []
    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:

        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_zero = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_zero] = (
                new_state[new_zero],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# A* Search Algorithm
def a_star_search(start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristic(start), 0, start, [start])
    )

    visited = {}

    while priority_queue:

        f, g, current, path = heapq.heappop(priority_queue)

        if current == goal:
            return path

        if current in visited and visited[current] <= g:
            continue

        visited[current] = g

        for neighbor in get_neighbors(current):

            new_g = g + 1

            if neighbor not in visited or new_g < visited[neighbor]:

                new_f = new_g + heuristic(neighbor)

                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, neighbor, path + [neighbor])
                )

    return None


# Display Puzzle State
def display_state(state):

    for i in range(0, 9, 3):
        print(state[i:i+3])


# Main Program
print("A* Search Algorithm for 8 Puzzle Problem")

print("\nInitial State:")
display_state(initial_state)

print("\nGoal State:")
display_state(goal_state)

solution = a_star_search(initial_state, goal_state)

if solution:

    print("\nSolution Found!")

    for step, state in enumerate(solution):

        print("\nStep", step)
        display_state(state)

    print("\nTotal Moves:", len(solution) - 1)

else:
    print("\nNo Solution Found!")

print("\nA* Search Completed Successfully!")
