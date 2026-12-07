print("What a method is")
raw = "   Hello World  "
print(raw.strip().lower().replace(" ", "-"))
print("  ana  ".strip().title() == "Ana")
print("\n")


print("Changing case")
print("Hi there".upper())
print("Hi There".lower())
print("hello world".title())
print("hello WORLD".capitalize())
print("Hello".swapcase())
print("Straße".casefold())
print("\n")


print("Trimming and cleaning")
print("  hi \n".strip())
print("  hi  ".lstrip())
print("  hi  ".rstrip())
print("xxhixxxx".strip("x"))
print("Mr. Tanaka".removeprefix("Mr. "))
print("report.pdf".removesuffix(".pdf"))
print("\n")


print("Searching")
print("ell" in "hello")
print("hello".find("l"))
print("hello".find("z"))
print("hello".rfind("l"))
print("banana".count("a"))
print("report.pdf".startswith("rep"))
print("photo.png".endswith(("png", "jpg")))
print("\n")


print("Splitting and joining")
print("   a   b   c".split())
print("a,b,,c".split(","))
print("k=v=w".split("=", 1))
print("k=v=w".rsplit("=", 1))
print("one\ntwo".splitlines())
print("ana@mail.com".partition("@"))
print("-".join(["a","b","c"]))
print("".join(["a","b","c"]))
print("\n")


print("Replacing")
print("a-b-c".replace("-", "+"))
print("banana".replace("a", "o", 2))
print("1,234".replace(",",""))
print("\n")


print("Checking what a string contains")
print("2024".isdigit())
print("-5".isdigit())
print("abc".isalpha())
print("abc123".isalnum())
print("  ".isspace())
print("ABC".isupper())
print("abc".islower())
print("\n")


print("Padding and aligning")
print("hi".center(8, "*"))
print("ab".ljust(5))
print("ab".rjust(5))
print("7".zfill(3))
print("\n")


print("Built-in functions on strings")
print(len("hello"))
print(str(3.5))
print(ord("a"))
print(ord("S"))
print(chr(98))
print(sorted("cab"))
print(	"".join(sorted("cab")))
print(max("hello"))
print(min("hello"))
