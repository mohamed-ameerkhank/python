def welcome():
    print("Welcome to Python Programming!")
    
welcome()

def thankyou(name):
    print("Thank you:",name)

thankyou("Ameer")
thankyou("Khan")
thankyou("Mohamed")



def student_details(name,age):
    print("My name is", name)
    print("My age is",age)
    
student_details("Ameer",25)


def addition(a,b):
    return a+b

result=addition(10,20)
print("Addition of Result:",result)


def mulitplication(c,d):
    return c*d
multiple_result=mulitplication(10,10)
print("Mulitplication of 2 No's:", multiple_result)


#return and print difference
def printing(paper,ink):
    print("Paper and ink count:",paper+ink)
printing(1000,5000)


def results(exam,lab):
    return (exam+lab)

Final_Results=results("Pass","Pass")
print("Your End Results:", Final_Results)

#Function does not return anything
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)

#Function return the value
def add(a, b):
    return a + b

result = add(10, 20)
print(result)


#calculate area
def calculate_area(length, width=5):
    return length*width

total=calculate_area(10)
print("Length * Width =",total)



#overrides the default values
total=calculate_area(10,8)
print("Length * Width =",total)