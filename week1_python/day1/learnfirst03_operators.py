from base64 import encode
print("Floor Division and Modulo - // and % work as a pair")
print(17 // 5, 17 % 5)
print(divmod(17, 5))
print(125 // 60, 125 % 60)
print(-7 % 2)    
print(7 // 2) #3
print(-7 // 2) #4
print(int(-3.5)) 
print("\n")


print("Order of operations")
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-2 ** 2)
print((-2) ** 2)
print(2 ** 3 ** 2)
print("\n")


print("Assignment operators")
count = 10
count += 5
count -= 3
count *= 2
print(count)
count //=5
print(count)
a, b = 1, 2
a, b = b, a
print(a, b)
print("\n")


print("Comparison")
x = 7
print(0 < x < 10) 
word1 = "Zebra"
word2 = "apple"
word3 = "Mizunandayo"
codes1 = [ord(char) for char in word1]
codes2 = [ord(char) for char in word2]
print(codes1)
print(codes2)
print(codes1 < codes2)
print(word1 < word2)
codes3 = []
for char in word3:
    codes3.append(ord(char))

print(codes3)
print("\n")


print("Identity - is and is not")
a = [1, 2]
b = a
c = [1, 2]
print(a == c)
print(a is c)
print(a is b)
result = None
print(result is None)
print(result is not None)
print("\n")


print("Logic - and, or, not")
n = 0
print(n != 0 and 10 / n > 2)
print("\n")


print("Membership - in and not in")
print("py" in "python")
print(3 in [1, 2, 3])
print("x" not in ("a", "b"))
print("ana" in {"ana": 20})
print(20 in {"ana": 20})
print(5 in {1, 2, 3})
print(5 in range(10))
print("\n")


print("Bitwise Operators")
print(6 & 3)
print(6 | 3)
print(6 ^ 3)
print(~6)
print(1 << 4)
print(32 >> 2)
print(bin(6))
print("\n")


print("Operators on collections")
print([1, 2] + [3])
print([0] * 3)
print([4, 6, 2, 12] * 5)
print((1, 2) + (3,))
print({1, 2} | {2, 3})
print({1, 2} & {2, 3})
print({1, 2} - {2, 3})
print({1, 2} ^ {2, 3})
print({"a": 1} | {"b": 2})
print([1, 2] == [1, 2])
print([1, 2] <= [1, 3])
print("\n")


print("Built-in number helpers")
print(abs(-2))
print(round(11.6))
print(round(15.230599291, 3))
print(min(3, 7, 4, 12, 2))
print(max(2, 5, 7, 100, 2))
print(sum([2, 4, 10]))
print(pow(2, 3))
print(divmod(7, 2))
import math
print(math.sqrt(16))
print(math.floor(15.6))
print(math.ceil(3.5))



