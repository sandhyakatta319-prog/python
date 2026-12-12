       #fundamentals-day-1-task
#1.Create a Python script with both single-line and multi-line comments 
#This is a single line comment
'''
this is multi line comment
it is used for multiple lines of explaination code.
multi line comment is also denotes triple quotes("""""").
'''
num_1=10
num_2=20
#num_2="pythonlife"
result=num_1+num_2
print(result)
print("Welcome To Python Life")
#2.two variables, one storing an integer and the other a string. 
a=12
b="sandhya"
print(a)
print(b)
print(type(a))
print(type(b))
#3.prints a pattern using multiple print statements.
print("s")
print("sa")
print("san")
print("sand")
print("sandh")
print("sandhy")
print("sandhya")
print()
print("*")
print("***")
print("*****")

#4.Create a Python script for a simple task and add comments to explain each step.
n=int(input("enter a number: ")) #n=4
""" if n is divisible by 2 == 0 output is even number 
otherwise odd number"""
if n%2==0: #4%2 == 0 is true print even number
    print("Even Number")
else:
    print("Odd Number")

#5.Create variables of different data types(int,float,str) and print their values.
a=10
b=4.59
c="Python"
d=[10,20,30]
e=(20,"pythonlife",60)
f={30,40,80}
g={1:"sand",2:"sandhya"}
print(a)
print(type(a))
print(b)
print(type(b))
print(c)
print(type(c))
print(d)
print(type(d))
print(e)
print(type(e))
print(f)
print(type(f))
print(g)
print(type(g))

#6.Determine the data type of a variable.
n=10
print(n)
print(f"The data type of variable discount is:{type(n)}.")

#7.Display the memory addresses
employee_id = 10
person_age = 10
print(id(employee_id))
print(id(person_age))

#8.Create a program that takes user age = “35ˮ, converts it to an integer, and then prints the result type
age="35"
sample = int(age)
print(sample)
print(type(age))
print(type(sample))

#9.Concatenate two strings and print the result.
name="Python"
names=" Programming"
res=name+names
print(res)