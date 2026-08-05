"""
"First block start"

class cell:
    def __init__(self,mass,volume):
        self.mass=mass
        self.volume=volume
        self.density= mass/volume

#We intitialize a new instance of the cell class. C1 is cell 1
c1=cell(11,6)
c2=cell(11,5)
c3=cell(10,2)
print(c3.density) #---prints 5 ,okay
c4=cell(9,1)

"First block end"
"""

"""
"Second block start"
#Now what if the assignment of mass in c3 has to be updated to 20
#Let's try that out
c3.mass=20
#BUT
print(c3.density) #----> prints out 5 still but we expected 10
#What's the problem here?
# The problem here is that only the mass attribute of c3 was changed with no change in density attribute of c3
# This isn't an ideal situation we want the density to chagne if we change any of it's inputs right.

"Second block end"
"""

"""
"Third block start"
#One immediate thought that comes to my mind is why don't we write the code as below:
class cell:
    def __init__(self,mass,volume):
        self.mass=mass
        self.volume=volume
        self.density= self.mass/self.volume

#Since the self.density is defined using self.mass/self.volume any change in self.mass should bring change in self.desnity right?
#Let's try it out
c3=cell(10,2)
c3.mass=20
#BUT
print(c3.density) #----> prints out 5 still but we expected 10

#So what's the problem here?
#The problem is that the __init__ method only runs once per instance i.e during the initialization of that particular instance
#If we wan't more control after the initilizaation beyond just storing stuff in the attributes when they were intialized  we have to use other ways.


"Third block end"
"""

"""
"Fourth block start"
#Let's see how that's done
class cell:
    def __init__(self,mass,volume):
        self.mass=mass
        self.volume=volume
        
    def density(self):
        density= self.mass/self.volume
        return density

c3=cell(10,2)
c3.mass=20
print(c3.density()) #----> prints out 10 as expected
#So use functions when dealing with derived data

"Fourth block end"
"""


"Fifth block start"
# So why exactly to use @property stuff when functions work perfectly fine.
#Some advantages are:

#1. MAKING OUR CODE CONSISTENT
# print(c3.mass)      # No parentheses
# print(c3.volume)    # No parentheses
# print(c3.density())  # Parentheses required!

# All these are at the end property of a particular cell.
# Remembering which property to access as a attribute and which to access as a method with () is just simply inconvenient.
# Remember that just doing c3.density doesn't give the the required value 
# print('\n')
# print(c3.density)
# print(c3)
# print('\n')
#So we want something that makes our code consistent

#2. DATA PROTECTION
#c3.density=100
#print (c3.density)
#Notice how we are able to change desnity without changing mass and volume 
#(because c3.density essentially create a new density attribute for c3 and stored 100)
#We can make the compute variable read only using property decorator

"Fifth block end"


"""
"Sixth block start" "(PROPERTY DECORATORS)"
#Now we will see how property decorators fix both of these problems
class cell:
    def __init__(self,mass,volume):
        self.mass=mass
        self.volume=volume

    @property
    def density(self):
        density= self.mass/self.volume
        return density

c3=cell(10,2)
c3.mass=20
print(c3.density) #----> we treat the method density() like variable here (CONSITENCY)

#c3.density=500 #----> Throws an error that says "AttributeError: property 'density' of 'cell' object has no setter" (DATA PROTECTION)(READ ONLY)
#Also lets try the below code, comment out the line just above this
#print(c3.density()) #----> Throws error that says "TypeError: 'float' object is not callable"

# (VOCAB)
# By using @property we changed the "density function" to a property of the class "cell"(Chatgpt: not accurate but fine for now re)
# Hence we say "density" is a property of the "cell" class instead of "density" is a method of the "cell" class

# When we read c3.density ,python sees that density is a property of the associated class 
# of the instance c3 and it calls the density's "getter" function behind the scenes.
# The getter function is basically density() that we defined.
# This lets the function masquerade itself as a variable.


"Sixth block end"
"""



"""
"Seventh block start"
#Now what we want is to block any negative value from entering the mass attribute.
#What we could do is:
class cell:
    def __init__(self,mass,volume):
        if mass<0:
            self.mass= None
        else:
            self.mass=mass
        self.volume=volume

c2=cell(-10,5)
print(c2.mass)
# The problem here is that init only runs during initialization so during inititlaization we are blocked from creating
# these negative values but later we can change them.
c2.mass=-100
print(c2.mass)
#So what we do is define the mass as a property of the class 
#and use a very useful thing call setter.
#Let's see what that is

"Seventh block end"
"""


"""
"Eighth block start(SETTER)" 
###HEADS UP: THIS CODE DOESNT RUN ,REASON IS AT THE END OF THE BLOCK
class cell:
    def __init__(self,volume,mass):#gets triggered as soon as a new isntance of the class gets created
        self.volume=volume
        self.mass=mass # This line triggers the setter of the "mass" property

    @property #When ever somthing tries to read "mass" property of a instance (eg c1) this line gets triggered
    def mass(self): #getter function of "mass" property
        return self.mass
    
    #(note the structure @property.setter)
    @mass.setter # triggers when there is assignment in the mass property of any instance 
    def mass(self,mass): #setter function of "mass" property
        if mass<0:
            raise ValueError("Negative mass") #Stops the program
        self.mass=mass

c2=cell(10,5)
print(c2.mass)

##THE CODE DOESN'T RUN BECAUSE INSIDE THE @mass.setter we did self.mass=mass, this agains calls the setter instead of doing
##the required assignment and this goes on and on.
##Same thing happens in the getter function return self.mass triggers the getter function from inside the getter function.
##Didn't modify the code in place coz  thought process for writing this logic is bound to be repeated in the future.

##Also a quick note: If you define a certain property you absolutely have to define the setter
#before any kind of assignment to it. c2=cell(10,5) will trigger the setter eventually inside
#__init__ and if setter is not found #AttributeError: property 'mass' of 'cell' object has no setter
#So setter is not only for checking the values rather it is a prerequisite for any kind of  
#assignment to the property of a instance of the class

"Eighth block end"
"""


