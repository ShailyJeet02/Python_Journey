# Encapsulation => Wrapping data and methods together inside a single class.

# Creating a class
class Student:

    def __init__(self):
        self.name = "Shaily"

    # Creating a method
    def show(self):
        print("Name:", self.name)


# Creating an object
s1 = Student()

# Calling the method
s1.show()