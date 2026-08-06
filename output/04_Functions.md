# Beginner-Friendly Python Lesson: Functions

## Introduction to Functions

Functions in Python are blocks of code that perform specific tasks and can be executed when called. They help organize code, making it more readable and reusable. A function typically takes inputs (arguments), performs operations, and returns an output.

### Key Concepts:
1. **Function Definition**: The `def` keyword is used to define a new function.
2. **Parameters/Arguments**: These are the variables passed into a function.
3. **Return Statement**: Used to send back an output from a function.

## Explanation

### Defining a Function
To create a function, use the `def` keyword followed by the function name and parentheses which may include parameters. The code block within the function is indented.

python
# Define a simple function
def greet(name):
    return f"Hello, {name}!"


In this example:
- `greet` is the function name.
- `name` is a parameter that the function accepts.
- `return` sends back a string greeting with the provided name.

### Calling a Function
To execute the function, use its name followed by parentheses containing any required arguments.

python
# Call the greet function and print the result
print(greet("Alice"))  # Output: Hello, Alice!


## Examples

### Example 1: Basic Function
Create a function that adds two numbers and returns the sum.

python
def add_numbers(a, b):
    return a + b

# Call the function with arguments 5 and 3
result = add_numbers(5, 3)
print(result)  # Output: 8


### Example 2: Default Parameters
Functions can have default parameter values.

python
def greet(name="Guest"):
    return f"Hello, {name}!"

# Call the function without an argument
print(greet())  # Output: Hello, Guest!


### Example 3: Variable Number of Arguments
Use `*args` to pass a variable number of arguments.

python
def add_all(*args):
    total = 0
    for num in args:
        total += num
    return total

# Call the function with multiple arguments
print(add_all(1, 2, 3, 4))  # Output: 10


## Exercises

### Exercise 1
Create a function named `multiply_numbers` that takes two parameters and returns their product.

python
def multiply_numbers(a, b):
    return a * b


### Exercise 2
Define a function called `greet_multiple` that accepts any number of names and greets each one.

python
def greet_multiple(*names):
    for name in names:
        print(f"Hello, {name}!")

# Call the function with multiple arguments
greet_multiple("Alice", "Bob", "Charlie")


### Exercise 3
Create a function named `is_even` that checks if a number is even and returns `True` or `False`.

python
def is_even(number):
    return number % 2 == 0

# Test the function
print(is_even(4))  # True
print(is_even(7))  # False


## Quiz

1. What keyword is used to define a new function in Python?
   - `func`
   - `def` (Correct)
   - `function`

2. How do you call a function named `example` with an argument `x`?
   - `call example(x)`
   - `example x`
   - `example(x)` (Correct)

3. What is the purpose of the `return` statement in a function?
   - To print output to the console
   - To exit the function and return control to the caller (Correct)
   - To define a new variable

## Homework

1. Write a function named `calculate_area` that calculates the area of a rectangle given its length and width.

2. Create a function called `reverse_string` that takes a string as an argument and returns the reversed version of the string.

3. Define a function `find_max` that accepts any number of numbers and returns the largest one.

Feel free to ask questions or seek further clarification on functions in Python!