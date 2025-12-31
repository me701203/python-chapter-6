person = {
    'first_name' : 'arash',
    'last_name' : 'ghaderi',
    'city' : 'tehran',
    'age' : '32'
}

print(person['first_name'].title())
print(person['last_name'].title())
print(person['city'].title())
print(person['age'])

#favorite numbers

favorite_number = {
    'mohamad': 23,
    'zahra': 7,
    'ali': 19,
    'asghar': 33,
    'amir': 70
}

print(f"Mohammad's favorite number is {favorite_number['mohamad']}")
print(f"Zahra's favorite number is {favorite_number['zahra']}")
print(f"Ali's favorite number is {favorite_number['ali']}")
print(f"Asghar's favorite number is {favorite_number['asghar']}")
print(f"Amir's favorite number is {favorite_number['amir']}")

#glossary

glossary = {
    'for':'for repeating work',
    'in':'existence of something in a list',
    'not in':'not being there',
    'range':'to stop writing numbers like idiots',
    'print':'to show you'
}

print(f"For: \n\t{glossary['for'].title()}")
print(f"In: \n\t{glossary['in'].title()}")
print(f"Not In: \n\t{glossary['not in'].title()}")
print(f"Range: \n\t{glossary['range'].title()}")
print(f"Print: \n\t{glossary['print'].title()}\n")

#glossary2

glossary2 = {
    'for':'for repeating work',
    'in':'existence of something in a list',
    'not in':'not being there',
    'range':'to stop writing numbers like idiots',
    'print':'to show you',
    'dict':'to save data smarter',
    'list':'to make a list'
}

for word, meaning in glossary2.items():
    print(f"\t{word.title()} : \n\t{meaning}")

#rivers

rivers = {
    'nile':'egypt',
    'karun':'iran',
    'rine':'germany'
}

for river, country in rivers.items():
    print(f"{river.title()} runs through {country.title()}")

for river in rivers:
    print(river)

for country in rivers.values():
    print(country.title())