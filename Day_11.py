'''
def add_two_numbers(num1,num2):
    sum = num1 + num2
    return sum

print(add_two_numbers(2,6))

def area_of_circle(r):
    
    area = 3.14 * r* r
    return area

print(area_of_circle(5)) 

def convert_celsius_to_fahrenheit(C):
    F = (C * 9/5) + 32
    return F

print(convert_celsius_to_fahrenheit(50))


def check_season(month):
    m = month.strip().lower()
    if m in ['januray', 'february', 'december']:
        return "Winter"
    
    if m in ['september', 'october', 'november']:
        return "Autumn"
    
    if m in  ['march', 'april', 'may']:
        return "Spring"
    
    if m in ['june', 'july', 'august']:
        return "Autumn"
    
    else:
        return "Invalid month name. Please enter a valid one"


print(check_season('july'))

def calculate_slope(x2,x1,y2,y1):

    if x2 == x1:
        return "Slope is undefined (vertical line)"
    m = (y2 -y1) / (x2 - x1)
    return m

print(calculate_slope(8,8,6,3))
'''

def print_list(lst):
    for item in lst:
        print(item)

print_list([10,"umang", 45, "Peski"])