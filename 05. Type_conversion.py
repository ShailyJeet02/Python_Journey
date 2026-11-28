# Original values
a = 10
b = 20.5
c = "30"
d = True


# 1. Convert Integer into other types
print(float(a))    # int to float: 10.0
print(str(a))      # int to string: "10"
print(bool(a))     # int to bool: True


# 2. Convert Float into other types
print(int(b))      # float to int: 20
print(str(b))      # float to string: "20.5"
print(bool(b))     # float to bool: True


# 3. Convert String into other types
print(int(c))      # string to int: 30
print(float(c))    # string to float: 30.0
print(bool(c))     # string to bool: True


# 4. Convert Boolean into other types
print(int(d))      # bool to int: 1
print(float(d))    # bool to float: 1.0
print(str(d))      # bool to string: "True"