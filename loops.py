"""
1.Reverse List:
Write Python code to reverse the order of elements in the given list 
Print the reversed list.my_list = [10, 20, 30, 40, 50, 11]
"""
my_list = [10, 20, 30, 40, 50, 11] 
my_list.reverse()
print(my_list)
"""
2.Given two lists them.list1 and list2 , find and 
print the common elements between list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
"""
list1=[1, 2, 3, 4, 5]
list2=[4, 5, 6, 7, 8]
empty_list = []
for i in list1:
    for j in list2:
        if i == j:
           empty_list.append(i)
print(empty_list)
"""
3.Unique Elements:
Create a new list unique_list containing only the unique elements from the given list 
original_list . Print the unique list.original_list = [1, 2, 2, 3, 4, 4, 5]
"""
original_list =  [1, 2, 2, 3, 4, 4, 5]
empty_list = []
for i in original_list:
    if i not in  empty_list :
        empty_list.append(i)
print(empty_list)
"""
4.Remove Duplicates:
Remove duplicate elements from the given list without duplicates while preserving the order.
duplicated_list and print the list duplicated_list = [1, 2, 2, 3, 4, 4, 5]
"""
duplicated_list = [1, 2, 2, 3, 4, 4, 5]
empty_list = []
for i in duplicated_list:
    if i not in empty_list:
        empty_list.append(i)
print(empty_list)
"""
5.List Concatenation:
Write a Python script that concatenates two lists and prints the result
"""
duplicated_list1 = [1, 2, 2, 3, 4, 4, 5]
list3=[1, 2, 3, 4, 5]
result = duplicated_list1 + list3
print(result)
"""
6.List Repetition:
Write a Python script that repeats a list three times and prints the result.
"""
list_rep=[1, 2, 3, 4, 5]
print(list_rep*3)
"""
7.List Removal:
Write a Python script that removes the elements at even indices from a list.
"""
list_rem = [1,2,3,4,5,6]
empty_list=[]
for i in range(len(list_rem)):
    if list_rem[i]%2 != 0:
        empty_list.append(i)
print(empty_list)
"""
8.Write a Python script that inserts the numbers 10, 11, and 12 at 
the beginning of a list
"""
numbers=[13,14,15,16,17,18]
list_inst = [10,11,12]
total = list_inst + numbers
print(total)
        #List comprehensions
"""
9.Square Numbers:
Create a list of squares of numbers from 1 to 10
"""
squ = [i*i for i in range(1,11)]
print(squ)
"""
10.Even Numbers:
Generate a list of even numbers from 1 to 20.
"""
even = [i for i in range(1,21) if i%2 == 0]
print(even)
"""
11.Words Lengths:
Given a list of words, create a list containing the lengths of each word.
words = ["apple", "banana", "cherry", "date"]    
"""
words = ["apple", "banana", "cherry", "date"] 
empty_list =[]   
for i in words:
    empty_list.append(len(i))
print(empty_list)
