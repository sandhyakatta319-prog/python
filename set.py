# Task 1: Set Intersection
#Write Python code to find and print the intersection of the following two sets:
# set1 = {1, 2, 3, 4, 5} & set2 = {4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
set_3 = set1.intersection(set2)
print(set_3)
# # Task 2: Set Union
# Write Python code to find and print the union of the following two sets:
# set1 = {1, 2, 3, 4, 5} & set2 = {4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
set3 = set1.union(set2)
print(set3)
# Task 3: Set Difference
# Write Python code to find and print the elements present in set1 but not in set2
# set1 = {1, 2, 3, 4, 5} & set2 = {4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.difference(set2))
# Task 4: Set Symmetric Difference
# Write Python code to find and print the symmetric difference of the following two sets:
# set1 = {1, 2, 3, 4, 5} & set2 = {4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}  
set2 = {4, 5, 6, 7, 8}
set_sd =set1.symmetric_difference(set2)
print(set_sd)
# Task 5: Set Membership Test
# Write Python code to check if the element 3 is present in the set my_set:
# my_set = {1, 2, 3, 4, 5}
my_set = {1, 2, 3, 4, 5}
ele = 3
if  ele in my_set:
    print("True")
else:
    print("False")
# Exercise 1: Set Intersection
# Write a Python script that finds and prints the intersection of two sets.
set_inter1 = {1,3,5,5,6,7,8,8}
set_inter2 = {4,9,0,5,12,14,8}
fin_intersection = set_inter1.intersection(set_inter2)
print(fin_intersection)
# Exercise 2: Set Union
# Write a Python script that finds and prints the union of two sets.
set_union1 = {1,2,3,3,45,6,7,9,9}
set_union2 = {4,5,8,0,12,31,9,3}
fin_union = set_union1.union(set_union2)
print(fin_union)
# Exercise 3: Set Difference
# Write a Python script that finds and prints the difference between two sets.
set_dif1 = {1,4,6,8,0,5}
set_dif2 = {2,3,4,5,9,7}
fin_dif = set_dif1.difference(set_dif2)
print(fin_dif)
# Exercise 4: Set Symmetric Difference
# Write a Python script that finds and prints the symmetric difference between two sets.
set_sy1 = {1,4,6,8,0,5}
set_sy2 = {2,3,4,5,9,7}
fin_sym = set_sy1.symmetric_difference(set_sy2)
print(fin_sym)
