print("hello world")

# taking inputs
name = input("Enter name: ")
print("Hello, " + name)
print(f"Hello, {name}") # input user to put their name directly

# if-else
n = int(input("enter name: "))

if n > 0:
    print("n is positive")
elif n < 0:
    print("n is negative")
else:
    print("n is zero")

# sequences in python
name1 = "Harry"

print(name1[0])  # H
print(name1[1])  # a

names1 = ["Harry", "Ron", "Sam"]
print(names1[0]) # Harry

# list, set, tuple, dictionary (data structures in python)

# list -- sequence of mutable value
# set -- sequence of unique value
# tuple -- sequence of immutable value
# dict -- collection of key-value pair

# list
names2 = ["Harry", "Ron", "Sam"]
names2.append("Ethan")
names2.sort()

print(names2)

# set
s = set()
s.add(1)
s.add(2)
s.add(3)
s.add(4)
s.add(3)    # prints {1, 2, 3}

s.remove(2) # {1, 2, 3}
print(s)

# loops in python
for i in range(6):
    print(i)    # 0 1 2 3 4 5 

for name in names1:
    print(name) # Harry, Ron, Sam

name3 = "Harry"
for character in name3:
    print(character)    # H a r r y

# dictionary in python
houses = {"Harry": "Singh", "Don" : "Toliver"}
print(houses["Harry"])  # Singh
print(houses["Don"])

houses["Sam"] = "Singh" # added new key
print(houses["Sam"])    # Singh

