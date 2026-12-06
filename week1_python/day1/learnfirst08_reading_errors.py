print("Anatomy of a traceback")
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([2, 4, 6]))
#print(average([]))
print("\n")


print("The errors you will meet first")
str = "hello"
#str(42)       # TypeError: 'str' object is not callable
del str
print(str(42))  # 42
print("\n")


print("A debugging routine that always works")
age = "20"
print(age, type(age))
print(repr(age), type(age))