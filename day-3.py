print("WELCOME TO ROLLER COASTER!!!!")
roller_coaster_ride_height= input("Enter your height in cm:")
# print(type(roller_coaster_ride_height))
if(int(roller_coaster_ride_height)>=120):print("You're allowed to ride")
else:print("Sorry you need to grow to get allowed to ride")


#Check EVEN or ODD
number_entered=input("Enter the number to check EVEN or ODD:")
if(int(number_entered)%2==0):print("EVEN")
else:print("ODD")

#NestedIf
print("WELCOME TO ROLLER COASTER!!!!")
roller_coaster_ride_height= input("Enter your height in cm:")
if(int(roller_coaster_ride_height)>=120):
    print("You're allowed to ride")
    roller_coaster_ride_age=input("Enter you age in years:")
    if(int(roller_coaster_ride_age)<=12):print("Pay $10 dollar")
    else:print("Pay $20 dollar")
else:print("You need to grow taller")


print("WELCOME TO TRAFFIC CONTROL")
traffic_license_rule=input("Do you have license?")
if(traffic_license_rule.lower()=="yes"):
    print("License verified")
    traffic_own_vehicle=input("Do you have own vehicle?")
    if(traffic_own_vehicle.lower()=="yes"):
        print("Congrats!!!! License and Vehicle verified")
    else:print("License verified!!! But vehicle passed")
else:print("@@@@Get your license FIRST@@@@")



#NestedIf
theme_park_total=0
print("WELCOME TO ROLLER COASTER!!!!")
roller_coaster_ride_height= input("Enter your height in cm:")
if(int(roller_coaster_ride_height)>=120):
    print("You're allowed to ride")
    roller_coaster_ride_age=input("Enter you age in years:")
    if(int(roller_coaster_ride_age)<=12):
        theme_park_total=10
        print("Child ticket $10 dollar")
    elif(int(roller_coaster_ride_age))<=18:
        theme_park_total=20
        print("Youth ticket $20 dollar")
    elif(int(roller_coaster_ride_age))>=45 and int(roller_coaster_ride_age) <=55:
        theme_park_total=0
        print("MidLife OFFERs FREE RIDE")
    else:
        theme_park_total=30
        print("Adult ticket $30 dollar")
    need_photo=input("Do you need photo of your ride?")
    if(need_photo.lower()=="yes"):
        theme_park_total+=10
        print("Total cost: $",theme_park_total)
else:
    print("You need to grow taller")
    
    
#Logical operator - start from left to right 

# Here are the three Python logical operators and their truth tables.

# ## 1. AND Operator (`and`)

# **Rule:** Both conditions must be TRUE to get TRUE.

# | A | B | A and B |
# |---|---|---|
# | TRUE | TRUE | **TRUE** |
# | TRUE | FALSE | FALSE |
# | FALSE | TRUE | FALSE |
# | FALSE | FALSE | FALSE |

# ## 2. OR Operator (`or`)

# **Rule:** At least one condition must be TRUE to get TRUE.

# | A | B | A or B |
# |---|---|---|
# | TRUE | TRUE | **TRUE** |
# | TRUE | FALSE | **TRUE** |
# | FALSE | TRUE | **TRUE** |
# | FALSE | FALSE | FALSE |

# ## 3. NOT Operator (`not`)

# **Rule:** Reverses the Boolean value.

# | A | not A |
# |---|---|
# | TRUE | **FALSE** |
# | FALSE | **TRUE** |

# ---

# ## 4. Quick Revision

# | A | B | AND | OR |
# |---|---|---|---|
# | TRUE | TRUE | TRUE | TRUE |
# | TRUE | FALSE | FALSE | TRUE |
# | FALSE | TRUE | FALSE | TRUE |
# | FALSE | FALSE | FALSE | FALSE |

# ### Easy trick to remember 🧠

# - **AND:** Both must be TRUE.
# - **OR:** At least one must be TRUE.
# - **NOT:** Reverses TRUE to FALSE and FALSE to TRUE.

# ### Python example

# ```python
# a = True
# b = False

# print(a and b)  # False
# print(a or b)   # True
# print(not a)    # False
# ```

# **Interview tip:** Memorise these three truth tables. They are fundamental to Python conditional statements, programming logic and Boolean algebra.



