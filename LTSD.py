
###########LISTS###########
student=["Ameer",25,45.35,True]
print("Incorrect Student record:",student)
print(student[3])
student[2]=100
print("Updated Student record:",student)
student.append(False)
print("Appended one:",student)
student.insert(1,100)
print("Index:",student)
student.remove(25)
print("Removed one:",student)


programming_languages=["Python","Java","C++","JavaScript"]
scripting_languages=["Unix","Shell Scripting"]
total_languages=programming_languages+scripting_languages
print("@@@@TOTAL@@@:",total_languages)
print("LENGTH OF THE LIST:",len(programming_languages))
print("JavaScript" in programming_languages)
print("Complete list:", programming_languages)
print(programming_languages[0])
print(programming_languages[3])
programming_languages[1]="C#"
print("Updated C#:",programming_languages)
programming_languages.append("SQL")
print("C# and SQL updated:",programming_languages)
programming_languages.remove("C++")
print("FINAL LIST:",programming_languages)


numbers = [5, 10, 15, 20, 25, 30, 35]

print(numbers[2:5])
print(numbers[:4])
print(numbers[3:])
print(numbers[-3:])



#########TUPLE################

robot=("Robo-1","Humanoid",2026,True)
print("Complete TUPLE:",robot)
print("Robot Name:",robot[0])
print("Robot Type:",robot[1])
print("Last Element:",robot[3])
print("COUNT:HOW MANY TIMES True REPEAT:",robot.count(True))
print("INDEX:FIND THE POSITION OF AN ELEMENT in TUPLE:",robot.index(2026))
##robot[2]=2027
print("Tuple updated:",robot)



#############SETS##################

fruits_set={"Apple","Banana","Orange","Apple"}
print("SET",fruits_set)

robot_components={"Motor","Sensor","Battery","Controller","Motor"}
print("Complete Set:",robot_components)
print("Set Length:",len(robot_components))
print("Sensor" in robot_components)
print("Camera" in robot_components)
robot_components.add("Camera")
print(robot_components)
robot_components.update(["Wheel","Arm","Gripper"])
print(robot_components)
robot_components.remove("Battery")
print(robot_components)


###UNION INTERSECTON and DIFFERENCE

robot_A = {"Motor", "Sensor", "Battery", "Camera"}
robot_B = {"Motor", "Sensor", "Wheel", "Gripper"}

print("UNION:",robot_A | robot_B)
print("INTERSECTION:",robot_A & robot_B)
print("DIFFERENCE A-B:",robot_A-robot_B)
print("DIFFERENCE B-A:",robot_B-robot_A)



###DICTIONARY####
robot = {
    "name": "Robo-1",
    "type": "Humanoid",
    "year": 2026,
    "status": "Active"
}

print(robot["name"])
print(robot["type"])
print(robot["year"])
robot["battery"]=100
print("BATTERY UPDATED:",robot)
robot.pop("year")
del robot["type"]
robot.clear()

