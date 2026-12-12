# define tuple
tuple1 = ()
print(tuple1)
print(type(tuple1))
# Create a Tuple:
# Write a program that creates a tuple containing three elements: your name, your age, and your favorite color. Then print the tuple
tuple_con = tuple(map(str, input("enter elements: ").split()))
print(tuple_con)
# Access Tuple Elements:
#  Write a program that creates a tuple containing the days of the week. Then, print the third element of the tuple.
days_1 = ("monday","tuesday","wenesday","thursday","friday","saturday","sunday")
three_element = days_1[2]
print(f"the third element of the tuple is {three_element}.")
# Tuple Concatenation:
# Write a program that creates two tuples, one containing odd numbers from 1 to 5 and another
# containing even numbers from 2 to 6.Concatenate these two tuples and print the result
odd_tuple = (1,3,5,7,9)
even_tuple = (2,4,6,8,0)
result = odd_tuple + even_tuple
print(f"Concatenate these two tuples and the result is {result}")
# Tuple Unpacking Write a program that defines a tuple containing the dimensions of a rectangle (length and width).
# Then, unpack this tuple into two variables and calculate the area of the rectangle
rectangle_tuple = tuple(map(int,input("enter length and width: ").split()))
length,width = rectangle_tuple
area=length*width
print(area)
# Check if an Element Exists: Write a program that checks if a given element exists in a tuple
tuple_ele = (1,2,3,4,5,6)
i =int(input("enter a value: "))
if i in tuple_ele:
    print(f"{i} is found")
else:
    print("element is not found")
"""
Write a Python program to generate a bill for a supermarket purchase. The program should store the items and their prices in a list of tuples. It should 
then iterate over this list to print out each item along with its price. Finally, calculate and print the total cost of all the items
Sample Input:
items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
"""
items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
print("Item\tprice")
print("-"*30)
sum = 0
for i, j in items:
    print(f"{i}\t{j:.2f}")
    sum = sum + float(j)
print("-"*30)
print(f"Total\t{sum:.2f}")