"""
"Ninth block start"
class cell:
    def __init__(self,volume,mass):#gets triggered as soon as a new isntance of the class gets created
        self.volume=volume
        self.mass=mass # This line triggers the setter of the "mass" property

    @property #When ever somthing outside of the class block tries to read "mass" property of a instance (eg c1) this line gets triggered
    def mass(self): #getter function of "mass" property
        return self.mass ##PROBLEMATIC(CALLS THE GETTER FUNCTION)

    #(note the structure @property.setter)
    @mass.setter # triggers when there is assignment in the mass property of any instance (also note the structure @property.setter)
    def mass(self,mass_value): #setter function of "mass" property
        if mass_value<0:
            raise ValueError("Negative mass") #Stops the program
        self.mass=mass ##PROBLEMATIC (CALLS THE SETTER FUNCTION)

c2=cell(10,5)
print(c2.mass)

"Ninth block end"
"""

"""
"Tenth block start (FIXED)"
class cell:
    def __init__(self, volume, mass_rec):
        self.volume = volume
        self.mass = mass_rec # This line triggers the setter of the "mass" property

    @property 
    def mass(self): 
        # Crucial fix: return the hidden _mass, NOT self.mass
        return self._mass
    
    #(note the structure @property.setter)
    @mass.setter 
    def mass(self,mass_rec): #Note that using mass as variable works perfectly fine too but visually clashes with different 'mass' everywhere else 
        if mass_rec < 0:     #so just written a different variable here (like mass_received)
            raise ValueError("Negative mass") #Stops the program
        # Crucial fix: store the data in the hidden _mass, NOT self.mass
        self._mass = mass_rec
        
c2 = cell(10, 5) #Triggers the setter function during intitialization
print(c2.mass)   #Triggers the getter function
# This works as expected and we don't have to deal with the _mass on our main code.
#To understand this start from the c2=cell(10,5) and go with the flow of the program sequences after that,
#meaning pass reference of object c2 to self, volume=10...then self.mass triggers setter now go look at that....
#The reason this works is when obj5.mass is assigned m1, obj5._mass stores that and when obj5.mass 
# is read obj5._mass is returned
#
"Tenth block end"
"""

"""
The Convention:
The  fix using self._mass is the accepted standard. The single underscore is an agreement in Python saying,
"Hey, this is an internal variable. Please don't touch it directly from outside the class." 
This seperates the public interface (.mass) from the internal storage (._mass).
"""

"""
"Eleventh block start"
##Let's delete some instance variables relating to various instances

class cell:
    def __init__(self, volume, mass_rec): 
        self.volume = volume
        self.mass = mass_rec # This line triggers the setter of the "mass" property

    @property 
    def mass(self): #getter function of "mass" property
        return self._mass
    
    #(note the structure @property.setter)
    @mass.setter 
    def mass(self,mass_rec): #setter function of "mass" property
        if mass_rec < 0:   
            raise ValueError("Negative mass") #Stops the program
        self._mass = mass_rec

        
c50 = cell(15, 25) 
c51= cell(55,85)
c52= cell(89,99)

del c50.volume #deletes volume attribute from instance c50
#print(c50.volume) #AttributeError: 'cell' object has no attribute 'volume'
print(c51.volume) #prints 10

#del c50.mass #AttributeError: property 'mass' of 'cell' object has no deleter
#This is because the deleting stuff for "property" occurs via a deletor function of that property
#The underlying reason seems to be with a dictionary __dict__ and whatnot.Leave this stuff for now.

# #To do this we now add
# @mass.deleter
#     def mass(self): #triggered during del c50.mass
#         # Option A: Block deletion entirely
#         raise AttributeError("You are not allowed to  delete the mass property of any object")

        #OR

# @mass.deleter
#     def mass(self): #triggered during del c50.mass
#         # Option B: delete the data)
#         del self._mass
#         print("mass record deleted")

del c50.mass
print (c51.mass)
print (c50.mass) #After deleted: AttributeError: 'cell' object has no attribute '_mass'. Did you mean: 'mass'?
"""

"""
It seems you can create custom decorators and there's more to this stuff.
For now based on what I've seen till now and stuff from @staticmethod etc,
"Decorators change how a function behaves or how Python treats it."

"""


"""
volume attribute of instance of the cell class (not volume attribute of class because volume is not a class variale)
(c2.volume-> volume attribute of object c2)
mass function of the cell class converted to mass property of the cell class
(not mass property of the object because mass is just a function hiding as a variable when we access "mass property"
of a object c2. we are essentially calling the mass function(density stuff too similar to this)
(The property itself belongs to the class, while the property's value is computed/stored for each instance.)

Also suggestions from web:
If it feels like a verb, probably use a method. If it feels like a noun/property of the object, @property might make sense.
A property is useful if the value depends on some other properties AND those properties will change. 
"""




