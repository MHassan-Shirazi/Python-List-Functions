def func(num):
    if num == 0 or num == 1:   
        return 1
    else:
        return num * func(num - 1)  

print(func(5))  
print(func(7))  
