unit = input("Is this temperature in Celsius or Fahrenheit? (C/F): ")
temp = float(input("Enter temperature: "))
if unit == "C":
    temp = round((temp * 9/5) + 32,2)
    print(f"Temperature in Fahrenheit is {temp}")
elif unit == "F":
    temp = round((temp - 32) * 5/9,2)
    print(f"Temperature in Celsius is {temp}")
else:
    print(f"Invalid unit: {unit}")
