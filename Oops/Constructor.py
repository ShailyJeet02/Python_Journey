# Constructor => A constructor is a special method that is automatically called when an object of a class is created.

# Creating a class
class Student:

    # Creating a constructor
    def __init__(self):
        print("Constructor is called.")

    # Creating a method
    def show(self):
        print("Hello, I am a student.")


# Creating an object
s1 = Student()

# Calling the method
s1.show()