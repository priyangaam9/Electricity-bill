#Write a program to calculate the electricity bill. 
# The bill is calculated by checking the number of units consumed. 
# Suppose the user is consuming less than 50 units. 
# The per-unit cost will be 2.60, and the tax on that bill will be 25. 
# If a user is consuming more than 50 but less than 100. 
# Then the per-unit cost will be 3.25, and the tax on that bill will be 35 
# If the user is coming more than 100 and less than 200. 
# Then the per-unit cost will be 5.26, and the tax will be 45 
# And above 200, the cost of the unit is 8.45, and the tax is 75.

num_units = int(input("Enter the number of units you are consuming: "))
if num_units < 50: 
    bill = num_units*2.60+0.25
    print("Your final bill: ", bill)
elif num_units > 50 and num_units < 100: 
     bill = num_units*3.25+0.35
     print("Your final bill: ", bill)
elif num_units > 100 and num_units < 200: 
     bill = num_units*5.26+0.45
     print("Your final bill: ", bill)
elif num_units > 200:
     bill = num_units*8.45+0.75
     print("Your final bill: ", bill)
else:
     print("Inavlid number, please re-enter")