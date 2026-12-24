years = [2000,2004,1900,2034,2023,2024]
for i in range(0,len(years),+1):
    if years[i]%400 == 0:
        print(years[i])
    elif years[i]%4 == 0 and years[i]%100 != 0:
        print(years[i])
    