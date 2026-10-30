
# C1: Medical Diagnosis System using Forward and Backward Chaining

# Knowledge Base (Rules)
rules = {
    "Flu": ["fever", "cough", "body_pain"],
    "Common Cold": ["sneezing", "runny_nose", "cough"],
    "Malaria": ["fever", "chills", "sweating"],
    "COVID-19": ["fever", "cough", "loss_of_taste"]
}

# Forward Chaining
def forward_chaining(facts):
    diagnosed = []

    print("\n--- Forward Chaining ---")

    for disease, symptoms in rules.items():
        if all(symptom in facts for symptom in symptoms):
            diagnosed.append(disease)
            print("Rule Fired:", disease, "diagnosed")

    if not diagnosed:
        print("No matching diagnosis found.")

    return diagnosed


# Backward Chaining
def backward_chaining(goal, facts):
    print("\nChecking Goal:", goal)

    if goal not in rules:
        print("Unknown disease.")
        return False

    for symptom in rules[goal]:
        if symptom in facts:
            print(symptom, ": Found")
        else:
            print(symptom, ": Not Found")
            return False

    print("Goal Proven:", goal)
    return True


# Main Program
print("======================================")
print("     MEDICAL DIAGNOSIS EXPERT SYSTEM")
print("======================================")

print("\nEnter symptoms (comma separated):")
print("Example: fever,cough,body_pain")

user_input = input("Symptoms: ").lower()

facts = set(
    symptom.strip().replace(" ", "_")
    for symptom in user_input.split(",")
)

# Forward Chaining
diagnoses = forward_chaining(facts)

# Backward Chaining
print("\nAvailable Diseases:", list(rules.keys()))

goal = input("\nEnter disease to verify: ").strip()

if backward_chaining(goal, facts):
    print("\nBackward Chaining: Diagnosis Confirmed")
else:
    print("\nBackward Chaining: Diagnosis Not Confirmed")

print("\nMedical Diagnosis System Executed Successfully!")
