# Lesson 06: Introduction to Object-Oriented Programming (OOP) in Python

## Overview
Object-Oriented Programming (OOP) is a programming paradigm that uses objects and classes to design applications. In Python, OOP helps us model real-world problems by using the concept of "objects" which are instances of "classes". This lesson introduces you to the fundamental concepts of OOP in Python.

## Key Concepts
1. **Class**: A blueprint for creating objects.
2. **Object**: An instance of a class.
3. **Attributes**: Variables that hold data within an object.
4. **Methods**: Functions defined inside a class that describe the behaviors of an object.

### Explanation

#### Class and Object
A class is like a template from which objects are created. An object is an instance of a class, containing both data (attributes) and code (methods).

python
# Define a simple class named Car
class Car:
    def __init__(self, make, model):
        self.make = make  # Attribute to store the make of the car
        self.model = model  # Attribute to store the model of the car

    def display_info(self):  # Method to display information about the car
        print(f"This car is a {self.make} {self.model}")

# Create an object of class Car
my_car = Car("Toyota", "Corolla")
my_car.display_info()  # Output: This car is a Toyota Corolla


#### Attributes
Attributes are variables that hold data. They describe the state of an object.

python
# Continue from previous example, adding more attributes
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"This car is a {self.year} {self.make} {self.model}")

# Create an object with additional attributes
my_car = Car("Toyota", "Corolla", 2021)
my_car.display_info()  # Output: This car is a 2021 Toyota Corolla


#### Methods
Methods are functions defined within a class. They define the behaviors of the objects.

python
# Add a method to start the car
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"This car is a {self.year} {self.make} {self.model}")

    def start_engine(self):
        print("Engine started")

# Use the new method
my_car.start_engine()  # Output: Engine started


## Exercises
1. **Exercise 1**: Create a class named `Book` with attributes `title`, `author`, and `year`. Add a method `display_info()` to display the book's details.

python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print(f"This book is '{self.title}' by {self.author}, published in {self.year}")

# Create an object of class Book
my_book = Book("1984", "George Orwell", 1949)
my_book.display_info()  # Output: This book is '1984' by George Orwell, published in 1949


2. **Exercise 2**: Add a method `update_year()` to the `Book` class that allows updating the year of publication.

python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print(f"This book is '{self.title}' by {self.author}, published in {self.year}")

    def update_year(self, new_year):
        self.year = new_year

# Update the year of publication
my_book.update_year(1950)
my_book.display_info()  # Output: This book is '1984' by George Orwell, published in 1950


## Quiz
1. **Question**: What is a class in OOP?
    - A) A variable that holds data.
    - B) A function defined within a class.
    - C) A blueprint for creating objects.
    - D) An instance of a class.

2. **Question**: Which of the following is an attribute of a class?
    - A) A method.
    - B) A variable that holds data.
    - C) A function.
    - D) A class itself.

3. **Question**: What is the purpose of `__init__` in a class?
    - A) To update the attributes of an object.
    - B) To display information about the object.
    - C) To initialize the attributes of a new object.
    - D) To define a method within the class.

## Homework
1. **Homework 1**: Create a class named `Animal` with attributes `name`, `species`, and `age`. Add methods `eat()` and `sleep()`. The `eat()` method should print "This animal is eating", and the `sleep()` method should print "This animal is sleeping".

2. **Homework 2**: Add an attribute `color` to the `Animal` class and a method `update_color(new_color)` that updates the color of the animal.

python
# Create the Animal class with added attributes and methods

class Animal:
    def __init__(self, name, species, age, color):
        self.name = name
        self.species = species
        self.age = age
        self.color = color

    def eat(self):
        print("This animal is eating")

    def sleep(self):
        print("This animal is sleeping")
        
    def update_color(self, new_color):
        self.color = new_color
        
# Create an object of class Animal and test the methods and attributes
my_animal = Animal("Leo", "Lion", 5, "Golden")
print(f"My animal's color is {my_animal.color}")
my_animal.eat()
my_animal.sleep()

# Update the color of the animal
my_animal.update_color("White")
print(f"My animal's new color is {my_animal.color}")


This lesson covers the basics of Object-Oriented Programming in Python, including classes, objects, attributes, and methods. By completing the exercises, quiz, and homework, you will gain a solid understanding of these fundamental concepts.

## Solutions
### Quiz Solutions
1. **Question**: What is a class in OOP?
    - C) A blueprint for creating objects.

2. **Question**: Which of the following is an attribute of a class?
    - B) A variable that holds data.

3. **Question**: What is the purpose of `__init__` in a class?
    - C) To initialize the attributes of a new object.

### Homework Solutions
python
# Solution for Homework 1: Animal Class with eat() and sleep()
class Animal:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def eat(self):
        print("This animal is eating")

    def sleep(self):
        print("This animal is sleeping")

# Create an object and test the methods
my_animal = Animal("Buddy", "Dog", 3)
my_animal.eat()
my_animal.sleep()

# Solution for Homework 2: Add color attribute and update_color() method
class Animal:
    def __init__(self, name, species, age, color):
        self.name = name
        self.species = species
        self.age = age
        self.color = color

    def eat(self):
        print("This animal is eating")

    def sleep(self):
        print("This animal is sleeping")
        
    def update_color(self, new_color):
        self.color = new_color
        
# Create an object and test the methods
my_animal = Animal("Whiskers", "Cat", 2, "Black")
print(f"My animal's color is {my_animal.color}")
my_animal.update_color("Gray")
print(f"My animal's new color is {my_animal.color}")


This lesson should provide you with a good understanding of how to start using Object-Oriented Programming in Python.