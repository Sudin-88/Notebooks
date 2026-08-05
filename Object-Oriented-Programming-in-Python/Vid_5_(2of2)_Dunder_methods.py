"""
Dunder/Magic/Special methods:
Dunder methods (short for (d)ouble (under)score  methods) are special methods in Python that 
have double underscores at both the beginning and end of their names (e.g., __init__, __str__). 
They they are automatically invoked by Python behind the scenes 
to power built-in functions, operators, and class behaviors

"""
print(1+2)      #adds
print('a'+'b')  #concatenate
#notice that based on what object you are working with,the behavior of the operator '+' is different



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

    

    


emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'Employee', 60000)

print('\n')

print((repr(emp_1)))
print((str(emp_1)))


"""
Good practice to implement repr() and str() them on your class:
def __repr__(self):
        return "Employee('{}', '{}', {})".format(self.first, self.last, self.pay)

def __str__(self):
        return '{} - {}'.format(self.fullname(), self.email)
"""

# print(emp_1 + emp_2) #error-unsupported operand type(s) for +: 'Employee' and 'Employee'


"""
In fact + on two integers i.e
print(1+2)
is basically print(int.__add__(1,2))
i.e accessing the __add__ dunder method defined on the integer class and passing the 
instances of the integer class(integer objects) 1 and 2

and for strings its:
print('a'+'b')
is basically print(str.__add__('a','b'))
i.e accessing the __add__ dunder method defined on the string class and passing the 
instances of the string class(string objects) 'a' and 'b'

"""

"""
Similarly we can customize these operations for our class:

def __add__(self, other):
        return self.pay + other.pay

print(emp_1 + emp_2) ---> sum of their pay
"""


"""
Similarly,
print(len('test'))
is basically
print ('test'.__len__())
regular function inside the string class being accessed from a instance hence the instance ('test') automatically gets passed as self
"""

print ('test'.__len__())

"""
Operator overloading is a programming feature that allows standard operators (like +, -, ==, or \([ \ ]\)) 
to have custom behaviors when used with user-defined data types (like objects and classes).
"""