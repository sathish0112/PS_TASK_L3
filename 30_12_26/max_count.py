arr = [4, 1, 4, 2, 4, 1]
max_num = arr[0]
count = 0
for key in arr:
    if max_num < key:
        max_num = key
for i in arr:
    if max_num == i:
        count += 1
print(count)

