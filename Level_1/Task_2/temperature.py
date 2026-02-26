temp = float(input("Enter the temperature:"))
unit = input("Enter the unit (C for Celsius, F for Fahrenheit):").upper()

if unit == "C":
    result = (temp * 9/5) + 32
    print(f"{temp}°C is equal to {result}°F")
elif unit == "F":
    result = (temp - 32) * 5/9
    print(f"{temp}°F is equal to {result}°C")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")