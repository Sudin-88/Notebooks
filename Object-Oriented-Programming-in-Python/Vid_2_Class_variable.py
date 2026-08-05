"""
Class variables are variables that are shared among all instances of a class.
While isntance variables are unique for each instance class variables are same for all instances.

"""


class employee:

    raise_percent=1.04
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.email = first + '.' + last + '@email.com'
        self.pay = pay

    # #Block_1 (Accessing the class variable directly) (Doesn't work) 
    # def apply_raise(self):
    #     self.pay= self.pay*raise_percent #raise_percent wasn't defined vanera error aaucha
    #     #Class variables have to be accessed either through the class itself or the instance of the class.

    # #Block_2 (Accessing throught the class variable through a class)
    # def apply_raise(self):
    #     self.pay= (self.pay)*(employee.raise_percent) 

    #Block_3 (Accessing the class variable through an instance of the class)
    def apply_raise(self):
        self.pay= (self.pay)*(self.raise_percent)


#Uncomment while running Block 1 to 3 after that comment it
# emp_1 = employee('Corey', 'Schafer', 50000)
# print(emp_1.pay)
# emp_1.apply_raise()
# print(emp_1.pay)



"""
If raise_percent is a class variable why can we access them from an instance?

What happens is when we try to access attribute on an instance,it will first check if the instance contains that attribute
and if it doesn't than it will see if the class associated with it or any class that it inherits from contains that attribute
So what we are ultimately accessing here is the class attribute raise amount nai.  
"""
# print(emp_1.__dict__) #--> Shows what the emp1 instance of the employee class has
# print(employee.__dict__) #--> Shows what employee class has

emp_1 = employee('Corey', 'Schafer', 50000)
emp_2 = employee('PH', 'LK', 60000)

"""Let's look at some other stuff now"""

#----------------------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------

#CHANGING THE raise_percent(A class variable) externally

# Method_1 (By accessing raise_percent from the class)

# employee.raise_percent=1.05 #Changing class variable by accesing through it's class
# print(emp_1.raise_percent)  #Accessing class variable through instance
# print(emp_2.raise_percent)

#Notice that both of the employee's raise_percent changes since both of they access the classes raise_percent which changed


# Method_2 (By accessing raise_pecent from an instance of the class) 
emp_1.raise_percent=1.05 #Changing class variable by accesing through a particular instance of it
print(emp_1.raise_percent)  #Accessing class variable through that same instance
print(emp_2.raise_percent)  #Accessing class variable through different instance

# Notice that both of the prints are different!! Let's look at them closer
#First let's see if our class variable truly changed or not
print(employee.raise_percent) #It didn't
#What happened here is that a new attribute called raise_percent was created only for the instance emp_1 and
#since an attribute is present for the instance, when we use emp_1.raise_percent it returns it's own attribute
#emp_2 doesn't have that attribute so it uses the class variable which reamined unchanged

"""" 
Now ,what are the consequences of it?

(1)
If we define apply_raise() as Block_3
i.e
def apply_raise(self):
        self.pay= (self.pay)*(self.raise_percent)
We could make use of the individual raise_percent values of instances for updating the pay

(2)
But if we deinfe apply_raise as Block_2
i.e
    def apply_raise(self):
        self.pay= (self.pay)*(employee.raise_percent) 
The individual raise_percent values are not used for updating the pay rather the class variablee will be
used hence the raise_percent will be same for all employees

Number of employees wala example chai ali not nice ig.


"""