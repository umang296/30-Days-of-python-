"Day 3: 30 days of python programming"

'''
    age = 19
    height = 9.5
    complex_n = 3 + 1j

    base = int(input("Enter base of the triangle: "))
    height = int(input("Enter height of the triangle: "))
    area = base * height
    print("Area of the triangle is: ", area)


a = int(input("Enter side a of triangle: "))
b = int(input("Enter side b of triangle: "))
c = int(input("Enter side c of triangle: "))
P = a + b + c
print("Perimeter of triangle: ", P)


length = int(input("Enter length of rectangle: "))
width = int(input("Enter width of rectangle: "))
area = length * width
P = 2 * (length + width)
print("Area: ",area , "\n Perimeter: ", P)



r = int(input("Enter radius of circle: "))
pi = 3.14
area = pi * r**2
circ = 2 * pi * r
print("Area:",area , "\nCircumference:",circ)


#8
# y = mx + b , y = 2x -2

m = 2
b = -2

y_intercept = (0,b)

x = -b/m
x_intercept = (x,0)

print("Slope:", m)
print("X - intercept:",x_intercept)
print("Y - intercept:",y_intercept)

import math
#9
#(2,2) , (6,10)
#(x1,y1), (x2,y2)

x1 = 2 
y1 = 2
x2 = 6
y2 = 10

m = (y2 -y1) / (x2 - x1)
d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print("Slope:",m)
print("Distance:",d)


#Find the length of 'python' and 'dragon' and make a falsy comparison statement.

a = "python"
b = "dragon"
len_py = len(a)
len_dr = len(b)

print(len_dr, len_py)

print(len_py < len_dr)



#Use and operator to check if 'on' is found in both 'python' and 'dragon'
word_1 = 'python'
word_2 = "dragon"
if 'on' in word_1 and word_2:
    print("Yes it has") 

#Find the length of the text python and convert the value to float and convert it to string
word = 'python'
length = len(word)
print("Length: ", length)
F = float(length)
print("Converted into float: ", F)
S = str(F)
print("Converted in string", S)



#Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python
num = int(input("Enter a number: "))
if num % 2 == 0 : 
    print(f"{num} is a even number.")
else:
    print("Not a even number")


#Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
num_1 = 7 // 3
print("Floor division of 7 by 3: ", num_1)
num_2 = 2.7
num_3 = int(num_2)

if num_1 == num_3:
    print("Yes they are equal")    
    


#Check if type of '10' is equal to type of 10
num_1 = "10"
num_2 = 10

result = num_1 == num_2
print(result)

#Check if int('9.8') is equal to 10

num_1 = int(float("9.8"))
num_2 = 10

result = num_1 == num_2
print(result)


#Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hrs = int(input("Enter working hours of the employee: "))
Rate_per_hr = int(input("Enter rate per hour of the employee: "))

pay = hrs*Rate_per_hr

print("Pay of the employee is ", pay)

#Write a script that prompts the user to enter number of years. 
# Calculate the number of seconds a person can live. Assume a person can live hundred years
num_yrs = int(input("Enter number of yrs: "))
num_of_sec = num_yrs * 24 * 365 *  60 * 60

print("You have lived for ", num_of_sec)



# Write a Python script that displays the following table
#1 1 1 1 1
#2 1 2 4 8
#3 1 3 9 27
#4 1 4 16 64
#5 1 5 25 125

for i in range (1,6):
    print(i , 1, i , i**2 , i**4)


for i in range(1,5):
    for j in range(1,5):
       print(i*j , end = " ")
    print("#")    
'''
'''
1  1  2  3  5
2  2  3  5  8
3  3  5  8  13
4  5  8  13 21
5  8  13 21 34

'''
for i in range(1,6):
    for j in range(1,6):
        print(i +j , end =" ")
    print()