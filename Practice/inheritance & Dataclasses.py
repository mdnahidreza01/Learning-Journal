from dataclasses import dataclass, field

# INHERITANCE PART:
#########################################################################


class Employee:

    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def full_name(self):
        return "{} {}".format(self.first, self.last)

    def apply_raise(self):
        self.pay = (self.pay * self.raise_amt)


class Developer(Employee):

    raise_amt = 1.10

    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang


class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_employee(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_employee(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_employees(self):
        for emp in self.employees:
            print("-->>", emp.full_name())


dev1 = Developer('Abid', 'Hasan', '5000', 'Python')
dev2 = Developer('Ashik', 'Miah', '7700', 'Java')
mgr1 = Manager('Shakil', 'Ahmed', 12000, [dev1])


# print(emp1)
# print(emp2)


# print(dev1.email)
# print(dev2.email)

# print(dev2.full_name())
# print(dev2.prog_lang)

# mgr1.add_employee(dev2)
# mgr1.remove_employee(dev1)

# print(mgr1.email)
# mgr1.print_employees()

print(isinstance(mgr1, Manager))

print(issubclass(Manager, Developer))

# DATACLASS PART:
######################################################################

# The @ is for dataclass and the '(frozen=True)' -> immutable


@dataclass(frozen=True)
class Person:
    name: str  # __init__ method
    age: int
    password: str = field(repr=False)  # password will be hidden
    devices: list[str] = field(default_factory=list[str])
    is_alive: bool = True

    def __post_init__(self):
        if self.age < 0:
            # 'raise' shows an error declining the negative input for the objects
            raise ValueError("Age cannot be Negative")


person1 = Person('Tom', 25, 'tomas123', devices=[
                 'laptop', 'Phone', 'Calculator', 'Tablet'])
person2 = Person('Jerry', 25, 'jerry@001',
                 devices=['phone', 'desktop', 'camera'])

# person1.age = 19          # The instance of the Person dataclass is immutable !
# print(person1.age)

print(person1, person2)  # __repr__ method
print(person1.name, '&', person2.name)  # __repr__ method
print(person1 == person2)  # __eq__ method
print(person1.age == person2.age)  # __eq__ method
