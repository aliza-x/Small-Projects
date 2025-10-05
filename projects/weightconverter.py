weight = float(input("Enter weight: "))
units = input("Enter the units to convert to (kilograms(K) or pounds(L)): ")

if units == "L" :
 weight = weight * 2.205
elif units == "K" :
 weight = weight / 2.205
else:
 print("Invalid unit")
weight = round(weight, 2)
print(f"Weight in {units} is {weight}") 
