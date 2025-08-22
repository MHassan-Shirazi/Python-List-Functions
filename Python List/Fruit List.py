fruit = ["apple", "raspberry", "pineapple", "cherry"]

if "apple" in fruit:
         print(fruit.index("apple"))
else:
    print("Not Found")

fruit[1:3] = ["orange"]
fruit.insert(1, "apricot")
fruit.extend(["car" , "bike" , "aeroplane"])

print(fruit)
