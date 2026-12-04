print("List - An ordered, changeable row of items")
scores = [90, 75, 82, "Jason", 0.3, 0.03]
scores.append(60)
print(scores)
scores.remove("Jason")
print(scores)
print(scores[0], scores[-1], scores[1])
print(len(scores), sum(scores), int(sum(scores)))
scores[1] = 100
print(sorted(scores))
print("\n")


print("Tuple - An ordered row that never changes")
point = (3, 4)
x, y = point
print(x + y)
print(point[0])
single = (5,)
print(type(single), type(5))
print("\n")


print("Range - A sequence of whole numbers, made on demand")
print(list(range(5)))
print(list(range(5, 20, 10)))
print(list(range(5, 0, -1)))
print(len(range(1_000_000)))
print(7 in range(5))
print(7 in range(10))
print("\n")


print("Dict - Values looked up by a key")
ages = {"ana": 20, "ben": 22}
print(ages["ana"])
ages["cy"] = 19
print(ages.get("zoe", 0))
print("ben" in ages)
print(list(ages.keys()))
print(list(ages.values()))
print("\n")


print("Set - Unique items, no order")
tags = {"python", "aws", "python", "lambda", "ayanami", "asuka"}
print(len(tags))
print("aws" in tags)
print("aws" not in tags)
print(sorted(set([3, 1, 3 , 2, 1, 7, 5, 7, 8, 10])))
print({1, 2, 3, 4} & {2, 3, 4})
print({1, 2} | {2, 3})
print("\n")


print("Frozenset - A set that cannot change")
ALLOWED = frozenset({"GET", "POST"})
print("GET" in ALLOWED)
#ALLOWED.add("PUT")
print({frozenset({1, 2}): "pair"}[frozenset({2, 1})])
print("\n")


print("Bytes - Raw binary data")
data = "héllo".encode("utf-8")
print(data)
print(len("héllo"), len(data))
print(data.decode("utf-8"))
print(b"hi"[0])
print(int("01101001", 2))
hello = "héllo".encode("utf-8")
print(hello)
print("\n")


print("Bytearray - Bytes you can change")
buf = bytearray(b"cat")
buf[0] = ord("b")
print(buf)      
buf.extend(b"s")
print(bytes(buf))