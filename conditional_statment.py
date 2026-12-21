age=17
if(age>18): print("You are eligible for voting")
else: print("Sorry,you're not eligible for voting")


student_mark=90
if(student_mark>=90): print("Grade A")
elif(student_mark>=80): print("Grade B")
elif(student_mark>=35): print("Grade E")
else:print("FAILED Better luck next time")

driving_age=10
has_licensed=True
if(driving_age>=18):
    if(has_licensed):print("You can drive freely")
    else:print("You need license")
else:print("You need to be above 18+ for driving")

driving_age=45
has_licensed=True
if(driving_age>=18 and has_licensed):print("You can drive freely")
elif not has_licensed:print("You need license first")
else:print("You need to be above 18+ for driving")

driver_age=11
driver_licensed=True
driver_vehicle=True
if(driver_age>18 and driver_licensed and driver_vehicle):print("NO FINE!!!HAPPY JOURNEY")
elif(driver_age>18 and not driver_licensed and driver_vehicle):print("ALERT!!!NO LICENSE FINE AMOUNT:Rs:1000/-")
elif(driver_age>18 and driver_licensed and not driver_vehicle):print("BIKE IS NOT YOURS!!! FINE AMOUNT: Rs:500/-")
elif(driver_age<18):print("ARREST HIM")
else:print("you are not eligible for ARREST and FINE")



retirement_age=51
alive_status=False
if(retirement_age>60):
    if(alive_status):
        print("PENSION will start")
    else:print("PENSION cannot get start")
else:print("YOU are yet to be RETIRED")