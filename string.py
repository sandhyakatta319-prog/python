"""
1.You are given a string sentence . Print the characters at even indices.
sentence = "Python is amazing"
"""
sentence = "Python is amazing"
result = ""
for ch in range(len(sentence)):
    if ch%2 == 0:
        result += sentence[ch]
print(result)
"""
2.You are given a string 
s . Replace all spaces in the string with underscores (_)and print the modified string.
Example:s = "Python is fun and powerful"
"""
s = "Python is fun and powerful"
modified_string=s.replace(" ","_")
print(modified_string)
"""
3.You are given a string s.Check if the string contains only digits.
Example:s = "12345"
"""
s = "1235"
sample=s.isdigit()
print(sample)
"""
4.You are given a string s.Print the string in reverse order
Example:s = "Python is amazing"
"""
s = "Python is amazing"
s_String=s[::-1]
print(s_String)
"""
5.You are given a string s . Capitalize the first letter of each word in the string 
and print the modified string.Example:
s = "python programming is fun"
"""
s = "python programming is fun"
sam = s.title()
print(sam)
#By using split method
s = "python programming is fun"
words = s.split()
res=""
for word in words:
    res += word.capitalize()+" "
print(res)
