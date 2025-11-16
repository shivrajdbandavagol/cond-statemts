#if statements
# if condition:
#     # code block

var1 = 100
if var1:
    print("1 - Got a true expression value")
    print(var1)
var2 = 0
if var2:
    print("2 - Got a true expression value")
    print(var2)
print("Good bye!")

x = 15

if x > 5:
    print("x is greater than 5")

age = 20

if age >= 18:
    print("eligible for Driving License")
#if statements completed 

#if else statements         
# if condition:
#     # code block
# else:
#     # alternative block

amount = int(input("Enter amount: "))
if amount < 1000:
    discount = amount * 0.05
    print("Discount", discount)
else:
    discount = amount * 0.10
    print("Discount", discount)

print("Net payable:", amount - discount)


age = 23

if age >= 18:
    print("you can vote")
else:
    print("you cannot vote")



#  The elif Statement
#  The elif statement allows you to check multiple expressions for TRUE and execute a
#  block of code as soon as one of the conditions evaluates to TRUE.
#  Similar to the else, the elif statement is optional. However, unlike else, for which there
#  can be at the most one statement, there can be an arbitrary number of elif statements
#  following an if
#Syntax
#  if expression1:
#  statement(s)
#  elif expression2:
#  statement(s)
#  elif expression3:
#  statement(s)
#  else:
#  statement(s)

amount = int(input("Enter amount: "))
if amount < 1000:
    discount = amount * 0.05
    print("Discount", discount)
elif amount < 5000:
    discount = amount * 0.10
    print("Discount", discount)
else:
    discount = amount * 0.15
    print("discount", discount)
print("Net payable:", amount - discount)

#if else ladder
# if condition1:
#     # block1
# elif condition2:
#     # block2
# else:
#     # block3

marks = 86

if marks > 90:
    grade = "A"
elif marks > 80:
    grade = "B"
elif marks > 70:
    grade = "C"
else:
    grade = "D"
print("Grade:", grade )

marks = 72

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: D")


#  Nested IF Statements
#  There may be a situation when you want to check for another condition after a condition 
# resolves to true. In such a situation, you can use the nested if construct.
#  In a nested if construct, you can have an if...elif...else construct inside another 
# if...elif...else construct
#syntax
# if expression1:
#  statement(s)
#  if expression2:
#  statement(s)
#  elif expression3:
#  statement(s)
#  else
#  statement(s)
#  elif expression4:
#  statement(s)
#  else:
#  statement(s)

age = 25    
has_id = True

if age >= 25:
    print("Entery allowed")
else:
    print("ID required")


    
