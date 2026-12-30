n = int(input())
if n == 1:
    print("neither prime or comp")
elif n == 2:
    print(True)
elif n%2 == 0:
    print(False)
else:
    result = True
    for i in range(3,n-1,+2):
        if n%i == 0:
            result = False
            break
    print(result)