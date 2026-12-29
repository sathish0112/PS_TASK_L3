desc_list =[99, 89, 56, 47, 36, 28, 24, 12]
target = int(input())
start = 0
end = len(desc_list)-1
position = -1
comparisons = 0
while start<=end:
    comparisons = comparisons +1
    mid = (start+end)//2
    if desc_list[mid] == target:
        position = mid
        break
    elif desc_list[mid] > target:
        start = mid + 1
    else:
        end = mid - 1
print("Position:",position) 
print("Comparisons:",comparisons)