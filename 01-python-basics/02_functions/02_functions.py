"""
FUNCTIONS (default, keyword, arbitrary, positional, lambda) - Practice Questions
"""

# Q13: Write a function greet(name, greeting="Hello") and call it three
#      different ways (positional, keyword, default)


def greet(name, greeting='Hello'):
    print(f"{greeting} {name}")


greet('Shahnihal', 'hello Mr.')  # positional arguments
greet(greeting='hello again Mr.', name='Shahnihal')  # keyword arguments

# Q14: Write a function that accepts any number of numbers (*args)


def numbers(*args):  # returns tuple
    print(args, "arguments")


numbers(1, 2, 3, 4, 5)

# Q15: Write a function that accepts any number of keyword arguments (**kwargs)
#      and prints them as "key: value"


def numbersKeyValue(**args):  # returns dictionary
    print(args, 'arguments key value')


numbersKeyValue(A=1, B=2, C=3, D=4, E=5)


# Q17: Write a lambda that squares a number, then use it inside map() on a list

def square(x): return print(x)


square(10)

# Q18: Use sorted() with a lambda to sort a list of tuples (name, age)
#      by age descending

users = [
    {"name": "Ali", "age": 30},
    {"name": "Ahmed", "age": 25},
    {"name": "Sara", "age": 28}
]

users.sort(key=lambda user: user['age'])
print(users)
