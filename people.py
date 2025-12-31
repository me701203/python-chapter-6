#people
person1 = {
    'first_name' : 'arash',
    'last_name' : 'ghaderi',
    'city' : 'tehran',
    'age' : 32
}

person2 = {
    'first_name' : 'mohamad',
    'last_name' : 'ebrahimi',
    'city' : 'rasht',
    'age' : 36
}

person3 = {
    'first_name' : 'ando',
    'last_name' : 'teymurian',
    'city' : 'london',
    'age' : 44
}

people = [person1, person2, person3]

for person in people:
    print(f"first name: {person['first_name'].title()}")
    print(f"last name : {person['last_name'].title()}")
    print(f"city : {person['city'].title()}")
    print(f"age : {person['age']}\n")

#pets

pet1 = {
    'animal': 'cat',
    'owner': 'jafar'
}

pet2 = {
    'animal': 'dog',
    'owner': 'abbas'
}

pet3 = {
    'animal': 'fish',
    'owner': 'sadegh'
}

pets = [pet1, pet2, pet3]

for pet in pets:
    print(f"{pet['owner'].title()} has a {pet['animal']}")

print("\n")
#favorite places

favorite_places = {
    'ali': 'germany',
    'zahra': 'netherland',
    'akbar': 'usa'
}

for person, fav_place in favorite_places.items():
    print(f"{person.title()}'s favorite place is {fav_place}")

print("\n")
#favorite numbers

favorite_number = {
    'mohamad': [23,27],
    'zahra': [7, 9, 11],
    'ali': [19, 21],
    'asghar': [33, 44],
    'amir': [70, 24]
}

for person , numbers in favorite_number.items():
    print(f"{person.title()}'s favorite numbers are: {numbers}")

print("\n")
#cities

cities = {
    'berlin': {
        'country': 'germany',
        'population': 10_000_000,
        'fact': "it's big"
    },
    'tehran': {
        'country': 'iran',
        'population': 12_000_000,
        'fact': "it's shitty"
    },
    'rasht': {
        'country': 'iran',
        'population': 200_000,
        'fact': "it's wet"
    }
}

for city, info in cities.items():
    print(f"{city.title()} is in {info['country'].title()}, {info['population']} is living in the city, and {info['fact']}")