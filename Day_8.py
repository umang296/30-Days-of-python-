dog = {}
dog = {'name':'funchuu' , 'color' : 'white' , 'breed' : 'chiwawa', 'age' : 4}

student = {'first_name' : 'Peski', 'last_name' : 'Maharjan' , 'gender' : 'Male' , 'age' : 19 , 'marital_status' : False , 
           'skills' : ['python' ,'HTML', 'CSS' , 'Js' ], 'country' : 'Nepal' , 'city' : 'Ktm' , 'address' : 'Harisiddhi'}

print(len(student))

check_datatype = student['skills']
print(type(check_datatype))

student['skills'].append('C++')
student['skills'].append('Editing')
print(student['skills'])

key = student.keys()
print("List of keyes as list" , key)

values = student.values()
print("List of values as list" , values)

print(student.items())

student.pop('skills')
print(student)

del student
