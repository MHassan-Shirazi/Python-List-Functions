List = ["Tahir", 44, "AI and Data Science", True]

strings = []
numbers = []
booleans = []

for i in List:
    item = str(type(i))  

    if "str" in item: 
        strings.append(i)
    elif "int" in item or "float" in item: 
        numbers.append(i)
    elif "bool" in item:  
        booleans.append(i)

print("List:", List)
print("Strings:", strings)
print("Numbers:", numbers)
print("Booleans:", booleans)
