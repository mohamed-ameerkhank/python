#Function with inputs
#positional arguments
def greet(world,code,fill):
    print(f"Hi!!!!Welcome to the Function {world}")
    print(f"{code}")
    print(f"AI ML {fill}")
greet("Boss","PYTHON","DL")


#keyword arguments
def greet(code,fill,world):
    print(f"Hi!!!!Welcome to the Function {world}")
    print(f"{code}")
    print(f"AI ML {fill}")
greet(world="LEADER",code="PYTHON",fill="DS")

# #left out programming
# #current_age=0
# remaining_weeks=0;max_age=90;
# def life_in_weeks(current_age):
#     # global current_age
#     # current_age=int(input("Enter you current age:"))
#     global remaining_weeks
#     remaining_weeks=(max_age-current_age)*52
#     print(f"You have {remaining_weeks} left out in this world")
    
# life_in_weeks(current_age=int(input("Enter your current age:")))


#Love Score
def calculate_love_score(name1, name2):
    combined_names = (name1 + name2).lower()
    print(type(combined_names))

    true_score = 0
    love_score = 0

    for letter in "true":
        true_score += combined_names.count(letter)

    for letter in "love":
        love_score += combined_names.count(letter)

    print(str(true_score) + str(love_score))


calculate_love_score("Kanye West", "Kim Kardashian")

word="abcdefghiifgbvcd"
print(word.count("i"))
       
list=["Apple","Banana","Orange"]
print(list.count("Apple"))


def love_calculator(boy_name,girl_name):
    couple_name=(boy_name+girl_name).lower()
    
    true_value=0
    love_value=0

    for letter in "true":
        true_value+=couple_name.count(letter)
    for letter in "love":
        love_value+=couple_name.count(letter)
    
    print(f"LOVE CALCULATOR:",str(true_value)+str(love_value))
    

love_calculator(girl_name="Annie",boy_name="John")


