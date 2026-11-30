 # Inheritance => One class can use the properties and methods of another class.
 
 # Parent class
class Animal:

    def eat(self):
        print("Animal is eating.")


# Child class
class Dog(Animal):
    pass


# Creating an object
d1 = Dog()

# Calling parent class method
d1.eat()