employees = [
    {"name": "Aqib", "salary": 6000},
    {"name": "Ahmed", "salary": 4000},
    {"name": "John", "salary": 4500},
    {"name": "Rahim", "salary": 7000},
    {"name": "David", "salary": 3500}
]

# 1. Print employees earning more than 4500 using if
print("Employees earning more than 4500:")

for employee in employees:
    if employee["salary"] > 4500:
        print(employee["name"], employee["salary"])


# 2. Print all employee names using a for loop
print("\nAll Employee Names:")

for employee in employees:
    print(employee["name"])


# 3. Calculate total salary using a loop
total_salary = 0

for employee in employees:
    total_salary += employee["salary"]

print("\nTotal Salary:", total_salary)


# 4. List comprehension: employees earning at least 5000
high_salary_employees = [
    employee for employee in employees
    if employee["salary"] >= 5000
]

print("\nEmployees earning at least 5000:")

for employee in high_salary_employees:
    print(employee)


# 5. Calculate average salary
average_salary = total_salary / len(employees)

print("\nAverage Salary:", average_salary)