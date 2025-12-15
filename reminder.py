import random

reminders = [
    "Still waiting...",
    "Submit it already!",
    "Please submit your work.",
    "Just a friendly reminder..."
]

user_input = ""

while user_input.lower() != "done":
    user_input = input("Have you submitted your assignment? Type 'done' when finished: ")
    if user_input.lower() != "done":
        print(random.choice(reminders))

print("Great! Assignment submitted successfully.")
