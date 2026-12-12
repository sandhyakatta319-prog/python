#1.Write a Python program to calculate the area of a rectangle.
length=int(input("enter a value: "))
width=int(input("enter a value: "))
area=length*width
print(f"area of the rectangle is {area}")
#2.Write a Python program to demonstrate incrementing and decrementing a variable
num_1=int(input("enter a value: "))
num_2=int(input("enter a value: "))
num_1 +=1
num_2 -=1
print(num_1)
print(num_2)
#3.Write a Python program to convert temperature from Celsius to Fahrenheit. 
C=float(input("enter a value: "))
F = (C * 9/5) + 32
print(f"Fahrenheit temperture is {F}")
#4.Write a Python program to calculate the simple interest given the principal amount, rate, and time (in years).
principal_amount=int(input("enter amount: "))
rate=int(input("enter rate: "))
time=int(input("enter years: "))
simple_interest=(principal_amount*rate*time)/100
print(simple_interest)
#5.Write a Python program to concatenate two strings and display the result.
name_1=input("enter a first name: ")
name_2=input("enter a second name: ")
result=name_1+name_2
print(result)
#6.Write a Python program to convert a distance from kilometers to miles.
km=int(input("enter a value: "))
mile=km*0.621371
print(mile)
#7.Create a program that takes user input for their name and age. Use formatted strings (f-strings) 
nam_1=input("enter a name: ")
nam_2=int(input("enter age: "))
print(f"welcoming the {nam_1} and stating their {nam_2}.")
#8.Create a list called numbers that contains integers from 1 to 10.
numbers=list(map(int,input("enter values: ").split()))
print(numbers)
#Check if the number 5 is in the list.
print(5 in numbers)
#Check if the number 15 is not in the list
print(15 not in numbers)