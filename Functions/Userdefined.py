# price = 100

# new_price = price + (price * 0.18)
# print(new_price)



# 2 nums sum 
 
# function Define
def sum(a, b):
    print(a+b)
sum(13, 24) # function call


# calculate GST
 
#function define
def calc_gst(price): #parameters
    new_price = price + price * 0.18
    # print(new_price)
    return new_price


#function call 
calc_gst(100) #arguments
print(calc_gst(100))
calc_gst(200)


