name = "Shaily Jeet"
# name = 'shaily jeet'  this is also a single court string


# Original String
name = "Shaily Jeet"

# 1. upper() - Converts all characters into uppercase
print(name.upper())

# 2. lower() - Converts all characters into lowercase
print(name.lower())

# 3. capitalize() - Capitalizes the first character
print(name.capitalize())

# 4. title() - Capitalizes the first letter of each word
print(name.title())

# 5. swapcase() - Changes uppercase into lowercase and vice versa
print(name.swapcase())

# 6. casefold() - Converts string into lowercase for comparison
print(name.casefold())

# 7. count() - Counts the occurrences of a character
print(name.count("a"))

# 8. find() - Returns the index of the first occurrence
print(name.find("Jeet"))

# 9. index() - Returns the index of a character or substring
print(name.index("Shaily"))

# 10. startswith() - Checks whether the string starts with given text
print(name.startswith("Shaily"))

# 11. endswith() - Checks whether the string ends with given text
print(name.endswith("Jeet"))

# 12. replace() - Replaces old text with new text
print(name.replace("Jeet", "Roy"))

# 13. check for presence
print('S' in name)
print('s' in name)