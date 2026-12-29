import random

word_list = ["camel", "horse", "cat"]
randomly_chosen = random.choice(word_list)

print(f"Randomly Chosen Letter {randomly_chosen} and Length {len(randomly_chosen)}")

display = ["_"] * len(randomly_chosen)

print("Begining:",display)

length = 1

while length <= len(randomly_chosen):

    user_guess = input(f"Enter your {length} guess: ").lower()

    for position in range(len(randomly_chosen)):

        if randomly_chosen[position] == user_guess:
            display[position] = user_guess
    
    print("Ending:",display)
    print(" ".join(display))

    length += 1

