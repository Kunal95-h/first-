print("Welcome to the Interactive personal data collector")

name =input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in meters: "))
favNumber = int(input("Enter your favorite number: "))

print("thank you! Here is the information we collected:")

print(f"Name: {name} (type: {type(name)}),Memory address: {id(name)}")
print(f"Age: {age} (type: {type(age)}),Memory address: {id(age)}")
print(f"Height: {height} (type: {type(height)}),Memory address: {id(height)}")
print(f"Favorite Number: {favNumber} (type: {type(favNumber)}),Memory address: {id(favNumber)}")

currentYear = 2024
print(currentYear - age)



