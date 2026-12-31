employees = [
    {"id": 1, "name": "Aqib", "department": "IT", "salary": 5000},
    {"id": 2, "name": "Ahmed", "department": "HR", "salary": 4000},
    {"id": 3, "name": "John", "department": "Finance", "salary": 4500}
]


for emp in employees:
    print("Employee Name:", emp["name"])

print("Employees Count:", employees.count)    

employee = {
    "id": 4,
    "name": "Rahim",
    "department": "Engineering",
    "salary": 5000
}    

employees.append(employee)

for employee in employees:
    if employee["name"] == "Aqib":
        employee["salary"] = 6000

print("\nUpdated Aqib's Salary:")
print(employees[0])



for employee in employees:
    if employee["salary"] > 4500:
        print(employee["name"], employee["salary"])

departments = set()

for employee in employees:
    departments.add(employee["department"])

print("\nUnique Departments:")
print(departments)        