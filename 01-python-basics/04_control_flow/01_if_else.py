"""
IF / ELSE - Practice Questions
"""

# Q29: Write a function that takes an age and prints "minor", "adult", or "senior"
age = input('enter age: ')
if int(age) < 18:
    print('minor')

elif int(age) >= 18 and int(age) < 60:
    print('adult')

elif int(age) >= 60:
    print('senior')
