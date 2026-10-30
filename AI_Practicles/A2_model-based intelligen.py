
# A2: Model-Based Intelligent Agent for Grid Navigation

class ModelBasedAgent:
    def __init__(self, grid, start, goal):
        self.grid = grid
        self.position = start
        self.goal = goal
        self.internal_state = {}
        self.visited = set()

    def update_internal_state(self):
        x, y = self.position
        self.internal_state[(x, y)] = self.grid[x][y]
        self.visited.add(self.position)

    def get_action(self):
        x, y = self.position

        if self.position == self.goal:
            return "Goal Reached"

        # Possible movements: Up, Down, Left, Right
        moves = [
            (-1, 0, "Up"),
            (1, 0, "Down"),
            (0, -1, "Left"),
            (0, 1, "Right")
        ]

        for dx, dy, action in moves:
            nx, ny = x + dx, y + dy

            if (0 <= nx < len(self.grid) and
                0 <= ny < len(self.grid[0])):

                if self.grid[nx][ny] != 1 and (nx, ny) not in self.visited:
                    return action

        return "Backtrack"

    def move(self, action):
        x, y = self.position

        if action == "Up":
            self.position = (x - 1, y)
        elif action == "Down":
            self.position = (x + 1, y)
        elif action == "Left":
            self.position = (x, y - 1)
        elif action == "Right":
            self.position = (x, y + 1)


# Grid: 0 = Free Cell, 1 = Obstacle
grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

start = (0, 0)
goal = (3, 3)

agent = ModelBasedAgent(grid, start, goal)

print("Initial Grid:")
for row in grid:
    print(row)

print("\nStart Position:", start)
print("Goal Position:", goal)

# Agent navigation
print("\nAgent Navigation:")

for step in range(20):
    agent.update_internal_state()

    action = agent.get_action()

    print("\nCurrent Position:", agent.position)
    print("Internal State:", agent.internal_state)
    print("Action:", action)

    if action == "Goal Reached":
        print("\nGoal Reached Successfully!")
        break

    if action == "Backtrack":
        print("\nNo unvisited path available!")
        break

    agent.move(action)

print("\nFinal Position:", agent.position)
print("Visited Cells:", agent.visited)
