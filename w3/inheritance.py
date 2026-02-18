#Any class can be a parent class, so the syntax is the same as creating any other class:
#Create a class named Person, with firstname and lastname properties, and a printname method:
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)


#Use the Person class to create an object, and then execute the printname method:
x = Person("John", "Doe")
x.printname()


#Create a class named Student, which will inherit the properties and methods from the Person class:
class Student(Person):
  pass


#Use the Student class to create an object, and then execute the printname method:
x = Student("Mike", "Olsen")
x.printname()


#Add the __init__() function to the Student class:
class Student(Person):
  def __init__(self, fname, lname):
    return 123
#When you add the __init__() function, the child class will no longer inherit the parent's __init__() function.


#To keep the inheritance of the parent's __init__() function, add a call to the parent's __init__() function:
class Student(Person):
  def __init__(self, fname, lname):
    Person.__init__(self, fname, lname)


#By using the super() function, you do not have to use the name of the parent element, it will automatically inherit the methods and properties from its parent.
class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)


#Add a year parameter, and pass the correct year when creating objects:
class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

x = Student("Mike", "Olsen", 2019)

