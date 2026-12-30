word = "Television"
count = 0
for key in word:
    if key == "a" or key == "e" or key == "i" or key == "o" or key == "u" or key == "A" or key == "E" or key == "I" or key == "O" or key == "U":
        count += 1
print(count)