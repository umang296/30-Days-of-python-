'''
Docstring for 30_Days_of_Python.Day_9
'''

'''
age = int(input('Enter you age: '))
if age >= 18:
    print('You are old enough to drive.')
else:
    print('Wait for the missing amount of years')


my_age =  20
your_age = int(input('Enter you age: '))

diff = abs(my_age - your_age)

if my_age > your_age:
    if diff == 1:
        print(f"I am {diff} year older than you")

    else:
        print(f"I am {diff} years older than you")

elif your_age > my_age:
    if diff == 1:
        print(f"You are {diff} year older than me")

    else:
        print(f"You are {diff} years older than me")


else:
    print("We are both of same age")



num_1 = int(input('Enter a number a:'))
num_2 = int(input('Enter a number b:'))

if num_1 > num_2:
    print(f"{num_1} is greater than {num_2}")

elif num_1 < num_2:
    print(f'{num_1} is lesser than {num_2}')

else:
    print(f'{num_1} is equal to {num_2}')

grade = int(input('Enter your grade: '))

if grade >= 90:
    print("You got A")
elif grade >= 80 and grade <= 89:
    print('You got B')
elif grade >= 70 and grade <= 79:
    print('You got C')
elif grade >= 60 and grade <= 69:
    print('You got D')
else:
    print('You got F')

   

season = ['January', 'February','March','April', 'May', 'June', 'July', 'August', 'September', 'October', 'Novemver', 'December']

user_int = input('Enter a month: ')

if user_int == season[0] or user_int == season[1] or user_int == season[-1]:
    print('It is winter ')

elif user_int == season[2] or user_int == season[3] or user_int == season[4]:
    print('It is Spring')

elif user_int == season[5] or user_int == season[6] or user_int == season[7]:
    print('It is Summer')

elif user_int == season[8] or user_int == season[9] or user_int == season[10]:
     print('It is Autum')

else: 
    print('Invalid month')


fruits = ['banana', 'orange', 'mango', 'lemon']
user_input = input("Enter a fruit: ").lower()
if user_input in fruits:
    print('That fruit already exist in the list')
else:
    fruits.append(user_input)
    print("Modified list: ", fruits) 
    '''

person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }

skills = person['skills']

if 'skills' in person:
    skills = person['skills']
    print(skills[len(skills)// 2])

    if 'Python' in skills:
        print('Result: ', skills)


if set(skills) == {'JavaScript', 'React'}:
    print('He is a front end developer')

is_married = person['is_married']
country = person['country']

if is_married == True and country == 'Finland':
    print('Asabeneh Yetayeh lives in Finland. He is married.') 
