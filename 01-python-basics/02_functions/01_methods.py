"""
METHODS (general / mini-OOP) - Practice Questions
"""

# Q10: Given a list of mixed-case strings, write a one-liner to count
#      how many start with a vowel

# Q11: Use .count() and .index() on a list to find how many times an
#      element appears and where it first occurs

# Q12: Create a class Counter with a method increment() and a method get_value()


class Counter:
    def __init__(self):
        self._value = 0

    def increment(self):
        self._value += 1

    def get_value(self):
        return self._value


counter = Counter()
counter.increment()
counter.increment()
counter.increment()
counter.increment()
counter.increment()
counter.increment()
print(counter.get_value())
