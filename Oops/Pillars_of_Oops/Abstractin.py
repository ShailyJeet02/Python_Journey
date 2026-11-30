# Abstraction => Hiding internal implementation details and showing only essential features.

# Importing ABC module
from abc import ABC, abstractmethod

# Creating an abstract class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


# Creating a child class
class Dog(Animal):

    def sound(self):
        print("Dog barks.")


# Creating an object
d1 = Dog()

# Calling the method
d1.sound()