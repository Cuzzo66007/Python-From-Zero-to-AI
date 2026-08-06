# Lesson: 02_Python_Basics

## Introduction

Welcome to the second lesson of our Python programming course! In this lesson, we'll cover some fundamental concepts and operations in Python. We'll learn about variables, data types, basic operators, control flow (if-else statements), loops, and functions.

## Variables and Data Types

### Variables
A variable is a reserved memory location to store values. In Python, you don't need to declare the type of a variable explicitly; it's inferred at runtime.

**Example:**
python
# Variable assignment
x = 5
y = "Hello"
z = True


**Exercise 1:** Create variables for your name, age, and favorite color. Print out each variable.

### Data Types
Python has several built-in data types including integers (`int`), floating-point numbers (`float`), strings (`str`), booleans (`bool`), lists (`list`), tuples (`tuple`), dictionaries (`dict`), and sets (`set`).

**Example:**
python
# Different data types
num = 10       # int
pi = 3.14      # float
name = "Alice" # str
is_student = True # bool


## Basic Operators

Python supports arithmetic, comparison, logical, and assignment operators.

### Arithmetic Operators
- `+` addition
- `-` subtraction
- `*` multiplication
- `/` division
- `%` modulus
- `**` exponentiation
- `//` floor division

**Example:**
python
a = 10
b = 3
sum_result = a + b    # 13
diff_result = a - b   # 7
mul_result = a * b    # 30
div_result = a / b    # 3.333...
mod_result = a % b    # 1
exp_result = a ** b   # 1000
floor_div_result = a // b  # 3


### Comparison Operators
- `==` equal to
- `!=` not equal to
- `>` greater than
- `<` less than
- `>=` greater than or equal to
- `<=` less than or equal to

**Example:**
python
x = 5
y = 10
print(x == y)  # False
print(x < y)   # True


## Control Flow

### If-Else Statements
Conditional execution of code depends on the truth value of a condition.

**Example:**
python
age = 20
if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult.")


**Exercise 2:** Write an if-else statement that checks if a number is even or odd. Print out the appropriate message.

### Loops

#### For Loop
Executes a block of code a fixed number of times, based on a sequence (like a list, tuple, range).

**Example:**
python
# Using for loop with range
for i in range(5):  # prints numbers from 0 to 4
    print(i)


#### While Loop
Executes as long as a condition is true.

**Example:**
python
count = 0
while count < 5:
    print(count)
    count += 1


## Functions

A function is a block of organized, reusable code that is used to perform a single action. To create a function in Python, you use the `def` keyword.

**Example:**
python
def greet(name):
    return "Hello, " + name + "!"

print(greet("Alice"))  # Hello, Alice!


**Exercise 3:** Define a function that calculates the area of a rectangle. The function should take length and width as arguments and return the area.

## Quiz

1. What is the difference between `==` and `is` in Python?
2. Explain how to create a list in Python.
3. Write a while loop that prints numbers from 10 to 1.

**Answers:**
1. The `==` operator checks for equality of values, while the `is` operator checks if two variables point to the same object in memory.
2. You can create a list using square brackets `[]`, e.g., `my_list = [1, 2, 3]`.
3. python
   num = 10
   while num > 0:
       print(num)
       num -= 1
   

## Homework

Complete the following tasks:

1. Write a Python script that prints out all prime numbers between 1 and 100.
2. Create a dictionary representing a book with keys like 'title', 'author', and 'year'. Print out each key-value pair.
3. Define a function that takes two lists as arguments and returns a new list containing the intersection of both lists (common elements).

Happy coding!


This lesson provides a comprehensive introduction to basic Python concepts, making it suitable for beginners. The exercises and homework tasks will help solidify understanding and provide practical experience.