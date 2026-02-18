#Create a class named Person, with a property named age:
class person:
    age = 25

#Create an object named p1, and print the value of age:
p1 = person()
print(p1.age)

#Delete the p1 object:
del p1
print(p1)

#Create three objects from the person class:
p1 = person()
p2 = person()
p3 = person()

print(p1.x)
print(p2.x)
print(p3.x)


#__init__ method

#Create a class named Person, use the __init__() method to assign values for name and age:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Adiyat", 17)

print(p1.name)
print(p1.age)

#Set a default value for the age parameter:
class Person:
  def __init__(self, name, age=17):
    self.name = name
    self.age = age

p1 = Person("Adiyat")
p2 = Person("Alikhan", 18)

print(p1.name, p1.age)
print(p2.name, p2.age)

#Create a Person class with multiple parameters:
class Person:
  def __init__(self, name, age, city, country):
    self.name = name
    self.age = age
    self.city = city
    self.country = country

p1 = Person("Adiyat", 17, "Almaty", "Kazakhstan")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)


#class variables
#Properties are variables that belong to a class. They store data for each object created from the class.

#Create a class with properties:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Adiyat", 17)

print(p1.name)
print(p1.age)

#Access the properties of an object:
class Game:
  def __init__(self, name, year):
    self.name = name
    self.year = year

game1 =  Game("CS:GO", 2012)

print(game1.name)
print(game1.year)

#Change the age property:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Adiyat", 17)
print(p1.age)

p1.age = 18
print(p1.age)

#Delete the age property:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Adiyat", 17)

del p1.age

print(p1.name) # This works
# print(p1.age) -> This would cause an error

#Class property vs instance property:
class Person:
  species = "Human" # Class property

  def __init__(self, name):
    self.name = name # Instance property

p1 = Person("Adiyat")
p2 = Person("Sanzhar")

print(p1.name)
print(p2.name)
print(p1.species)
print(p2.species)

#Add a new property to an object:
class Person:
  def __init__(self, name):
    self.name = name

p1 = Person("Sanzhar")

p1.age = 17
p1.city = "Almaty"

print(p1.name)
print(p1.age)
print(p1.city)


#class methods

#Create a method in a class:
class Person:
  def __init__(self, name):
    self.name = name

  def greet(self):
    print("Hello, my name is " + self.name)

p1 = Person("Adiyat")
p1.greet()

#Create a method with parameters:
class Calculator:
  def add(self, a, b):
    return a + b

  def multiply(self, a, b):
    return a * b

calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))

#A method that accesses object properties:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def get_info(self):
    return f"{self.name} is {self.age} years old"

p1 = Person("Adiyat", 17)
print(p1.get_info())

#A method that changes a property value:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def celebrate_birthday(self):
    self.age += 1
    print(f"Happy birthday! You are now {self.age}")

p1 = Person("Sanzhar", 18)
p1.celebrate_birthday()
p1.celebrate_birthday()

#With the __str__() method:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

p1 = Person("Sanzhar", 17)
print(p1)

#Create multiple methods in a class:
class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs = []

  def add_song(self, song):
    self.songs.append(song)
    print(f"Added: {song}")

  def remove_song(self, song):
    if song in self.songs:
      self.songs.remove(song)
      print(f"Removed: {song}")

  def show_songs(self):
    print(f"Playlist '{self.name}':")
    for song in self.songs:
      print(f"- {song}")

my_playlist = Playlist("Favorites")
my_playlist.add_song("Something")
my_playlist.add_song("While My Guitar Gently Weeps")
my_playlist.show_songs()

#Delete a method from a class:
class Person:
  def __init__(self, name):
    self.name = name

  def greet(self):
    print("Hello!")

p1 = Person("Adiyat")

del Person.greet

p1.greet() # This will cause an error
