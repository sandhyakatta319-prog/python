# Write a Python program that takes a character as input and checks whether it is a vowel or not. Use the if-else statement
char=input("enter a characters: ")
vowels="aeiouAEIOU"
if char in vowels:
    print(f"Given character {char} is vowel")
else:
    print(f"Given character {char} is not vowel")

'''
Write a program that takes an age as input and classifies the person into 
one of the following age groups:
Child: 0-12 years
Teenager: 13-17 years
Adult: 18-64 years
Senior: 65 years and older
'''
n=int(input("enter years: "))
if n>=12 and n<=12:
    print(f"The age of the person is {n} years and Child group")
elif n>=13 and n<=17:
    print(f"The age of the person is {n} years and Teenager group")
elif n>=18 and n<=64:
    print(f"The age of the person is {n} years and Adult group")
else:
    print(f"The age of the person is {n} years and Senior group")

#3.Write a program that takes an integer as input and classifies it as positive,negative, or zero.
nums=int(input("enter a value: "))
if nums>0:
    print(f"the number {nums} is positive number")
elif nums<0:
    print(f"the number {nums} is negative number")
else:
    print(f"the number {nums} is zero number")

#4.Create a program that checks whether a given year is a leap year or not.
n=int(input("enter a value: "))
if (n%4==0 and n%100 != 0 )or n%400 == 0:
    print(f"{n} is leap year")
else:
    print(f"{n} is not a leap year")
#5.Build a simple calculator program that takes two numbers and an operator.
number_1=int(input("enter a value: "))
number_2=int(input("enter a value: "))
operator=input("enter the operator to perform: ")
if operator == "+":
    print(f"The addition of the two operands is {number_1+number_2}")
elif operator == "-":
    print(f"The subraction of the two operands is {number_1-number_2}")
elif operator == "*":
    print(f"The multiplication of the two operands is {number_1*number_2}")
elif operator == "/":
    print(f"The division of the two operands is {number_1/number_2}")
elif operator == "**":
    print(f"The expontential of the two operands is {number_1**number_2}")
elif operator == "//":
    print(f"The floor division of the two operands is {number_1//number_2}")
else:
    print("ERROR")
"""Short Hand If:
Rewrite the following code using the short-hand 
if statement:
2
Quiz Questions:
x = 8
if x % 2 == 0: result = "Even"
else: result = "Odd
"""
x=int(input("enter a value: "))
print(f"The number {x} is EVEN") if x%2 == 0 else print(f"The number {x} is ODD")
#7.Create a program that calculates the final price after applying a discount. 
product_cost=int(input("enter a value: "))
discount=int(input("enter a discount percent: "))
final_price=product_cost*(discount)/100
total_cost=product_cost-final_price
print(final_price)
print(total_cost)
print(product_cost)
#8.Write a program that calculates the Body Mass Index BMI using the formula: BMI  rite a program that calculates the Body Mass Index BMI using the weight and height as input. The program should take weight and height as input.
weight=int(input("enter a value: "))
height=int(input("enter a value: "))
bmi=(weight / (height)**2)
print(f"The Body Mass Index is {bmi}")

