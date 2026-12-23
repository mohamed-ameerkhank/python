print("This is first python program")
name="Ameer"
age=35
weight=74.89
selected=True
print("Name:",name)
print("Age:",age)
print(type(age))
print("Weight:",weight)
print(type(weight))
marks =[100,90,80,70]
print(type(marks))
print("Marks:",marks)
marks[0]=98
print("Updated Marks:",marks)
coordinates = (10, 20, 30)
print(type(coordinates))
print("coordinates:",coordinates)
#coordinates(0)==15
print("Updated coordinates:",coordinates)
numbers = {10, 20, 30, 10}
print("Numbers:", numbers)
print(type(numbers))

student={
    "name": "Kumar",
    "age" : 20,
    "university": "MBUZAI"
}
print(student["name"])
print(type(student))

#Bitwise operator deals with O and 1 of no's
a=5
b=10
print("O/P of A and B:",a&b)
print("O/P of A OR B:",a|b)
print("O/P of A XOR B:",a^b)
print("O/P of ~A:",~a)
c=10
print("O/P of C>>1:",c>>1)
print("O/P of C<<1:",c<<1)
