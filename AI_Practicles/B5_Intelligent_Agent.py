
# B5: Intelligent Number Guessing Agent using Higher/Lower Feedback

import random

# Intelligent Agent
def number_guessing_agent():

    print("======================================")
    print("   INTELLIGENT NUMBER GUESSING AGENT")
    print("======================================")

    print("Think of a number between 1 and 100.")
    print("The agent will try to guess your number.")
    print("Give feedback: Higher, Lower, or Correct.")

    low = 1
    high = 100
    attempts = 0

    while low <= high:

        # Agent selects middle number
        guess = (low + high) // 2
        attempts += 1

        print("\nAgent's Guess:", guess)

        feedback = input(
            "Enter feedback (higher/lower/correct): "
        ).lower().strip()

        if feedback == "correct":
            print("\nCongratulations! Agent guessed correctly.")
            print("Your Number:", guess)
            print("Total Attempts:", attempts)
            break

        elif feedback == "higher":
            low = guess + 1

        elif feedback == "lower":
            high = guess - 1

        else:
            print("Invalid feedback! Please enter higher, lower, or correct.")
            attempts -= 1

    else:
        print("\nInvalid feedback sequence or no possible number.")

    print("\nNumber Guessing Agent Completed Successfully!")


# Main Program
number_guessing_agent()
