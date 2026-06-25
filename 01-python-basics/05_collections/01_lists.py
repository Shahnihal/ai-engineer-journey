"""
LISTS (subsetting, adding, updating, removing) - Practice Questions
"""

# Q42: Given a list of 10 numbers, get the first 3, last 3, and every other element
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

first_three = arr[0:3]
last_three = arr[-3:]
other = arr[3:-3]
skip_by_2 = arr[::2]
print(first_three, last_three, other, skip_by_2)

# Q43: Remove all duplicate values from a list while preserving order

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

# Q44: Given a list, insert a value at index 2 without using insert() (using slicing)

arr[2] = 55
print(arr)

# Q45: Remove all even numbers from a list using a list comprehension

# [new_value for item in iterable]
# For each num in numbers, add num itself to the new list if it's odd.
all_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = [num for num in all_numbers if num % 2 != 0]

print(odd_numbers)

# Q46: Given two lists, merge them and sort the result
list_A = [5, 3, 7, 2, 6]
list_B = [10, 8, 9, 1, 4]
merged_list = list_A + list_B
merged_list.sort()

print(merged_list)
