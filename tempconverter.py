print("Temperature Converter")
unit = input("Input the unit as either Celcius, Fahrenheit or Kelvin: ")
temp = float(input("Input the temperature: "))
print("Convert to:")
print("Select unit using numbers e.g. 1 for Celcius")
cel = "1.Celcius"
far = "2.Fahrenheit"
kelvin = "3.Kelvin"
print(cel)
print(far)
print(kelvin)
option = int(input("Option: "))
if unit == "celcius":
    if option == 2:
        far = (temp * 1.8) + 32
        print(f"Your Temperature in Fahrenheit is: {far}")
    elif option == 3:
        kelvin = temp + 273
        print(f"Your Temperature in Kelvin is: {kelvin}")
    else: 
        print("Temperature is already in Celcius")
elif unit == "fahrenheit":
    if option == 1:
        cel = (temp - 32) * 5/9
        print(f"Your Temperature in Celcius is {cel}")
    elif option == 2:
        print("Temperature is already in Fahrenheit")
    else:
        kelvin = ((temp - 32) * 5/9) + 273
        print(f"Your Temperature in Kelvin is {kelvin}")
elif unit == "kelvin":
    if option == 1:
        cel = temp - 273
        print(f"Your Temperature in Celcius is {cel}")
    elif option == 2:
        far = ((temp - 273) *1.8) + 32
        print(f"Your Temperature in Fahrenheit is {far}")
    elif option == 3:
        print("Your Temperature is already in Kelvin")
else:
    print("Please input the correct unit 'e.g. celcius, fahrenheit or kelvin ' ")