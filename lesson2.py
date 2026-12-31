employee_name: str = "Aqib"
employee_age: int = 30
employee_salary: float = 4500.50
is_active: bool = True

def display_employee(name: str, age: int, salary: float) -> None:
    print(f"Employee: {name}")
    print(f"Age: {age}")
    print(f"Salary: {salary}")

display_employee(employee_name, employee_age, employee_salary)
