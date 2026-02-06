'''
Docstring for 30_Days_of_Python.Day_5

# Declare empty list
lst = []

#2 Declare a list with more than 5 items
lst = ['Apple','Mango','Banana','Grapes','Orange', 'Watermelon']

# Find the length of your list
leng = len(lst)
print(leng)

# Get the first item, the middle item and the last item of the list
first_item = lst[0]
middle_item = lst[len(lst)//2]
last_item = lst[-1]

print(first_item,middle_item,last_item)

# Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_types = ['Umang',19, 180,'unmarried', 'Ktm' ]
'''



#Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
'''
it_companies = ['Facebook' , 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle' ,' Amazon']

print(it_companies)

print(len(it_companies))

fst = it_companies[0]
midd = it_companies[len(it_companies)//2]
last = it_companies[-1]

print(fst,midd,last)

it_companies[1] = 'Temu'
print(it_companies)

it_companies.append("Tesla")
print(it_companies)

it_companies.insert(3,'Firefox')
print(it_companies)

it_companies[1] = it_companies[1].upper()
print(it_companies)

with_str = "#; ".join(it_companies)
print(with_str)

exits = "Apple" in it_companies
print(exits) 



it_companies.sort()
print(it_companies)

it_companies.sort(reverse = True)
print(it_companies)

print(it_companies[3:])

it_companies.reverse()
print(it_companies)

print(it_companies[0:-3])


it_companies = ['Facebook' , 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle' ,' Amazon']
print(len(it_companies))
mid = len(it_companies) // 2
print(mid)
middle_companies = it_companies[mid - 1 : mid + 2]
print(middle_companies)

it_companies.remove('Facebook')
print(it_companies)

it_companies.pop(len(it_companies)//2)
print(it_companies)

del it_companies[-1]
print(it_companies)

it_companies.clear()
print(it_companies)

del it_companies


front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

both_together = front_end + back_end
print(both_together)


full_stack = both_together.copy()
full_stack.insert(5 , 'Python')
full_stack.insert(6, 'SQL')

print(full_stack)

'''

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

'''ages.sort()
print(ages)

ages.sort(reverse = True)
print(ages)

ages.append(19)
ages.append(26)
print(ages)

ages.sort()
mid_1= ages[len(ages)//2-1]
mid_2 = ages[len(ages)//2]

median_age = (mid_1 +  mid_2) / 2
print(median_age)

print(len(ages))
avg = sum(ages) / len(ages)
print(avg)

age_range = max(ages) - min(ages)
print(age_range)

minimum = min(ages)
maximum = max(ages)

diff_min = abs(minimum - avg)
diff_max = abs(maximum - avg)

print("Distance from min to average:", diff_min)
print("Distance from max to average:", diff_max)
'''

countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
]

print(len(countries))
print(countries[len(countries)//2-1])
print(countries[len(countries)//2])

lst = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
first, second , third, * scandic = lst
print(first,second,third,scandic) 