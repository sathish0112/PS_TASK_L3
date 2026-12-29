readings = [350,150,100]
if len(readings) == 0:
    print(0)
else:
    total = 0
    for i in range(len(readings)):
        bill = 0
        temp = readings[i]
        if temp <= 100:
            bill = temp * 8
        elif temp > 100 and temp <= 300:
            bill = (100 * 8) + (temp - 100) * 12
        elif temp > 300:
            bill = (100 * 8) + (200 * 12) + (temp - 300) * 15
        total = total + bill
    print(total)