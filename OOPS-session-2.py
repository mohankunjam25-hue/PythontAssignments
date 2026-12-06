class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary  # Protected salary

    def pay(self):
        return self._salary

    def __str__(self):
        return f"{self.name} - Salary: {self.pay()}"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


class Intern(Employee):
    def __init__(self, name, hours):
        super().__init__(name, 0)
        self.hours = hours

    def pay(self):
        return self.hours * 200


class Company:
    def __init__(self):
        self.people = []

    def add(self, person):
        self.people.append(person)

    def show_all(self):
        for person in self.people:
            print(f"{person.name} - Pay: {person.pay()}")

    def total_payroll(self):
        return sum(person.pay() for person in self.people)


# Creating employees
asha = Employee("Asha", 30000)
rohit = Manager("Rohit", 50000, 8000)
kabir = Intern("Kabir", 80)

# Creating company
company = Company()

company.add(asha)
company.add(rohit)
company.add(kabir)

# Displaying employee details
print("Employee Payroll:")
company.show_all()

# Displaying total payroll
print("\nTotal Payroll:", company.total_payroll())
