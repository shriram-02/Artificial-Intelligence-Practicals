# Simple Reflex Agent for Vacuum Cleaner World

def vacuum_agent(location, status):
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    elif location == "B":
        return "Left"


# Environment
environment = {
    "A": "Dirty",
    "B": "Dirty"
}

location = "A"

print("Initial Environment:", environment)

# Agent execution
for i in range(5):
    status = environment[location]

    action = vacuum_agent(location, status)

    print("\nLocation:", location)
    print("Status:", status)
    print("Action:", action)

    if action == "Suck":
        environment[location] = "Clean"
    elif action == "Right":
        location = "B"
    elif action == "Left":
        location = "A"

    print("Environment:", environment)

print("\nFinal Environment:", environment)