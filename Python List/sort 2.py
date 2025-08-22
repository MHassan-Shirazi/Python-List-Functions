nums = [32, 54, 66, 11, 77, 10, 90]

nums = [n for n in nums if n >= 20]   
print("Ascending:", sorted(nums))
print("Descending:", sorted(nums, reverse=True))
print("Average:", sum(nums)/len(nums))
