""" Practice Exercise 2

1.Take price of 3 products as input (eg - 99.5, 23.75, 16.15)
• print the total Bill amount
• print the average price


2.Take a superhero name as input & check if it starts with 'S' / 's' or not. """


# 1. Solution
Product_A = float(input("Enter a value : "))
Product_B = float(input("Enter a value : "))
Product_C = float(input("Enter a value : "))

Total_Bill = Product_A + Product_B + Product_C
print("Total_Bill of Products are ",Total_Bill)
AVg = Total_Bill/3 
print("Average of Total_Bill is ",AVg)

# 02. Solution
name = input("Enter a name : ")
print('S' in name)
print('s' in name)

