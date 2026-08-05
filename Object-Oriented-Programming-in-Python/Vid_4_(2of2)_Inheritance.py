"Let's create a one more subclass called manager."

class Employee:

    raise_amt = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + '.' + last + '@email.com'
        self.pay = pay

    def fullname(self):
        return '{} {}'.format(self.first, self.last)

    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amt)


class Developer(Employee):
    raise_amt = 1.10

    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang


class Manager(Employee):

    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = [] #Didn't directly pass this empty list coz "that's a topic for another video" re
        else:
            self.employees = employees

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname())


dev_1 = Developer('Corey', 'Schafer', 50000, 'Python')
dev_2 = Developer('Test', 'Employee', 60000, 'Java')
dev_3 = Developer('Hh', 'Employee', 60000, 'Java')

mgr_1 = Manager('Sue', 'Smith', 90000, [dev_1,dev_2])

print(mgr_1.email)
print(mgr_1.employees) #Note that this prints the list of references to the developer objects

#So a new function print_emps(self) was defined
mgr_1.print_emps()

#Now lets test the add_emp and remove_emp function
print('\n')
mgr_1.add_emp(dev_3)
mgr_1.print_emps()

print('\n')
mgr_1.remove_emp(dev_3)
mgr_1.print_emps()

#Also a point to be noted that if a manager doesn't supervise any employees we can skip the employee argument
#while creating the manager and the program doesnt throw an
#error that Manager.__init__() missing 1 required positional argument: 'employees' coz
#employee is automatically assigned None if nothing is there to override it's value 
#(because we defined none as it's default parameter value)

mgr_1 = Manager('No', 'one', 90000)
print(mgr_1.email)

print('\n')
print(isinstance(mgr_1,Manager))    #True
print(isinstance(mgr_1,Employee))   #True
print(isinstance(mgr_1,Developer))  #False


print('\n')
print(issubclass(Employee,Manager))    #False
print(issubclass(Developer,Manager))   #False
print(issubclass(Manager,Employee))    #True