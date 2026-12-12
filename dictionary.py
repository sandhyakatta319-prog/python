# Task 1: Dictionary Update
# Write Python code to add a new key-value pair to the following dictionary:
# my_dict = {'name': 'python', 'age': 25}
my_dict = {'name':'python', 'age':25}
my_dict["city"]="Hyderabad"
print(my_dict)
# By using update also
sample = {"city":"Hyderabad"}
my_dict.update(sample)
print(my_dict)

#Task 2: Dictionary Access
# Write Python code to access and print the value associated with the key 'price' in 
# the following dictionary
# product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
product_in = product_info.get("price")
print(product_in)
# By using square brackets
product_inf = product_info['price']
print(product_inf)

# Task 3: Dictionary Removal
# Write Python code to remove the key-value pair with the key 'city' from the following dictionary:
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
sample1 = my_dict.pop('city')
print(my_dict)
print(sample1)
# Task 4: Dictionary Keys
# Write Python code to print all the keys present in the following dictionary:
# my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
print(list(my_dict.keys()))
# Task 5: Dictionary Values
# Write Python code to print all the values present in the following dictionary:
# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
samp = my_dict.values()
print(list(samp))

# Exercise 1: Dictionary Update
# Write a Python script that updates a dictionary with a new key-value pair
student_list = {
    "Name" : "K.Sandhya",
    "Department" : "ECE",
    "Roll No" : "25BDA04301"
}
print(student_list)
student_update_list = {
    "Student_name" : "K.Priya",
    "Branch" :"CSE",
    "roll no":"25bfe0456"
}
print("After updated student list: ")
student_list.update(student_update_list)
print(student_list)

# Exercise 2: Dictionary Access
# Write a Python script that accesses and prints the value associated with a specific key in a dictionary
my_dict = {
    "employe":"soniya",
    "ID":"23bf48",
    "role":"Python developer",
    "salary":"10LPA"
    }
print(my_dict["employe"])
print(my_dict)

# Exercise 3: Dictionary Removal
# Write a Python script that removes a key-value pair from a dictionary.
dict_rem = {
    "user1":"user1@123",
    "user2":"user2@123",
    "user3":"user3@123",
    "user4":"user4@123"
}
dict_rem.pop("user3")
print(dict_rem)

# Exercise 4: Dictionary Keys
# Write a Python script that prints all the keys present in a dictionary.
dic_key = {
    "mango":"1kg/120$",
    "apple":"1kg/250$",
    "orange":"1kg/100$"
}
samples = dic_key.keys()
print(list(samples))

# Exercise 5: Dictionary Values
# Write a Python script that prints all the values present in a dictionary
dic_value = {
    "mango":"1kg/120$",
    "apple":"1kg/250$",
    "orange":"1kg/100$"
}
samples = dic_value.values()
print(list(samples))