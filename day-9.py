#dictonaries

programming={
        "Bug":"Error in a code",
        "Function":"Reusable code"
        }

print(programming["Bug"])
print(programming["Function"])
#update dictonary
programming["Loop"]="Action of doing something over and over"
print(f"Updated Programming Dictonaries:{programming}")
programming["Bug"]="A moth in your computer"
for key in programming:
        print(key)
        print(programming[key])
        
        
        
##Execrise:
student_scores = {
    'Harry': 88, #Exceeds Expectations
    'Ron': 78,  #Acceptable
    'Hermione': 95, #Outstanding
    'Draco': 75, #Acceptable
    'Neville': 60 #Fail
}
#we can also update the same dictionary in the student_scores and print it 
student_grade={}
#iterate through the Dictionary
for key, value in student_scores.items():
        if value >=91 and value <=100:
                student_grade[key]="Outstanding"
        elif value >=81 and value <=90:
                student_grade[key]="Exceeds Expectations"
        elif value >=71 and value <=80:
                student_grade[key]="Acceptable"
        elif value <=70:
                student_grade[key]="Fail"
print(f"New updated dictonary:{student_grade}")

#Lists within Dictionary
fruits={
        "Apple":["Green Apple","Yellow Apple","Blue Apple"],
        "Orange":["Green Orange","Yellow Orange","Blue Orange"]
}

print(fruits["Apple"][1])


#Nested Lists

nested_list=["A","B","C",["D","E","F"]]

print(nested_list[3])

print(nested_list[3][0])

print(nested_list[3][1])

#Nested Dictionary
fruits={
        "Apple":["Green Apple","Yellow Apple","Blue Apple"],
        "Orange":["Green Orange","Yellow Orange","Blue Orange"],
        "grapes":{
                "grapes":"Green grapes",
                "banana":"Green Banana"
        }
}

print(fruits["grapes"]["banana"])
