print("Every value has a type")
print(type(42), type(3.14), type(3 + 4j))     # <class 'int'> <class 'float'> <class 'complex'>
print(type("hi"), type(True), type(None))     # <class 'str'> <class 'bool'> <class 'NoneType'>
print(type([1, 2]), type((1, 2)), type(range(3)))  # <class 'list'> <class 'tuple'> <class 'range'>
print(type({"a": 1}), type({1, 2}), type(frozenset({1})))  # <class 'dict'> <class 'set'> <class 'frozenset'>
print(type(b"hi"), type(bytearray(b"hi")))  
print("\n")

print("Mutable or immutable")
nums = [1, 2, 3]
nums.append(4e10)
print(nums)
word = "cAt"
print(word.lower())
print(word.upper())
print(word)
print({(1, 2): "point"})
print("\n")


print("Integer - Whole numbers, of any size")
users = 1_204
print(users * 2)
print(2 ** 100)
print(2 * 100)
print(type(users))
print(6 / 3)
print(6 // 3)
print("\n")


print("Float - Numbers with a fractional part, approximately")
print(0.1 + 0.2)
print(0.1 + 0.2 * 0.3)
print(0.1 + 0.2 == 0.3)
import math
print(math.isclose(0.1 + 0.2, 0.3))
print(round(0.1 + 0.2, 2))
print(3 + 1.0)
print(1e6)
print("\n")


print("Complex - Numbers with an imaginary part")
z = 4j + 2
print(z.real, z.imag)
print(abs(z))
print((1j) ** 2)
print(type(z))
print("\n")


print("STR - Text")
greeting = "Hello"
name = 'Ana'
print(greeting + ", " + name) 
print(len(name))             
phone = "0812345678"
print(int(phone))    
print("\n")


print("BOOL - True or False")
age = 20
is_adult = age >= 18
print(is_adult)
print(type(is_adult))
print(True + True)
print(bool(""), bool("False"))
print("\n")


print("None - Deliberately nothing")
winner = 10
print(winner is None)
result = print("hi")
print(result)
print(type(None))
print("\n")


print("Decimal and Fraction — exact numbers")
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("19.99") * 3)
print(Decimal("19.99") * 6)
print(Decimal(0.1))


print("Checking a type")
print(type(7), type(7.0), type("7"))
print(isinstance(7, int))             
print(isinstance(7.0, (int, float)))  
print(7 == 7.0)                       
print(7 == "7")   