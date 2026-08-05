
"""
Let's look at difference between regular methods, class methods and static methods

Regular methods in a class automatically take the instance as the first argument which we called self by convention.
(A little correction:A regular method does not automatically take the instance.
When a regular method is accessed through an instance, Python automatically binds that instance as the first argument)

To make methods automatically take in class as the first argument(a class method) 
we add a decorator to the top called @classmethod
(A little correction:When a method is decorated with @classmethod, 
Python binds the class object as the first argument when the method is accessed through either the class or an instance.)
use 'cls' as the first argument as a convention 
(can't use class because it is a keyword (reserved words that form the syntax and structure of the language))
"""

import datetime #Used at last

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

    # @classmethod #Putting this decorator here automatically passes the class to the function below it instead of the instance
    def set_raise_amt(cls, amount):
        cls.raise_amt = amount
        #here we are now working with class instead of instance

    




emp_1 = Employee('Corey', 'Schafer', 50000)
emp_2 = Employee('Test', 'Employee', 60000)


print(Employee.raise_amt) #raise_amount of class
print(emp_1.raise_amt)  #raise_amount of instance 
#(gives value of attribute "raise_amount" of that instance and if not present searches it's class for that attribute and gives it)
print(emp_2.raise_amt)

#Employee.set_raise_amt(1.05)
emp_1.set_raise_amt(1.05) #alternatively, this can be done too but doesn't make sense to do it this way so forget it
#since we are accessing a class variable from a instance which isn't intuitive  and seems off.
#Chatty gave a weird example(forget it for now) and says the wording is too strong so a better wording is:
#Calling classmethods from the class is usually clearer because the method conceptually affects the class rather than a specific instance.

print('\n')
print(Employee.raise_amt) #raise_amount of class
print(emp_1.raise_amt)  #raise_amount of instance 
print(emp_2.raise_amt)
print('\n')

#CLASS METHODS AS ALTERNATIVE CONSTRUCTORS
#Class methods can be used to provide multiple ways to create objects/instances of our class

"""
For example we receive Employee names as comma seperated values as:
"""
emp_str_1 = 'John,Doe,70000'
emp_str_2 = 'Steve,Smith,30000'
emp_str_3 = 'Jane,Doe,90000'

"""
What we could do to create Employee instances is:
"""

first, last, pay = emp_str_1.split(',')
new_emp_1 = Employee(first, last, pay)

print(new_emp_1.email)


"""
And continue this for other Employees as well. But if it is quite common that we recieve
the Employee details as string, the below method is more elegant. 

First we define:

(copy and paste this inside our class)
@classmethod 
def from_string(cls, emp_str):
    first, last, pay = emp_str.split(',')
    return cls(first, last, pay) #New instance created here and then returned

"""
#Uncomment this all single commented stuff after you pasted the above class method inside the class
# emp_str_50 = 'Kevin,DB,70000'
# emp_str_51 = 'Van,Buyten,30000'
# emp_str_52 = 'Alberto,DelRio,90000'

# new_emp_50 = Employee.from_string(emp_str_50) 
# #new instance created and returned by from_string method is stored in the variable new_emp_50
# print(new_emp_50.email)

""""
2nd method is much cleaner since we already provided a nice method that parses the string and returns the
instance created.
"""

"""
Showed a few implementations in datetime.py
He opened _pydatetime.py(google it) it seems.Not went over the full details for now.
"""




