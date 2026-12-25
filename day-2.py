#Subscripting - String
print("Hello" [1])
print("Hello",[-1])
print("Hello",[-2])
greet="Hello"
print(greet[0])

#integer - Larger integer
number=123_456_789
print(number)

#String concatenation
add="123"+"456"
print(add)

#Integer whole number
add=123+456
print(add)

#Float
pi_value=3.14159
print(pi_value)

#Boolean
a=10
b=5
print(a>b)

#type of
print(type("Ameer"))
print(type(123))
print(type(3.14))
print(type(True))

#type conversion - converting str to int, int to str, float to str, str to float etc.,
amount="123"
expenses="456"
print("Type of converted string into numbers:", int(amount)+int(expenses))

#converting float into string
pi=3.14
pi_string=str(pi)
print(type(pi_string))

#converting boolean into string
has_licensed=True
print(type(str(has_licensed)))


# #integer to string
# name_of_user=input("Enter your name:")
# length_of_user=len(name_of_user)
# print(type(length_of_user))
# print("Number of letters in your name:" +str(length_of_user))
# print("Entered Name:", name_of_user + " "+ "and its length:",length_of_user)


#operations
print(123+123)
print(123-123)
print(3*3)
#div type of is float
div=100/10
print(type(div))
#floor division type of integer
floor_div=5//3
print(type(floor_div))
print(5//3)
print(2**3)

#PEMDASLR
#Paranthesis, Exponential, Multiple/Division, Addition/Sub, From left to right
#(), **, *or/, +or-, Left to right

print(3*3+3/3-3)
print(3*(3+3)/3-3)
end_results=3*3+3/3-3
print(type(end_results))
print(int(end_results))

#BMI calculator height in meters and weight in kg
height=1.65
weight=84
square_of_height=height**2
print(square_of_height)
BMI=(weight/square_of_height)
print(BMI)
print(round(BMI))
print(round(BMI,2))

score=0
height=1.8
is_winning=True
# print("you score"+score) #score is integer and need to convert to string
# print("you score", str(score))
#f string can be used to avoid conversion of integer into string as it cannot be concatenated
print(f"Score:{score},Height:{height},WIN:{is_winning}")

abc=123
print("Number"+ str(abc))