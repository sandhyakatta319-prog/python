#1.Write a Python program that calculates and prints the sum of the squares of numbers from 1 to 5 using a for loop.
n=int(input("enter a number: "))
sum=0
for i in range(n+1):
    squ=i*i
    sum=sum+squ
print(sum)
#2.Write a Python program that uses a while loop to print a countdown from 5 to 1.
count=int(input("enter number: "))
while count>=1:
    print(count)
    count -= 1
#3.Write a Python program to print the multiplication table for a user-specified number using a nested for loop.
user_num=int(input("enter a value: "))
user2_num=int(input("enter a value: "))
for i in range(1,user_num+1):
    for j in range(1,user2_num+1):
        print(f"{i} x {j} = {i*j}")
    print("----------------------")
nums=int(input("enter a value: "))
for i in range(1,11):
   print(f"{nums} x {i} = {nums*i}")
#4.Write a Python program that uses a "for" loop to find the sum of all even numbers between 0 and 10 (inclusive).
nm=int(input("enter a value: "))
sum = 0
for i in range(0,nm+1):
    if i%2 == 0:
        sum =sum + i
print(sum)
#5.Calculate the sum of all numbers from 1 to a given number
num_1=int(input("enter value: "))
sum = 0
for i in range(1,num_1+1):
    sum = sum + i
print(sum)
#6.Display numbers from a list using loop
nums_1=list(map(int,input("enter list of values: ").split()))
for i in nums_1:
   print(i)
#7.Display numbers from -10 to -1 using for loop
s=int(input("enter value: "))
for i in range(-s,0,1):
   print(i)
#8.Write a Python program to print the cube of all numbers from 1 to a given number
c=int(input("enter a value: "))
for i in range(c+1):
    cube=i**3
    cube=cube+0
    print(cube, end=" ")