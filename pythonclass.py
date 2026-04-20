names = ["Alice", "Bob", "Charlie"];

names.append("David");  # This will add "David" to the list
names.append("Eve");    # This will add "Eve" to the list
names.insert(2, "Frank");  # This will insert "Frank" at index 2
names.remove("Bob")  # This will remove "Bob" from the list
names.pop()
print(names)
print(len(names))




name = input("Enter your full name: ")
yob = int(input("Enter your year of birth: "))
current_year = 2026
age = current_year - yob

if age >= 0:
    if age <= 1:
        print(f"{name} is a {age}-year-old infant.")
    elif age <= 4:
        print(f"{name} is a {age}-year-old toddler.")
    elif age <= 12:
        print(f"{name} is a {age}-year-old child.")
    elif age <= 19:
        print(f"{name} is a {age}-year-old teenager.")
    elif age <= 35:
        print(f"{name} is a {age}-year-old youth.")
    elif age <= 55:
        print(f"{name} is a {age}-year-old senior.")
    else:
        print(f"{name} is a {age}-year-old elderly person.")
else:
    print(f"{yob} is an invalid year of birth. Please enter a valid year.")

