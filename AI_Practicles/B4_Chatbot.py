
# B4: Simple Chatbot using Predefined Rules and Pattern Matching

import re

# Predefined rules and responses
rules = {
    r"\b(hello|hi|hey)\b": "Hello! How can I help you?",
    r"\bhow are you\b": "I am fine. Thank you!",
    r"\b(your name|who are you)\b": "I am a simple Python chatbot.",
    r"\b(ai|artificial intelligence)\b": "AI enables machines to perform intelligent tasks.",
    r"\b(what is python|python)\b": "Python is a popular programming language.",
    r"\b(help)\b": "Sure! Ask me anything.",
    r"\b(thank you|thanks)\b": "You're welcome!",
    r"\b(bye|goodbye|exit)\b": "Goodbye! Have a nice day."
}


# Chatbot function
def chatbot(user_input):

    user_input = user_input.lower().strip()

    for pattern, response in rules.items():

        if re.search(pattern, user_input):
            return response

    return "Sorry, I don't understand. Please try another question."


# Main Program
print("===================================")
print("       SIMPLE PYTHON CHATBOT")
print("===================================")

print("Chatbot: Hello! Welcome to my chatbot.")
print("Chatbot: Type 'bye' to exit.")

while True:

    user_input = input("\nYou: ")

    response = chatbot(user_input)

    print("Chatbot:", response)

    if re.search(r"\b(bye|goodbye|exit)\b", user_input.lower()):
        break

print("\nChatbot Session Ended Successfully!")
