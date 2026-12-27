import random

# random_integer_generator=random.randint(1,10)
# print(random_integer_generator)

# #to make it whole number with decimal
# random_float_between_0_to_1=random.random()*10 
# print(random_float_between_0_to_1)

# random_float_between_given_numbers=random.uniform(1,10)
# print(random_float_between_given_numbers)


#head or tails using random module
head_or_tail=random.randint(0,1)
print(head_or_tail)
if(head_or_tail==0):print("IT'S HEADS!!!!")
else:print("IT's TAILS!!!!!")

heads_or_tails=random.uniform(1,10)
rounded_off= round(heads_or_tails)
if(rounded_off %2==0):print("HEAD")
else:print("TAILS")
print(rounded_off)


fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana']
print(fruits[0])
print(fruits.count("apple"))
print(fruits.index("orange"))
#adding only one item
fruits.append("muskmelon")
print("Added MUSK MELON in LIST:",fruits)
#extending the word
fruits.extend("avacado")
print(fruits)

friends = ["Alice","Bob","Charlie","David","Emmanuel"]
print(type(friends))
random_friends_picker=random.choice(friends)
print("TODAY's BILL NEED TO BE PAID BY:",random_friends_picker)

random_friends_picker_by_index=random.randint(0,4)
print("TODAY's BILL NEED TO BE PAID BY (INDEX METHOD)",friends[random_friends_picker_by_index])

# #below code is complicated one
# random_friends_picker_in_integer=random.randint(0,4)
# print(type(random_friends_picker_in_integer))
# if(random_friends_picker_in_integer==0):print("ALICE")
# elif(random_friends_picker_in_integer==1):print("BOB")
# elif(random_friends_picker_in_integer==2):print("Charlie")
# elif(random_friends_picker_in_integer==3):print("David")
# else:print("EMMANUEL")


#index error
agri_fruits=["Pineapples","Sweet Corn","Avocados","Papaya","Onion","Sweet Peas","Asparagus","Cabbage","Watermelon","Cauliflower","Bananas","Mangoes","Carrots","Mushrooms","Kiwis"]
total_length=len(agri_fruits)
print(total_length-1)

fruits = [
    "apple", "banana", "mango", "orange", "grapes",
    "pineapple", "strawberry", "watermelon", "papaya", "kiwi"
]

vegetables = [
    "carrot", "broccoli", "spinach", "potato", "tomato",
    "cucumber", "onion", "bell pepper", "cauliflower", "cabbage"
]

total_fruits_and_vegetables=[fruits,vegetables]
print(total_fruits_and_vegetables)



rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

game_images = [rock, paper, scissors]
user_choice=int(input("Type 0 for ROCK, 1 for PAPER and 2 for SCISSORS:"))
print("User Choice:",user_choice)
if(user_choice in [0,1,2]):
    print("Your choice:", user_choice)
    print(game_images[user_choice])
    computer_choice=random.randint(0,2)
    print(f"Computer Choice:",computer_choice)
    print(game_images[computer_choice])
    if(user_choice==0 and computer_choice==1):print("ROCK and PAPER: COMPUTER WIN")
    elif(user_choice==0 and computer_choice==2):print("ROCK and SCISSOR: YOU WIN")
    elif(user_choice==computer_choice):print("MATCH TIED")
    elif(user_choice==1 and computer_choice==0):print("PAPER and ROCK:USER WIN")
    elif(user_choice==1 and computer_choice==2):print("PAPER and SCISSOR: COMPUTER WIN")
    elif(user_choice==2 and computer_choice==0):print("SCISSOR and ROCK:COMPUTER WIN")
    elif(user_choice==2 and computer_choice==1):print("SCISSOR and PAPER:USER WIN")
else:print("You entered wrong number")