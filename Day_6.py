'''
Docstring for 30_Days_of_Python.Day_6
'''

tple = ()
brother = ('Sujal','Khusal','Pratham')
sisters = ('Simran','Angle')
siblings = brother + sisters
print(siblings)

print("Number of siblings: ",len(siblings))

father = ('Sabindra')
mother = ('Ramana')

family_members = siblings +(father,mother)
print("Family members: ", family_members)

*siblings,father,mother  = family_members
print("Siblings: ", siblings)
print("Father: ", father)
print("Mother: ", mother)

fruits = ('Apple','Mango','Banana')
vegitables = ('Potato', 'Courgets','Bok choi')
animal_products = ('Chiken','Lamb','Beef')

food_stuff_tp = fruits + vegitables + animal_products
print(food_stuff_tp)

food_stuff_lt = list(food_stuff_tp)

print("Length of list",len(food_stuff_lt))

# (if even )print(food_stuff_lt[len(food_stuff_lt)//2-1 : len(food_stuff_lt) // 2+1])

print(food_stuff_lt[len(food_stuff_lt)//2])

print(food_stuff_lt[:3])
print(food_stuff_lt[-3:])

del food_stuff_tp

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)