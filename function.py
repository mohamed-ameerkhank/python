def welcome():
    print("Welcome to Python Programming!")
#calling the function   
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

#overrides the default values-So far, you've passed arguments based on their position
total=calculate_area(10,8)
print("Length * Width =",total)

#Python also allows you to pass arguments using parameter names
def employee(name, salary, department):
    print(name, salary, department)
    
employee(department = "IT",name = "Ameer",salary = 50000)


#Local and Global variable
number = 50

def calculate():
    number = 100
    print("Inside function:", number)

calculate()

print("Outside function:", number)



#defining the function to use the global variable 
x = 10

def test():
    global x
    x = x + 5

test()

print(x)


score = 20

def update_score():
    global score
    score = score * 2
    print("Inside:", score)

update_score()

print("Outside:", score)


#*args

def add(*numbers):
    print(numbers)
    
add(10,20,30,40,50)

#args accepts mulitple positional arguments 
def multiply(*numbers):
   total =1
   for n in numbers:
       total = total*n
   return total
outcome=multiply(2,3,4)
print(outcome)

#kwargs accepts multiple keyword arguments

def student(**details):
    print(details)

student(name="Ameer", age=25, course="Python")

def student(**details):
    print("Name:", details["name"])
    print("Age:", details["age"])
    print("Course:", details["course"])

student(name="Ameer", age=25, course="Python")

def employee_details(**form_details):
    print("Name:",form_details["name"])
    
employee_details(name="Ameer", department="IT",salary=5000)



#What does terminating a function mean?
#Terminating a function means stopping its execution.

#When Python encounters return, it:
#1. Immediately stops executing the current function.
#2. Sends the returned value back to the place where the function was called.
#3. Ignores any statements written after that return inside the function.


def library():
    print("Book")
    return print("Computer")
    print("Printer")
    
library()