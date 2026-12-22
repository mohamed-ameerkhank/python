#For loop iteration
for i in range(10):
    {
        
        print("Sequence:",i)
      
    }
print("Python") #came out of the loop and print below the Sequence

#odd number -> range(start, stop, step)
for o in range (3,21,3):
    print("ODD NUMBERS:",o)
#even number -> range(start, stop, step)
for f in range(2,21,2):
    print("Shorter Approach:",f)
    
#Multiplication table 
for t in range(1,11):
    {
        print("5 x",t, "=", 5*t)
    }
    
#Print all even numbers
for e in range(1,100):
    if e%2==0:
        print("Even numbers:",e)
    
# Print all odd numbers
for n in range(1,100):
    if n%2!=0:print("Odd Numbers Correct:",n)

#divisable by 3 and 5
for d in range(1,100):
    if d%3==0 and d%5==0:print("Number divisible by 3 and 5:", d)
    
#FizzBuzz
for j in range (1,100):
    if j%3==0 and j%5==0: print("FizzBuzz")
    elif j%3==0: print("Fizz")
    elif j%5==0: print("Buzz")
    else:print("Print the number:",j)
    
    
#while loop executes until the condition become false
i = 1
while i <= 5:
    print(i)
    i=i+1

#Mulitple of 7
i = 1
while i <= 10:
    print("7 x", i, "=", 7 * i)
    i += 1


#Reverse the priting order from back   
i=5
while i>=1:
    print(i)
    i-=1
    
#even numbers in while loop    
i=2
while i<=20:
    print("Multiple of 2",i)
    i*=2


#break statement - completely stop the loop at the give condition
# iteration 5 the code will get stop
for i in range(1,100):
    if i==5:
        break
    print("Break:", i)
    
#continue statement - skips only the current iteration provided and move to next iteration
# Only 5th iteration is skipped and rest all will be iterated
for i in range(1,10):
    if i==5:
        continue
    print("Continue",i)

#outer loop and inner loop - nested loop concept
#outer loop iterates 3 times when the inner loop executes once its iteration
for i in range (1,4):
    for j in range (1,4):
        print(i,j)