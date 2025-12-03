fav_languages = {
    "arun": "python",
    "diya": "javascript",
    "ravi": "c++",
    "meena": "java"
}

for name, language in fav_languages.items():
    print(f"{name.title()} loves {language.title()}.")

for name in fav_languages.keys():
    print(name.title())

for name in fav_languages:
    print(name.title())

for name in sorted(fav_languages.keys()):
    print(f"{name.title()}, thank you for participating.")

for language in set(fav_languages.values()):
    print(language.title())

alien_0 = {
    "color": "green",
    "points": 5,
    "x_position": 0,
    "y_position": 25
}

for key, value in alien_0.items():
    print(f"{key} : {value}")

#glossary2
glossary = {
    'string': 'A series of characters.',
    'comment': 'A note in a program that the Python interpreter ignores.',
    'list': 'A collection of items in a particular order.',
    'loop': 'Work through a collection of items, one at a time.',
    'dictionary': "A collection of key-value pairs.",
    'key': 'The first item in a key-value pair in a dictionary.',
    'value': 'An item associated with a key in a dictionary.',
    'conditional test': 'A comparison between two values.',
    'float': 'A numerical value with a decimal component.',
    'boolean expression': 'An expression that evaluates to True or False.',
    }

for key,value in glossary.items():
    print(f"{key.title()}: {value}")

#rivers
rivers = {
    'nile': 'egypt',
    'mississippi': 'united states',
    'fraser': 'canada',
    'kuskokwim': 'alaska',
    'yangtze': 'china',
    }
for river,country in rivers.items():
    print(f"{river} flows through {country}")
for river in rivers.keys():
    print(f"{river.title()}")
for country in rivers.values():
    print(f"{country.title()}")

#polling
fav_languages = {
    "arun": "python",
    "diya": "javascript",
    "ravi": "c++",
    "meena": "java"
}
for name,language in fav_languages.items():
    print(f"{name}'s favourite language is {language}")
names=["arun","diya","ravi","meena","fahi","minni"]
for nam in names:
    if nam in fav_languages.keys():
        print(f"{nam} thank you for responding")
    else:
        print(f"{nam} to take the poll")
