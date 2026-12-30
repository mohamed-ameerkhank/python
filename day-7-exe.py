import random

BOLD = "\033[1m"
END = "\033[0m"

word_list = ["camel", "horse", "cat"]

randomly_chosen = random.choice(word_list)

print("Type of randomly chosen:",type(randomly_chosen))

print(f"Randomly Chosen Letter {BOLD}{randomly_chosen}{END} and Length {len(randomly_chosen)}")

display = ["_"] * len(randomly_chosen)

print("Type of display",type(display))

print("Game Begining:",display)

length = 1

while length <= len(randomly_chosen):

    user_guess = input(f"Enter your {length} guess: ").lower()

    for position in range(len(randomly_chosen)):

        if randomly_chosen[position] == user_guess:
            display[position] = user_guess
    
    print(" ".join(display))

    length += 1

