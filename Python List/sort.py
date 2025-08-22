Score= [40, 89, 90, 89, 23, 90, 50]

unique_scores = list(set(Score))  
unique_scores.sort(reverse=True)

first_best = unique_scores[0]
second_best = unique_scores[1]

print("First Best Score:", first_best)
print("Second Best Score:", second_best)