#STATIC METHODS
"""
Static methods don't pass anything automatically unlike regular(passes instance as first argument) 
and class methods(passes class as first argument).
They just behave like normal functions but we include them in our class because they
have some logical connection with the class.

Let's say we wanted a simple function that returns whether a given day is
weekday or not.
It's quite apparant that this doen't required the instance or the class as parameters
for it to function.
We just keep it inside the class because it has some logical connection with the Employee class.

The function is:

    (@staticmethod .... yo narakhi try gara first...and below comments look first all)
    def is_workday(date_received):
        if date_received.weekday() == 5 or date_received.weekday() == 6: # a.weekday() returns day of week as integer
            return False
        return True


####This block not fully accurate (concluded after removed @staticmethod decorator and ran a few tests)
@staticmethod #If we didn't put this here instance would have been automatically passed as the first argument
def is_workday(date_received):
    if date_received.weekday() == 5 or date_received.weekday() == 6: # a.weekday() returns day of week as integer
        return False
    return True
#####
    
'#If we didn't put this here instance would have been automatically passed as the first argument'
Not fully completete sentence, it should be
'#If we didn't put this here instance would have been automatically passed as the first argument when calling from the
instance itself. '
For eg, Employee.workday(my_date) diyo vane it would not throw an error as i expected,
I expected that by putting the @staticmethod every first argument will automatically be/should be that of the instance
So i expected the above line to throw an error because my_date is not an Employee class object and I thought
since we didn't put @staticmethod the is_workday function expected a instance as it's first arguement and since it didn't get
that it should throw an error.
On the contrary, the is_workday() function worked flawlessly...Why  did this happen?
coz:
1. emp1.is_workday(my_date) actually does Employee.is_workday(emp1,my_date)
This throws an error expected 1 positional argument(my_date) but received 2
2.But when we call the function as
Employee.is_workday(my_date) there is no automatic passing of the self instance
We are simply accessing the is_workday() method inside the Employee class

##So a wrong concept that i had was that the decorators forced the functions below it to take a certain value
as their first argument. 
But this was a wrong thought.The decorators don't force the functions to take in certain values as their first argument.
What they do is change the behvaior of automatic passing.

If we had used @staticmethod while deifning that function doing emp1.is_workday(my_date) would have worked cause there
is no automatic passing of emp_1 in Employee.is_workday(emp1,my_date), it will just be Employee.is_workday(my_date)

"""




# my_date = datetime.date(2016, 7, 11) # a date object(instance of date class inside the datetime module)
# print(emp_1.is_workday(my_date))
# print(Employee.is_workday(my_date))



"""
So a quick recap:

1.In regular methods:
    -Employee.fullname(emp_1) works and no automatic passing happened we passed the required arguments manually
    -emp_1.fullname() becomes Employee.fullname(emp_1) through "binding"

2.In class methods: (Python bind the class (cls) instead of an instance when the method is accessed)
    -Employee.set_raise_amt(1.05) becomes Employee.set_raise_amt(Employee, 1.05)
    # Trying Employee.set_raise_amt(1.05) without defining it as class method wouldn't work coz the function expects 2 argument and we are only passing one
    Error:  Employee.set_raise_amt() missing 1 required positional argument: 'amount' (This suggest 1.05 was passed as self)
    #Also trying Employee.set_raise_amt(Employee,1.08) after defining a classmethod #Error , Employee.set_raise_amt() takes 2 positional arguments but 3 were given
    -emp_1.set_raise_amt(1.05) also becomes Employee.set_raise_amt(Employee, 1.05)
    #If classmethod not defined here then cls=emp_1 will be passed and amt=1.05 will get passed to the set_raise_amt function thus creating a new attribute
    due to cls.raise_amount = amt and it's value will be 1.05
3.In static method:
    Removes the default passing of the instance when called from one hence
    a function defined as a static method just becomes a normal function no matter if 
    you call it from an instance or a access it throught the class.

    

In General form: (the passing behavior is a followd)

1.Regular method:def method(self):
    Accessed from an instance obj.method() becomes Class.method(obj)

2.Class method
    When accessed from instance [obj.method()] or a class [Class.method()] becomes Class.method(Class)

3.Static method
    When accessed from instance [obj.method(x)] or a class [Class.method(x)] is literally Class.method(x)

"""



"""
Chatgpt suggestion:
Biggest thing to fix: Don't describe calls as literally "becoming" other calls. That's a useful mental model, 
but technically Python is creating bound method objects during attribute lookup rather than rewriting the source code
becomes → behaves like.
That's the only wording change I'd strongly recommend.

Stuff about attribute lookup, bound method,descriptor not went into detail for now.
"""