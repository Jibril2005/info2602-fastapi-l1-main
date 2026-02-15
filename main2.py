# Variables Assignment & Operators

x = 10
print(x)

x = 23
print(x)

y = None
print(y)

y = 2
z = (x + y)/x + (78%3)
print(z)

# Primitive Types and Strings

name = "bobby"
nameType = type(name) 
print(nameType)

age = 12
ageType = type(age)
print(ageType)

height = 6.5
heightType = type(height)
print(heightType)

hasDate = False
hasDateType = type(hasDate)
print(hasDateType)

comp = 7j
compType = type(comp)
print(compType)

message = f'Hi my name is {name} I am {age} years old'
print(message)

intHeight = int(height)
strHeight = str(height)
floatHeight = float(intHeight)

# Input Output

name = input("Enter name: ")
print(name)

# Comparison

if 3 > 5:
    print("more")
else:
    print("less")

if 3 > 5: print ("more")
else: print ("less")

mark = input("Enter mark: ")
mark = int(mark)
if mark > 70:
    print("A")
elif mark > 60:
    print("B")
elif mark > 50:
    print("C")
else:
    print("F")

# Iteration

i = 1
while i < 10:
    print(i)
    i+=1
else:
    print("This is run when the loop condition is no longer met")

list = ["bob", "sally", "john"]
for j in list:
    print(j)

for i in range(0, 10, 2):
    print(i)

# Functions

def add(a, b):
    return a + b

def print_person(name, age, height):
    print(name, age, height)

print_person(age = 12, name = 'bob', height = 5)

def say_hello(fname, lname = 'Smith'):
    print('Hello ' + fname + ' ' + lname)

say_hello('John')

say_hello('Bill', 'Young')

def multi_return_func(a, b):
    return a + b, a - b, a * b, a / b

num_sum, num_diff, num_mult, num_div = multi_return_func(10, 5)
print(num_sum, num_diff, num_mult, num_div)

# Lists

list = ['item1', 'item2', 'item3']
list2 = [12, 33, 45, 58, 23]

print(list)

print(list2[-1])

print(list2[2:4])

print(len(list2))

list.append('item4')

item4 = list.pop()

list3 = list2.copy()

num = [1, 2, 3, 4]

doubled = [n*2 for n in num]
print(doubled)

odd = [n for n in num if n%2 == 1]
print(odd)

[first, second, *rest] = num
print(first)
print(second)
print(rest)

num2 = [5, 6]
num3 = num + num2
print(num3)

num4 = num2.copy()

# Tuples

this_tuple = ("apple", "banana", "cherry", "apple", "cherry")
print(this_tuple)
print(this_tuple[0])

# Sets

data = [20, 3, 20, 42, 2, 3, 10, 32, 2]

my_set = {0, 1}

for num in data:
    my_set.add(num)

print(my_set)
num_unique = len(my_set)

# Dictionaries

my_dict = {
    "name": "bob",
    "age": 34
}

print(my_dict)

print(my_dict['age'])

my_dict['height'] = 7

for key in my_dict:
    print(key)

for key in my_dict:
    print(my_dict[key])

if 'weight' in my_dict:
    print(my_dict['weight'])
else:
    print('no weight property!')

# Classes

class Person:
    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

    def say_hello(self):
        print("Hello! I'm a person, my name is " + self.name)

class Student(Person):
    def __init__(self, stid, name, height, weight):
        super().__init__(name, height, weight)
        self.stid = stid
        
    def say_hello(self):
        print("Hello! I'm a student, my name is " + self.name)

bob = Person('bob', 12, 34)

sally = Student(123, 'sally', 7, 34)

bob.say_hello()

sally.say_hello()

print(bob.name)
print(sally.name)