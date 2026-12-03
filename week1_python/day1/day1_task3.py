"""
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([2, 4, 6]))
print(average([]))

# Zero division error
"""


def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

print(average([2, 4, 6]))
print(average([]))