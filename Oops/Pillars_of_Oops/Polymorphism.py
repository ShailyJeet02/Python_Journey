# Polymorphism = The same method name can perform different tasks for different objects.

# Creating a class
class Dog:

    def sound(self):
        print("Dog barks.")


# Creating another class
class Cat:

    def sound(self):
        print("Cat meows.")


# Creating objects
d1 = Dog()
c1 = Cat()

# Calling the same method
d1.sound()
c1.sound()