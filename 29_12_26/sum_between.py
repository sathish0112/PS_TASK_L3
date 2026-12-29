arr = [4, 1, 4, 8, 2, 4, 10, 1]
a = 3 
b = 7
total = 0
for i in range(0,len(arr),+1):
    if a < arr[i] and b > arr[i]:
        total += arr[i]
print(total)