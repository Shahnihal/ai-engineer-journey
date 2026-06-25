"""
TERNARY OPERATOR - Practice Questions
"""

# Q33: Rewrite this using a ternary:
#      if x % 2 == 0:
#          result = "even"
#      else:
#          result = "odd"

x = int(input("enter x: "))
result = 'even' if x % 2 == 0 else 'odd'
print(result)
