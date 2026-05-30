country = {'india' : '0091', 'australia' : '9999'}

#search dictionary for country code of india
print("country codes for india -")
print(country.get('india', 'not found'))

#search dictionary for country code of japan
print("country codes for japan -")
print(country.get('japan', 'not found'))