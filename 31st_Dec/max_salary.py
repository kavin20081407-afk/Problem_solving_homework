def max_salary(emp_names, salary):
    maximum = salary[0]
    name = emp_names[0]

    for i in range(1, len(salary)):
        if salary[i] > maximum:
            maximum = salary[i]
            name = emp_names[i]

    return name


emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]

print(max_salary(emp_names, salary))