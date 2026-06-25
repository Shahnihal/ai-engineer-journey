"""
FORMATTED STRINGS (f-strings) - Practice Questions
"""

# Q6: Given name = "Shahnihal", score = 0.8734, print: "Shahnihal scored 87.34%"

name = 'Shahnihal'
score = 0.874
print(f"{name} scored {score * 100}%")

# Q9: Print a large number 1234567 as 1,234,567 using an f-string
number = 1234567
print(f"{number:,.2f}")
