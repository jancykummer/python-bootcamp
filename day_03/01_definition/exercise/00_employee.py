class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
        self.tasks = []

    def __str__(self):
        return  f"Employee {self.name} with tasks: {self.tasks}"

    def work(self, task):
        self.tasks.append(task)
        print(f"{self.name} is working on {task}")

class Recruiter(Employee):
    def __init__(self, name, employee_id, recruiting_software):


employee = Employee("Richard", "E001")
employee2 = Employee("Jelly", "E002")
employee2.work("Slides")

print(employee2)

