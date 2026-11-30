

# Open a binary file in write mode
f = open("demo.bin", "wb")

# Write binary data into the file
f.write(b"Hello Python!")

# Close the file
f.close()


# Open the binary file in read mode
f = open("demo.bin", "rb")

# Read binary data from the file
data = f.read()

# Print file data
print(data)

# Print data type
print(type(data))

# Close the file
f.close()
