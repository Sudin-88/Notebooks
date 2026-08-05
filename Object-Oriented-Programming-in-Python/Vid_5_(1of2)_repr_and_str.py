"""
Summary of all these stuff:

1.repr should be defined for our class such that it gives the "representation" of our object.
Meaning using the output of print(repr(obj)) we can create that said object.
Unambigous/official/formal/for developer

2.str should give user friendly "string" that describes the object during print(str(obj))
readable/informal/for user

Both functions return a string. repr returns a string that can be used to create that object,not the literal object
Note that these are not hardcoded rules but rather accepted practice.
"""

a = [1,2,3,4]
b = 'sample string'

print(repr(a))
print(str(a))
#Notice both have output same

print('\n')

print(repr(b))
print(str(b))
#Notice upper one has  quote but lower one doesn't

#It's not quite apparant what the differences between the two functions are from these tests.

"""
From python docs:
object.__repr__(self)
Called by the repr() built-in function to compute the “official” string representation of an object.
If at all possible, this should look like a valid Python expression that could be used to recreate 
an object with the same value (given an appropriate environment).
If this is not possible, a string of the form <...some useful description...> should be returned.
The return value must be a string object. (error nai dincha if tried to return non string: TypeError: __repr__ returned non-string (type int))
If a class defines __repr__() but not __str__(), then __repr__() is also 
used when an “informal” string representation of instances of that class is required.
This is typically used for debugging, so it is important that the representation is information-rich and unambiguous. 
A default implementation is provided by the object class itself. (memory address  print huncha)

object.__str__(self)
Called by str(object), the default __format__()(f"a={a}" stuff inside print()) implementation, and the built-in function print(), 
to compute the “informal” or nicely printable string representation of an object.
The return value must be a str object.
This method differs from object.__repr__() in that there is no expectation that __str__() return a valid Python expression:
a more convenient or concise representation can be used.
The default implementation defined by the built-in type object calls object.__repr__().
(This means if you create a class and do not define __str__, but you do define __repr__, 
Python will automatically route any calls to str() or print() directly to your __repr__ method.)
"""


#A return value must be a string object.Let's see that
print('\nObject type of repr and str')
print(type(repr(a)))
print(type(str(a)))
print(type(repr(b)))
print(type(str(b)))
print(repr(a)+b) #Valid coz both b and repr(a) is string
#"A return value must be a string object.True that."



#repr ko kura: If at all possible, this should look like a valid Python expression that could be used to recreate 
#an object with the same value (given an appropriate environment)
"""
Gemini:
For eg:
Let's say we have a Point class that represents coordinates on a map.

Python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        # Returns a string that looks like code to recreate the object
        return f"Point({self.x}, {self.y})"

    def __str__(self):
        # Returns a user-friendly, readable string
        return f"({self.x}°, {self.y}°)"
If we create an instance of this class:

p = Point(45, 90)
Here is how the two methods differ based on that "valid Python expression" rule:

(1)
print(p) (calls __str__ (Why?-Look the python docs above)) ---> Output: (45°, 90°)
This is a nice, informal representation for humans. 
However, you can't type (45°, 90°) into Python to create a Point object.
It's not a valid Python expression for this class.

(2)
repr(p) (calls __repr__) * Output: Point(45, 90)
Why: This is a valid Python expression. 
If you copy Point(45, 90) and run it in your code, 
Python will successfully execute it and build a new Point object with those coordinates.

Built-in Python Examples
You see this behavior in Python's built-in types all the time:

Data Type:String
__str__ (Informal)- Hello World
__repr__ (Valid Expression)- 'Hello World' (includes the quotes so it's valid code)

Data Type:List
__str__ (Informal)-[1, 2, 3]
__repr__ (Valid Expression)-[1, 2, 3]

Data Type:Datetime
__str__ (Informal)-2024-05-15 22:58:41
__repr__ (Valid Expression)- datetime.datetime(2026, 6, 17, 22, 58, 41)


What if it's not possible?
As the documentation notes, sometimes an object relies on an open network connection,
a file stream, or a complex database state that cannot be recreated with a simple line of code.
In those cases, you fall back to the standard fallback format using angle brackets, 
which explicitly tells the developer it is not a valid expression
for eg:
<DatabaseConnection host="localhost" status="connected">
The documentation says: "If this is not possible, a string of the form <...some useful description...> should be returned."

"""


from datetime import datetime, UTC


t1 = datetime.now(UTC)
t2 = str(t1)

#Suppose we don't know what t1 and t2 are

#We first print the readable version using print or equivalent print(str) which both gives us current time.(Readable)

print('\n')

print('t1',':',t1)   #or equivalently print(f"t1: {str(t1)}") 
print('t2',':',t2)   #or equivalently print(f"t2: {str(t2)}") 
print(f"t1: {str(t1)}")
print(f"t2: {str(t2)}") 

print('\n')

#To know unambiguous form of these two variables we print the repr and see that repr gives string for t2 
# and datetime object for t1 (tbh for t1 too string is received but in the datetime object format)
print(f"repr(t1): {repr(t1)}")
print(f"repr(t2): {repr(t2)}")

"""
What does "A default implementation is provided by the object class itself" mean?

Gemini:
In Python, every single class you create automatically inherits from a base class called object, even if you don't explicitly type it.
Because of this inheritance, your classes instantly inherit a "default" version of __repr__ and __str__ without you having to write a 
single line of code for them.

What does the default __repr__ look like?
If you don't define your own __repr__, Python falls back to the default one provided by the base object class.
It returns a string containing the class's memory address and module name look like this:

class User:
    def __init__(self, name):
        self.name = name

u = User("Alice")

print(repr(u))  
# Output: <__main__.User object at 0x102cb6be0>
Because this default output looks like <...some useful description...>, it tells you exactly what type of 
object it is and where it lives in memory, fulfilling the backup requirement mentioned
in the docs (If this is not possible, a string of the form <...some useful description...> should be returned.) when
a "valid Python expression" 
isn't available.
"""

"""
cant i create str but not repr
gemini:
Yes, you can. You can define __str__ without defining __repr__.
However, you need to be aware of how Python's fallback chain behaves in this scenario, because it behaves a bit differently than before.
What happens if you only define __str__?
If you only define __str__, Python will use it when you call print() or str(). 
But if you call repr(), Python will fall back to the default object representation (the one with the memory address).
"""




