emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]
max_salary = salary[0]
index = 0
for i in range(1,len(salary),+1):
    if salary[i] > max_salary:
        max_salary = salary[i]
        index = i
print(emp_names[index])
