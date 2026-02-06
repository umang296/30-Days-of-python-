# Weight converter
weight = int(input('Enter you weight in lbs or kg: '))
unit = input('(L)bs or (K)g: ')

if unit.upper() == 'L':
    converted = weight * 0.45
    print(f'Your weight is {converted} kg')

elif unit.upper() == 'K':
    converted = weight / 0.45
    print(f"Your weight is {converted} lbs")

else:
    print("Invalid ! unit , Please enter L or K ")
