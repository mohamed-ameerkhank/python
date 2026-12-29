import random
word_list=["camel","horse","cat"]
randomly_chosen=random.choice(word_list)
print(randomly_chosen)
print(len(randomly_chosen))
dash_guess="_" *len(randomly_chosen)
print(type(dash_guess))
print(dash_guess)
display=""
user_first_guess=input("Enter the 1st guess in the word:").lower()
# if(user_guess in randomly_chosen):
#     print(f"Right {user_guess} is in the word")
# else:
#     print(f"Wrong {user_guess} is not in the word")

for letter in randomly_chosen:
        if user_first_guess==letter:
            display+=letter
        else:
             display+="_"    
#join character with space from c__ to c _ _ for more readable
print("Left out words:"," ".join(display))

        
for letter in randomly_chosen:
    if(user_first_guess==letter):
        print("RIGHT")
    else:
        print("WRONG")
        

# for question in randomly_chosen:
#     if(question<len(randomly_chosen)):
#         user_second_guess=input(f"Enter the {question} guess in the word:").lower()
#     else:
#         print("You have guessed all letters in the word")
        

    
# index=0
# while index < len(randomly_chosen):
#     if user_guess==randomly_chosen[index]:
#         print("RIGHT")
#     else:
#         print("WRONG")

#     index+=1