people = [
    {"name" : "sam", "age" : "25"},
    {"name" : "ron", "age": "30"},
    {"name" : "alex", "age": "34"}
]
# method 1
# def f(person):
#     return person['name']
# people.sort(key = f)

# method 2

people.sort(key = lambda person: person["name"])
print(people)