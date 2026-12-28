a = int(input())
b = int(input())
c = int(input())

if a < b:
    min_num = a
else:
    min_num = b

for i in range(min_num,0,-1):
    if a%i == 0 and b%i == 0:
        min_num = i
        break
if min_num < c:
    gcd = min_num
else:
    gcd = c
for i in range(gcd,0,-1):
    if min_num%i == 0 and c%i == 0:
        gcd = i
        break

print(gcd)
