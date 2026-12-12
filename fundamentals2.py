      #Coding Exercise
#1.Write a Python program that prints your name.
n=input("Enter your name: ")
print(n)

#2.Create a Python script with both single-line and multi-line comments explaining the purpose of the script
#single-line is explain code short description or explaination
#multi-line comment 
'''
multi-line comments is denoted by  single and double triple quotes
It is explain detail explaination or long description
'''
num_1 = int(input("Enter a value: "))#10
num_2 = int(input("Enter a value: "))#20
#The abive number are added the below equation
result=num_1+num_2 #10+20
print(result) #print(result)

#3.Define a list containing three different data types.
#Define a set containing employee idʼs
'''
list is  set of sequence and mutable data type ,list containing elements are
list,tuple, numeric,string
list represented by square brackets[]
list is also bulit in data type: append(add one element ),extend(add mutliple elements),insert(adding the element base on index :index, adding element)
delete,clear,etc
'''
list=["pythonlife",[4,5,9,0],(1,2,3),1,1,3,4,]
print(list)
#Define a set containing employee idʼs
"""set is unique element and set cannot allow duplicates
set is mutable data type but set elements are contain only immutable data type only
set is unorder output
set also add values
"""
employee_id=set(map(int, input("enter id's: ").split()))
print(type(employee_id))
print(employee_id)
#set with string
employee_name=set(input("enter names:").split())
print(employee_name)
print(type(employee_name))
#4.Concatenate two strings and print the result
name_1=input("enter first name: ")
name_2=input("enter second name: ")
result=name_1 + name_2
print(result)
print(type(result))
#5.Create a variable with a name that is a Python keyword. What happens? observation.
# if = 10
# print(if)
"""
Observation:
SyntaxError: invalid syntax

Reason:
'if' is a Python keyword.
Keywords are reserved (predefined) words in Python.
They cannot be used as variable names.
"""
#6.Declare two variables, one storing an integer and the other a string.Print their values.
var_1=int(input("enter a value: "))
var_2=input("enter a name: ")
print(type(var_1))
print(var_1)
print(type(var_2))
print(var_2)
#7.Convert a float to an integer and print the result.
num=float(input("enter a float value: "))
sample=int(num)
print(sample)
print(type(num))
print(type(sample))
#Convert an integer to a string and display the output
value_1=int(input("enter a value: "))
sam=str(value_1)
print(sam)
print(type(sam))
print(type(value_1))
#8.Take the user's age as input and print a message using that input.

age=int(input("enter age : "))
print(f"The user age is {age}")
          # exercise
#1.Write a program that prints a pattern using multiple print statements.
print("1")
print("12")
print("123")
print("1234")
print("12345")
print("123456")
print("1234567")
#2.Create a Python script for a simple task and add comments to explain each step
n=int(input("enter a number: ")) #n=4
""" if n is divisible by 2 == 0 output is even number 
otherwise odd number"""
if n%2==0: #4%2 == 0 is true print even number
    print("Even Number")
else:
    print("Odd Number")
#3.Implement a program that uses a dictionary to store information about a book (title, author, publication year)
Book={
    "title":"THE BOOK",
    "author":"sandhya", 
    "publication year":2026
    }
print(Book)
#4.Write a python program that takes a string as input ( 35 ) and return float value
num_3=input("enter a value: ")
con = float(num_3)
print(con)
print(type(con))
print(type(num_3))
#5.Write a program to take two names as input and print them together.
names_1=input("enter a value: ")
names_2=input("enter a value: ")
print(names_1, end=" ")
print(names_2)
#6.Create a program that takes user input for their age, converts it to an integer, adds 5, and then prints the result.
user_1=input("enter age: ")
user=int(user_1)
print(user+5)
print(type(user))
print(type(user_1))
#7.Build a calculator program that takes two numbers as input and performs the arithmetic operation
input_1=int(input("enter a value: "))
input_2=int(input("enter a value: "))
#Addition operator(+)
results=input_1+input_2
print(f"The result of the addition operator is {results}")
#Subtraction operator(-)
results=input_1-input_2
print(f"The result of the subtraction operator is {results}")
# multiplication operator(*)
results=input_1*input_2
print(f"The result of the multiplication operator is {results}")
# division operator(/)
results=input_1/input_2
print(f"The result of the division operator is {results}")
# modulus operator(%)
results=input_1%input_2
print(f"The result of the modulus operator is {results}")
# floor_division operator(//)
results=input_1//input_2
print(f"The result of the floor division operator is {results}")
# exponentiation operator(**)
results=input_1**input_2
print(f"The result of the exponentiation operator is {results}")
