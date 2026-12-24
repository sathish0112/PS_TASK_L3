words = ["banana", "apple", "cat"]

first_alphabet = words[0]

for w in range(1, len(words)):
    temp = words[w]
    
    limit = len(temp)
    if len(first_alphabet) < limit:
        limit = len(first_alphabet)

    for i in range(limit):
        if temp[i] < first_alphabet[i]:
            first_alphabet = temp
            break
        elif temp[i] > first_alphabet[i]:
            break
   

print("First alphabetically:", first_alphabet)
