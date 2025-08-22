Gadgets = ["Mobile", "Laptop", 10.0, "Marker", 3, 10, "Speakers", "Camera", 310.25]

strings = [x for x in Gadgets if type(x) == str]
numbers = [x for x in Gadgets if type(x) in [int, float]]

# Results
print("Strings:", strings)
print("Numbers:", numbers)

print("\nStrings Asc:", sorted(strings))
print("Strings Desc:", sorted(strings, reverse=True))
print("Strings by Length:", sorted(strings, key=len))

print("\nNumbers Asc:", sorted(numbers))
print("Numbers Desc:", sorted(numbers, reverse=True))
