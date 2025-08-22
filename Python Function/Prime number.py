def func(num):
    if num <= 1:
        print("Not Prime")
    else:
        for i in range(2, num):
            if num % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")
            

func(7)  
func(10)
