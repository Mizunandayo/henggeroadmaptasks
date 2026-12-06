print("Writing a string")
print('She said "hi"')
poem = """Roses are red
violets are blue."""
print(poem)
print("one\ntwo")
print(len("a\nb"))
print("\n")


print("Windows paths and raw strings")
print("C:\\Users\\ana")
print(r"C:\Users\mizuki")
print(len("\n"), len(r"\n"))
print("C:/new/table")
print("\n")


print("Indexing and slicing")
s = "python"
print(s[0], s[-1])
print(s[0:2], s[2:], s[:-1])
print(s[::2])
print(s[::-1])
print(s[::-2])
print(s[2:100])
print("\n")


print("Strings never change")
s = "hello"
print(s.upper())
print(s.lower())
print(s)
s = s.upper()
print(s)
s = "J" + s[1:]
print(s)
print("\n")


print("Joining and repeating")
print("py" + "thon")
print("ab" * 3)
print("th" in "python")
print("z" not in "python")
print(len("python"))
print("Python" == "python")
print("\n")


print("F-strings")
name, age = "Ana", 20
print(f"{name} is {age}")
print(f"Next year: {age + 1}")
print(f"{name.upper()} has {len(name)} letters")
print(f"{age=}")
print("\n")


print("Formatting numbers and columns")
print(f"{3.14159:.2f}")
print(f"{1234567:,}")
print(f"{1234.5:,.2f}")
print(f"{0.256:.1%}")
print(f"{'hi':>6}")
print(f"{'hi':<6}")
print(f"{'hi':^6}")
print(f"{42:05}")
item = "Coffee"
price = 4.5
qty = 3
total = price * qty
print(f"{'Item':<10}{'Qty':>5}{'Price':>10}")
print(f"{item:<10}{qty:>5}{price:>10.2f}")
print(f"{'Total': <10}{total:>15.2f}")
print(f"{'Tax Rate':<10}{0.08:>15.1%}")