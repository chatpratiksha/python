


"""Q1
num = int(input("Enter number: "))
if num > 0 :
    print("number is positive")
else:
    print("number is negative")

#Q2
num = int(input("Enter number: "))
if num % 2 == 0 :
    print("number is even")
else:
    print("number is odd")

#Q3
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
if num1 > num2 :
    print("num1 is greater than num2")
else:
    print("num2 is greater than num2")

#Q4
age = int(input("enter your age:"))
if age >= 18:
    print("you are eligible for vote")
else:
    print("you are not eligible for vote")

#Q5
num = int(input("Enter number: "))
if num % 5 == 0 :
    print("number is divisible by 5")
else:
    print("number is not divisible by 5")


#Q6
year = int(input("Enter Year: "))
if year % 4 == 0 and year % 100 != 0:
    print("Year is leap year")
else:
    print("Year is not leap year")

#Q7
ch  = input("enter character: ")
if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u":
    print("character is vowel as well as character is small letter")
elif ch == "A" or ch == "E" or ch == "I" or ch == "O" or ch == "U":
    print("character is vowel as well as character is Capital letter")
else:
    print("Character is Consonant")

#Q8
a = int(input("Enter number 1:"))
b = int(input("Enter number 2:"))
c = int(input("Enter number 3:"))
if a > b :
    if a > c:
        print("a is greatest number")
    else:
        print("c is greatest number")
else:
    if b > c :
        print("b is greatest number")
    else:
        print("c is greatest number")

#Q9
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("You have grade A")
elif marks >= 75:
    print("You have grade B")
elif marks >= 50:
    print("You have grade C")
elif marks >= 40:
    print("You are pass only")
else:
    print("You are fail")

#Q10
num = int(input("Enter number: "))
if num in range(1,101):
    print("number is present in 1 to 100")
else:
    print("number is not present in 1 to 100")
    
    
#Q11
for i in range(1,11):
    print(i)
    
#Q12
for i in range(10,0,-1):
    print(i)
    
#Q13
for i in range(2,21,2):
    print(i)
  
#Q14  
for i in range(1,21,2):
    print(i)
 
#Q15 
sum = 0    
for i in range(1,101):
    sum = sum + i
    
print(f"Sum of numbers between 1 to 100: {sum}")


#Q16
num = int(input("Enter number for table: "))
for i in range(1,11):
    print(f"{num} x {i} = {num*i}")
    
#Q17
for i in range(1,6):
    for j in range(1,6):
        print("*",end=' ')
    print()

#Q18
str="Pratiksha"
for i in range(len(str)):
    print(str[i], end=' ')
    
#Q19
fact=1
num = int(input("Enter number for factorial: "))
for i in range(1,(num+1)):
    fact = fact * i
    
print(f"Factorial of {num} : {fact}")

#Q20
for i in range(1,6):
    for j in range(1,i+1):
        print("*", end=' ')
    print()
    
#Q21
num = 1
while num <= 10:
    print(num)
    num = num + 1

#Q22
num = 10
while num >= 0:
    print(num)
    num = num - 1
    
#Q23
num = 0
while num <= 20:
    print(num)
    num = num + 2

#Q24
num = 1
while num <= 20:
    print(num)
    num = num + 2
    
#Q25
num = 1
sum = 0
while num <= 100:
    sum = sum + num
    num = num + 1
    
print(f"Sum of numbers between 1 to 100: {sum}")

#Q26
num = int(input("Enter number for table: "))
i = 1
while i <= 10:
    print(f"{num} x {i} = {num*i}")
    i = i + 1
    
#27
num = int(input("Enter a number: "))
count = 0
while num > 0:
    num = num // 10
    count += 1

print("Number of digits:", count)


#28
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)

#29
num = int(input("Enter a number: "))
fact = 1

while num > 0:
    fact = fact * num
    num -= 1


print("Factorial:", fact)

#30
correct_password = "python123"
password = ""

while password != correct_password:
    password = input("Enter password: ")

print("Access Granted!")"""