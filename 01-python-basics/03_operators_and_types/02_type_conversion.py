"""
TYPE CONVERSION - Practice Questions
"""

# Q25: Convert the string "42" to an int and "3.14" to a float,
#      then add them together

str_int = '42'
str_float = '3.14'
print(int(str_int))
print(float(str_float))

print(type(int(str_int)))
print(type(float(str_float)))

# Q28: Convert the list [1, 2, 3] to a tuple, and a string "abc" to a list
list_test = [1, 2, 3]
print(tuple(list_test))

str_test = 'abc'
print(list(str_test))
