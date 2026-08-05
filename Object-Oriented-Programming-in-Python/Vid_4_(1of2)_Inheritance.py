"""
Inheritance allows us to inherit methods and attributes from the parent class.
It's useful because this allows us to create subclasses but get all of the functionality of the parent class
which we can override or even create new functionality without affecting the parent class in any way.
"""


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


class Developer(Employee): #Which class that we want to inherit from? - Put inside the bracket
    pass
   


dev_1 = Developer('Corey', 'Schafer', 50000) #Creates the instance of the class developer and stores the reference in dev_1
dev_2 = Developer('Test', 'Employee', 50000)


print(dev_1.email)
print(dev_2.first)

#Notice that without even writing a single line of code inside the developer sub class it can 
#access all the functionality of the parent class
#Python first looked at our developer class for the init method and since it didn't find it
#it walked up the chain of inheritance to find that in the employee class 
# This chain is called method resolution order re....searched a bit seems there's a lot of not quite beginneer stuff regarding this

# print(help(Developer)) #press escape if --More-- appears

print(dev_1.pay)
dev_1.apply_raise()
print(dev_1.pay)
print(dev_2.pay)


"""
1.Now what if we want the value of raise_amount=1.10 only for developers
We add
raise_amt=1.1 inside the developer block and run the program

2.What if we want to create instane of subclass with more information than the parent class can handle.
For eg. we want to pass in programming language as an attribute.
We need to give the developer class it's own init method.

def __init__(self, first, last, pay,prog_lang): #This gets invoked during Developer('Corey', 'Schafer', 50000,'Python')
    #super().__init__(first, last, pay)          #Preferred due to multiple inheritances and what not stuff re.in future videos vanchu re
    Employee.__init__(self,first, last, pay)  

    #This is going to pass self,first,last,pay to our employee class init method,self receives the reference to the object
    #that was created when we did Developer('Corey', 'Schafer', 50000,'Python')
    
    self.prog_lang=prog_lang       

#Put the above block inside the def developer and copy paste the below codes into proper place
dev_1 = Developer('Corey', 'Schafer', 50000,'python') 
dev_2 = Developer('Test', 'Employee', 50000,'hellyeah')


print(dev_1.email)
print(dev_2.prog_lang)             

"""


"""
Some extra stuff
Consider:
emp1 = employee('corey', 'schager', '5000')

What happens roughly is:
obj = employee.__new__(employee) (obj variable stores the reference to the object thats being created)
employee.__init__(obj, 'corey', 'schager', '5000') (that reference gets passed to self)
emp1 = obj (emp1 stores that same reference that obj is currently storing)
(not exactly how Python implements it internally, but conceptually close enough).
self has no idea that a variable named emp1 exists.

That's why this works:
emp1.__len__()
Python effectively rewrites it as:
Employee.__len__(emp1)
So inside __len__:
def __len__(self):
    return len(self.first)
self is the same object that emp1 refers to.
and self and emp1 are different names bound to the same object

__new__ is the method responsible for creating the object itself.
__init__ is responsible for initializing/configuring an already created object.
The object already exists before __init__ runs.

Note that this is just a surface level exploration of the topic, way more complicated under the hood it 
seems ,leave it for now.

"""
