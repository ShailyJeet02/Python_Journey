# primitive --> int , bool, float , str,
# imprimitive / complex --> list , tuple ,set , dictionary


# list --> mutable (changeable)
# collection of different items


# marks = [98, 99, 97, 93, 'A', 98.3]
marks = [98, 99, 97, 93,]
 
print(marks, type(marks))

# list operation

# length
print(len(marks))

#index
print(marks(3))
print(marks(0))
print(marks[-2])

# slicing a list - list(starting: ending)
print(marks[0:3])
print(marks[-3:]) # reverse
print(marks[:]) 
print(marks[:2]) 


for score in marks:
    print(score)
    
    
# append
marks.append(50)
print(marks)


#insert
marks.insert(1, 50)
print(marks)


print( 55 in marks)
print(99 in marks)

#clear
marks.clear()
print(marks, len(marks))