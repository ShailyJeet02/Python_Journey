# OPERATOR PRECENDENCE

"""Priority	Operator    	Description
1	           ()	            Parentheses
2	           **	            Exponentiation
3	           +x, -x, ~x	   Unary operators
4	           *, /, //, %	    Multiplication, division, etc.
5	           +, -          	Addition, subtraction
6	           <<, >>	         Bitwise shifts
7	           &	            Bitwise AND
8	           ^	            Bitwise XOR
9	           \|	            Bitwise OR
10	           ==, !=, >, <, >=, <=	Comparisons
11	           not	           Logical NOT
12	           and	           Logical AND
13	           or	           Logical  """






# Arithmetic Operator

print("Arithmetic Operator")

print(5 + 3)
print(5 - 3)
print(5 * 3)
print(5 / 3)
print(5 // 3)
print(5 % 3) # modulo -> remainder
print(5 ** 3)

# assignment operators
x = 1 
# x = x + 5
x += 5
print(x)


# Comparison operator  <, >, >=, <=, ==, !=

print("Comparison operator")
print(3 > 2 )
print(3 > 2 )
print(2 != 2)


#logical operator OR , AND , NOT

stt1 = 3 > 2
stt2 = 3 > 2

print(stt1 or stt2)
print((3 > 5) or (3 > 12))

print((3 < 5) and (3 > 12))
print((3 < 5) and (3 < 12))


print(not(3 > 2))


