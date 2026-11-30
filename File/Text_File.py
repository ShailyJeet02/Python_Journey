# Open the file in read mode
f = open("notes.txt", "r")

# Read the file
data = f.read()

# Print file data
print(data)

# Print data type
print(type(data))

# Close the file
f.close()