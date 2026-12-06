print("Print()")
print("a", "b", 3)
print("a", "b", 3, sep="-")
print("2026", "12", "01", sep="/")
print("Loading", end="...\n")
print("\n")


print("Input()")
name = input("What is your name? ").strip()
age = int(input("How old are you? "))
print(f"Hello, {name}! Next year you will be {age + 1}")