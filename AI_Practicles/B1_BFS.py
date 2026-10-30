
# B1: Robot Path Planning using Breadth-First Search (BFS)

from collections import deque

# Grid: 0 = Free Cell, 1 = Obstacle
grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

# Starting and Goal positions
start = (0, 0)
goal = (3, 3)

# BFS Algorithm
def bfs(grid, start, goal):

    rows = len(grid)
    cols = len(grid[0])

    queue = deque([(start, [start])])
    visited = {start}

    # Possible movements
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    while queue:

        current, path = queue.popleft()

        if current == goal:
            return path

        x, y = current

        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if (0 <= nx < rows and
                0 <= ny < cols and
                grid[nx][ny] == 0 and
                (nx, ny) not in visited):

                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


# Main Program
print("Robot Path Planning using BFS")

print("\nInitial Grid:")
for row in grid:
    print(row)

print("\nStart Position:", start)
print("Goal Position:", goal)

# Find shortest path
path = bfs(grid, start, goal)

if path:
    print("\nPath Found Successfully!")

    print("Shortest Path:")
    for position in path:
        print(position)

    print("\nTotal Steps:", len(path) - 1)

else:
    print("\nNo Path Found!")

print("\nBFS Execution Completed Successfully!")
