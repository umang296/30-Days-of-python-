'''
Docstring for 30_Days_of_Python.Day_7
'''

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
print(len(it_companies))

it_companies.add('Twitter')
print(it_companies)

it_companies.update(['Samsung','Xaomia','Huawie'])
print(it_companies)

it_companies.remove('Apple')
print(it_companies)


it_companies.discard('Samsung') # if element is not there it wont show any error 
(it_companies)


A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
print(A.union(B))
#A.update(B)
print(A.intersection(B))
print(A.issubset(B))

print(A.union(B))
print(B.union(A))

print(A.symmetric_difference(B))

del A
del B

age = [22, 19, 24, 25, 26, 24, 25, 24]
st = set(age)
print(st)

print("List: ",len(age))
print("Set: ",len(st))

# string - Sequence of characters used in programming to store text
# List - Collection of datatypes like string,integer,float, etc in a ordered and mutable way. & Allows duplicate data
# Tuple - Collection of datatypes which are ordered and imutable , allows duplicate data
# Sets - Collection of datatypes which are unordered and mutable , Doesnot allow duplication of data.

sentence = 'I am a teacher and I love to inspire and teach people.'
words = sentence.split()

clean_words = [word.lower().strip('.') for word in words]

st = set(clean_words)
print(len(st))

