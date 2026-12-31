nums = [88,92,94,87,93]
first = nums[0]
second = 0
for el in nums:
    if el > first:
        second = first
        first = el
    elif el > second:
        second = el
print(second)
