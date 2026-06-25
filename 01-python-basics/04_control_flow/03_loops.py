"""
LOOPS (for, while) - Practice Questions
"""

# Q36: Print numbers 1 to 20, but skip multiples of 3
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for num in numbers:
    if (num % 3 != 0):
        print(num)


# Q37: Use a while loop to find the first power of 2 greater than 1000
power = 0
increment = 0

while power < 100:
    power = 2 ** increment
    increment += 1

print(power, increment-1)
