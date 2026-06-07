
#-------------Function-------------
"""Q1
def checknum(a):
    if a > 0:
        print("number is positive")
    elif a == 0:
        print("number is zero")
    else:
        print("number is negative")
        
        
a = int(input("Echenter no: "))
checknum(a)

Q2
def checkevenodd(a):
    if a % 2 == 0:
        print("number is even")
    else:
        print("number is odd")
             
a = int(input("Enter no: "))
checkevenodd(a)


Q3
def checkgreater(a,b):
    if a > b:
        return a
    else:
        return b
        
        
a = int(input("Enter first no: "))
b = int(input("Enter second no: "))
c = checkgreater(a,b)
print(f"Greatest no is : {c}")


Q4
def checkeligible(a):
    if a >= 18:
        print("You are eligible for vote")
    else:
        print("you are not eligible for vote")
        
        
a = int(input("Enter your age: "))
checkeligible(a)


Q5
def checkdivisible(a):
    if a % 5 == 0:
        print("number is divisible by 5")
    else:
        print("number is not divisible by 5")
        
        
a = int(input("Enter number : "))
checkdivisible(a)


Q6
def checkleapyear(year):
    if year % 4 == 0:
        print("Year is leap year")
    else:
        print("Year is not leap year")
        
        
year = int(input("Enter year : "))
checkleapyear(year)


Q7
def checkvowel(a):
    if a == "a" or a == "e" or a == "i" or a == "o" or a == "u":
        print("character is vowel")
    elif a == "A" or a == "E" or a == "I" or a == "O" or a == "U":
        print("character is vowel")
    else:
        print("character is consonant")
        
        
a = input("Enter Alphabet : ")
checkvowel(a)


Q8
def checklargestno(a,b,c):
    if a > b :
        if a > c:
            print("a is largest number")
        else:
            print("c is largest number")
            
    else:
        if b > c :
            print("b is largest number")
        else:
            print("c is largest number")
            
a = int(input("Enter first no: "))
b = int(input("Enter second no: "))
c = int(input("Enter third no: "))
checklargestno(a,b,c)

Q10
def sum():
    s = 0
    for i in range(1,101):
        s = s + i
    
    print(f"Sum of numbers between 1 to 100 : {s}")
    
sum()


Q11
def square(num):
    num = num*num
    return num

num = int(input("Enter number for square: "))
s = square(num)
print(f"Square of {num} is : {s}")

Q12
def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact * i
        
    return fact

num = int(input("enter number for factorial: "))
f = factorial(num)
print(f"Factorial of number: {f}")

Q13
def checkprime(num):

    if num <= 1:
        print("number is Not a Prime Number")
    else:
        for i in range(2, num):
            if num % i == 0:
                print("number is Not a Prime Number")
                break
        else:
            print("number is Prime Number")
            
num = int(input("enter no: "))
checkprime(num)


Q14 & Q15
def sumofdigit(num):
    sum = 0
    while num > 0:
        digit = num % 10
        sum = sum + digit
        num = num / 10

    print("Sum of digits =", sum)   
    
num = int(input("Enter number for sum: "))
sumofdigit(num)



#------------List-------------
#Q1
List = [1,2,3,4,7,9,4,7,6,8]
print(List)


#Q2
List = [1,2,3,4,7,9,4,7,6,8]
largest = List[0]

for i in List:
    if largest < i:
        largest = i
        
print(f"Largest no is {largest}")


#Q3
List = [1,2,3,4,7,9,4,7,6,8]
smallest = List[0]

for i in List:
    if smallest > i:
        smallest = i
        
print(f"Smallest no is {smallest}")


#Q4
numbers = [10, 20, 30, 40, 50]
total = 0

for i in numbers:
    total = total + i 

print("Sum =", total)


#Q5
List = [43, 76, 98, 21, 56, 28, 93, 47]
sum = 0
count = 0
for i in List:
    sum = sum + i
    count = count + 1

avg = sum // count
print(f"Average of List is: {avg}")


#Q6
List = [43, 76, 98, 21, 56, 28, 93, 47]
count = 0

for i in List:
    if i % 2 == 0:
        count = count + 1
        
print(f"Even no in List is : {count}")



#Q7
List = [43, 76, 98, 21, 56, 28, 93, 47]
List2 = []

for i in List:
    if i % 2 != 0 :
        List2.append(i)
        
print(List)
print(List2)



#Q8
List = [43, 76, 98, 21, 56, 28, 93, 47]
num = int(input("Enter number for find in List: "))
pos = 0
for i in List:
    if num == i:
        print(f"Number present at location: {pos}")
        break
    pos = pos + 1
    
    

#Q9
List = [43, 76, 98, 21, 56, 28, 93, 47]
List2 = []

for i in range(len(List)-1,-1,-1):
    List2.append(List[i])
    
print(List)
print(List2)



#Q10
numbers = [43, 76, 98, 21, 56, 28, 93, 47]
print(numbers)
largest = max(numbers)
numbers.remove(largest)

second_largest = max(numbers)

print("Second Largest Element:", second_largest)


#---------------Dictionaries-------------
#Q1
student = {"name": "pratiksha", "age": 17, "City": "Pune"}
print(student)



#Q2
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"}
for i in student:
    print(i)



#Q3
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"}
for i in student.values():
    print(i)
    
    
    
#Q4
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"}
student["Marks"]= 95
print(student)


#Q5
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"}
student["age"]= 18
print(student)


#Q6
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"}
key = "age"

if key in student:
    print("key is present")
else:
    print("key is not present ")
    


#Q7
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"} 

del student["ID"]
print(student)



#8
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"} 

no = len(student)
print("Length of Dictionary is:" , no)



#9
student = {"name": "pratiksha", "ID": 210, "age": 17, "City": "Pune"} 
for key, value in student.items():
    print(key, ":", value)
    
    
#10
marks = {"English": 90, "mathematic": 91, "social science": 99, "science": 96, "Marathi": 95, "Hindi": 96} 

highest_student = max(marks, key=marks.get)

print("Student with Highest Marks:", highest_student)
print("Marks:", marks[highest_student])"""