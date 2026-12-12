                          # Coding Exercise  
"""Task:1 Write a Python function square_all(numbers) that takes a list of numbers as input 
and returns a new list containing the square of each number in the input list. Use the 
map() function with a lambda function to implement this."""
list_numbers = list(map(int,input("enter list of number:").split()))
result = map(lambda a : a**2 , list_numbers)
print(list(result)) 
# using filter function
even = list(map(int,input("enter list of number:").split()))
result = filter(lambda a : a%2 , even)
print(list(result))
#Using def function in filter function
def Even(a):
    return a%2
results = filter(Even,list_numbers)
print(list(results))
"""Task:2 Write a Python function filter_positive(numbers) that takes a list of numbers as 
input and returns a new list containing only the positive numbers from the 
input list. Use the filter() function with a lambda function to implement this.""" 
numbers = list(map(int,input("enter list of number:").split()))
result = filter(lambda a : a>=0, numbers)
print(list(result))
# using map function
number_list = list(map(int,input("enter list of number:").split()))
result = map(lambda a : a if a>=0 else 0 , number_list)
print(list(result))
"""Task:3 Write a Python function calculate_factorial(n) that calculates the factorial of a 
given number n. Use the reduce() function with an appropriate lambda function to implement this"""
from functools import reduce
n = int(input("enter a value: "))
def calculate_factorical(x,y):
    return x*y
result_fact = reduce(calculate_factorical,range(1,n+1),1)
print(result_fact)

# using reduce with for loop

from functools import reduce
n = int(input("enter a value: "))
def calculate_factorical(x,y):
    return x*y
numbers = []
for i in range(1,n+1):
    numbers.append(i)
results_fact = reduce(calculate_factorical,numbers,1)
print(results_fact)
         # using lambda function
from functools import reduce
n =int(input("enter a value: "))
def calculate_factorical(n):
    if n == 0 or n == 1:
        return 1
    result = reduce(lambda x,y :x*y,range(1,n+1))
    return result
output = calculate_factorical(n)
print(output)

"""Task:4 Write a Python function count_vowels(string) that takes a string as input and 
returns the count of vowels (a, e, i, o, u) in the input string. Use the reduce() 
function with an appropriate lambda function to implement this."""
vowels_string = input("enter a string: ")
count = 0
for i in vowels_string:
    if i in 'aeiouAEIOUpyth':
        count = count + 1 
print(count)
# using reduce with lambda function
from functools import reduce
n = input("enter a string: ")
def count_string(n):
    vowels = 'aeiouAEIOU'
    count = reduce(lambda count,x:count+1 if x in vowels else count,n ,0)
    return count
total = count_string(n)
print(total)