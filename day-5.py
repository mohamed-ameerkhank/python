import random

# fruits=["Apple","Orange","Banana"]
# for fruit in fruits:
#     print("I am iterating now with:", fruit)
#     print("Entire list is iterating now everytime when loop runs:",fruits)
# print("I am outside loop and I won't iterate",fruits)

student_score=[89,89,89,95,94]
print(sum(student_score))
print(max(student_score))
# sum=0
# for score in student_score:
#     sum+=score
# print(sum)

for highest_score in student_score:
    if highest_score == max(student_score):print("Highest Mark:",highest_score)
    
#range along with the for loop

print(range(1,10)) #it won't print the range and it will work only with conjuction with the for loop

#adding all numbers from 1 to 100 using for loop and range
total_range=0
for number_range in range(1,101):
    total_range+=number_range
print("Addition of all numbers between 1 to 100:",total_range)


for number in range(1,11):
    if(number%3==0):print("Fizz")
    elif(number%5==0):print("Buzz")
    elif(number%3==0 and number%5==0):print("FizzBuzz")
    else:(print(number))

#RANDOM PASSWORD GENERATOR
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
print("*********WELCOME TO PASSWORD GENERATOR***********")

nr_letters=int(input("How many letters do you like for your password?"))
nr_numbers=int(input("How many numbers do you like for password?"))
nr_symbols=int(input("How many symbols do you like for password?"))
# random_letters=random.choices(letters,k=nr_letters)
# print(random_letters)
password=""
#if for char in range(0, nr_letters) is equal to for char in range(nr_letters)
for char in range(nr_letters):
    password+=random.choice(letters)
print(password)
for char in range(nr_numbers):
    password+=random.choice(numbers)
print(password)
for char in range(nr_symbols):
    password+=random.choice(symbols)
print(password)
password_list=list(password)
random.shuffle(password_list)
shuffled_password="".join(password_list)
print(shuffled_password)
print(type(shuffled_password))

