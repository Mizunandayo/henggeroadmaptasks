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
