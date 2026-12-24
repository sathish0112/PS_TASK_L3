nums=[12,24,28,36,47,56,89,99]
target = int(input())
start = 0
end = len(nums)-1
position = -1
comparisons = 0
while start<=end:
    comparisons = comparisons +1
    mid = (start+end)//2
    if nums[mid] == target:
        position = mid
        break
    elif nums[mid] < target:
        start = mid + 1
    else:
        end = mid - 1
print("Position:",position) 
print("Comparisons:",comparisons)