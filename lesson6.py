from dataclasses import dataclass


# Part A: Base Employee class
class Employee:
    def __init__(self, employee_id, name, salary, department):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary
        self.department = department

    # Part D: Encapsulation
    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = value

    def display_details(self):
        print(f"Employee: {self.name}")
        print(f"Department: {self.department}")
        print(f"Annual Salary: {self.calculate_annual_salary()}")

    def calculate_annual_salary(self):
        return self.salary * 12

    def calculate_bonus(self):
        return self.salary * 0.10


# Part B: Manager inheritance
class Manager(Employee):
    def __init__(self, employee_id, name, salary, department, team_size):
        super().__init__(employee_id, name, salary, department)
        self.team_size = team_size

    def calculate_bonus(self):
        return self.salary * 0.20


# Part B: Developer inheritance
class Developer(Employee):
    def __init__(
        self, employee_id, name, salary,
        department, programming_language
    ):
        super().__init__(employee_id, name, salary, department)
        self.programming_language = programming_language

    def calculate_bonus(self):
        return self.salary * 0.15


# Part E: Dataclass
@dataclass
class EmployeeDto:
    employee_id: int
    name: str
    department: str


# Part C: Polymorphism
employees = [
    Employee(1, "Aqib", 6000, "Engineering"),
    Manager(2, "Ahmed", 8000, "Management", 8),
    Developer(3, "John", 5000, "Engineering", "Python")
]

for employee in employees:
    employee.display_details()
    print(f"Bonus: {employee.calculate_bonus():.0f}")
    print()

# Dataclass example
dto = EmployeeDto(1, "Aqib", "Engineering")
print(dto)