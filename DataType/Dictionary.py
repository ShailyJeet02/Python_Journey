# Dictionary key ==> collection of {key : value } pairs
# mutable

marks = {"Math" : 99 , "Physics": 97, "Chemistry": 99}
# print(marks,type(marks))


# marks["Physics"] = 95
# print(marks["Physics"])

# # Add new 
# marks["English"] = 93
# print(marks["English"])
# print(marks)


#loop
for key in marks:
    print(key, marks[key])