# Task 1: Add Function
# Write a Python function named add that takes two arguments a and b and returns their sum.
def add():
    return a + b
a = int(input("enter value: "))
b = int(input("enter value: "))
print(add()) 
# Task 2: Square Function
# Write a Python function named square that takes a number x as input and returns its square.
def square():
    x = int(input("enter x value: "))
    s = x*x
    print(s)
square()
# Task 3: Factorial Function
# Write a Python function named factorial that takes a positive integer n as input and returns its factorial.
def factorial():
    n = int(input("enter n value: "))
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
    print(fact)
factorial()
# Task 4: Maximum Function
# Write a Python function named maximum that takes a list of numbers as input and returns the maximum value in the list.
def maximum():
    list_numbers = list(map(int,input("enter a list of numbers: ").split()))
    final_number = max(list_numbers)
    return final_number

print(f"the maximum number in the list is {maximum()}")
# without using bulit- in-function
def maximum_number():
        list_number = list(map(int,input("enter a list of numbers: ").split()))
        max_num = list_number[0]
        for i in list_number:
              if i > max_num:
                    max_num = i
        return max_num
print(maximum_number())
# Task 5: Reverse Function
# Write a Python function named reverse that takes a string s as input and  returns its reverse.
def reverse():
      rev_string = input("enter a string: ")
      string_rev = rev_string[ :: -1]
      return string_rev
print(f"the reverse of string is {reverse()}")
# reverse of a digits
def reverse():
      n = int(input(("enter string: ")))
      total = 0
      while n > 0:
            rem = n%10
            total = total * 10 + rem 
            n = n // 10
      print(total)
reverse()
# Task 6: Check Prime Function
# Write a Python function named is_prime that takes a positive integer n as input and returns 
# True if n is prime, otherwise False.
def is_prime():
    n = int(input("enter number: "))
    count = 0
    for i in range(1,n+1):
        if n % i == 0:
            count += 1
    if count == 2:
        return True
    else:
        return False
print(is_prime())
# Task 7: Fibonacci Function
# Write a Python function named fibonacci that takes a positive integer n as input and returns the n th Fibonacci number.
def fibonacci():
    n = int(input("enter a number: "))
    a = 0
    b = 1
    print(a,b, end = " ")
    for i in range(n-2):
        c = a + b 
        a = b
        b = c
        print(c, end = " ")
fibonacci()
# Task 8: Palindrome Function
# Write a Python function named is_palindrome that takes a string s as input and returns True if s is a palindrome, otherwise False.
def is_palindrome():
    n = int(input("enter a string: "))
    temp = n
    rev = 0
    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10
    if temp == rev:
        return True
    else:
        return False
print(is_palindrome())
# input is string
def is_palindrome():
    n = input("enter a string: ")
    temp = n
    rev = n[::-1]
    if temp == rev:
        print(True)
    else:
        print(False)
is_palindrome()
# Task 9: Sum of Squares Function
# Write a Python function named sum_of_squares that takes a list of numbers as input and returns the sum of the squares of those numbers.
def sum_of_squares():
    sum = 0
    x = int(input("enter x value: "))
    for i in range(x+1):
        s = i*i
        sum += s
    print(sum)
sum_of_squares()
#Task 10: Average Function
# Write a Python function named average that takes a list of numbers as input and returns the average value.
def average():
    total = 0
    n = int(input("enter n value: "))
    for i in range(n+1):
        total += i
        average = total/n
    print(total)
    print(average)
average()
