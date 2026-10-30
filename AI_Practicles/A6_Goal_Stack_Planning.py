
# B6: Goal Stack Planning for Blocks World Problem

# Initial configuration
initial_state = {
    "A": "Table",
    "B": "A",
    "C": "Table"
}

# Goal configuration
goal_state = {
    "A": "Table",
    "B": "Table",
    "C": "B"
}


# Display current state
def display_state(state):
    print(state)


# Check whether a block is clear
def is_clear(block, state):
    return block not in state.values()


# Execute an action
def execute_action(action, state):

    block, destination = action

    if destination == "Table":
        state[block] = "Table"
    else:
        state[block] = destination

    print("Action: Move", block, "to", destination)
    print("Current State:", state)


# Goal Stack Planning
def goal_stack_planning(initial, goal):

    state = initial.copy()
    goal_stack = []

    print("\nInitial State:")
    display_state(state)

    print("\nGoal State:")
    display_state(goal)

    # Push goals onto stack
    for block, destination in goal.items():
        goal_stack.append((block, destination))

    print("\nGoal Stack Planning:")

    while goal_stack:

        block, destination = goal_stack.pop()

        if state[block] == destination:
            print("Goal already satisfied:", block, "on", destination)
            continue

        # Find and remove block currently above the required block
        if destination != "Table" and not is_clear(destination, state):

            top_block = next(
                b for b, d in state.items()
                if d == destination
            )

            goal_stack.append((block, destination))
            goal_stack.append((top_block, "Table"))

            continue

        # Move block to required destination
        if is_clear(block, state):
            execute_action((block, destination), state)

        else:
            top_block = next(
                b for b, d in state.items()
                if d == block
            )

            goal_stack.append((block, destination))
            goal_stack.append((top_block, "Table"))

    return state


# Main Program
print("BLOCKS WORLD USING GOAL STACK PLANNING")

final_state = goal_stack_planning(
    initial_state,
    goal_state
)

print("\nFinal Configuration:")
display_state(final_state)

if final_state == goal_state:
    print("\nGoal Configuration Achieved Successfully!")
else:
    print("\nGoal Configuration Not Achieved!")

print("\nGoal Stack Planning Completed Successfully!")
