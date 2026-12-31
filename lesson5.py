employees = [
    {"name": "Aqib", "salary": 6000},
    {"name": "Ahmed", "salary": 4000},
    {"name": "John", "salary": 4500},
    {"name": "Rahim", "salary": 7000},
    {"name": "David", "salary": 3500},
]


# 1. Calculate bonus (percentage defaults to 10%)
def calculate_bonus(salary, percentage=10):
    return salary * percentage / 100


# 2. Return employees earning more than 4500
def get_high_salary_employees(employees):
    return [employee for employee in employees if employee["salary"] > 4500]


# 3. Sort employees by salary in descending order using lambda
sorted_employees = sorted(
    employees,
    key=lambda employee: employee["salary"],
    reverse=True,
)


# 4. Use map() to create a list containing only employee names
employee_names = list(map(lambda employee: employee["name"], employees))


# 5. Calculate total salary using a separate function
def calculate_total_salary(employees):
    total = 0
    for employee in employees:
        total += employee["salary"]
    return total


if __name__ == "__main__":
    print("Bonus for a salary of 6000 (default 10%):", calculate_bonus(6000))
    print("Bonus for a salary of 6000 at 15%:", calculate_bonus(6000, 15))
