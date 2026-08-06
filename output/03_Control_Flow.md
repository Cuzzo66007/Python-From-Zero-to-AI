# Lesson: Introduction to Control Flow in Python

## Explanation

Control flow in programming refers to the order in which instructions are executed. It's a fundamental concept that allows us to make decisions and repeat tasks based on certain conditions.

### 1. Conditional Statements

Conditional statements allow us to execute code only if a certain condition is met.

#### `if` Statement

The basic `if` statement checks whether an expression is true or false. If the condition is true, the indented block of code will run.

python
# Example:
x = 10
if x > 5:
    print("x is greater than 5")


#### `else` Statement

The `else` statement allows us to execute a different block of code if the condition in the `if` statement is false.

python
# Example:
x = 3
if x > 5:
    print("x is greater than 5")
else:
    print("x is not greater than 5")


#### `elif` Statement

The `elif` (short for "else if") statement lets us check multiple conditions in sequence.

python
# Example:
grade = 85
if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
else:
    print("Grade: C or below")


### 2. Loops

Loops allow us to repeat a block of code multiple times.

#### `for` Loop

The `for` loop is used for iterating over a sequence (such as a list, tuple, dictionary, set, or string).

python
# Example:
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


#### `while` Loop

The `while` loop executes as long as the specified condition is true.

python
# Example:
count = 0
while count < 5:
    print(count)
    count += 1


## Exercises

### Exercise 1: Conditional Statements

Write a program that takes an integer input from the user and prints whether it's positive, negative, or zero.

### Exercise 2: Loops

Write a program that uses a `for` loop to calculate the sum of all even numbers between 1 and 100.

## Quiz

1. What is the purpose of the `if` statement in Python?
   - A) To define a function
   - B) To start a loop
   - C) To check a condition
   - D) To print output

2. Which keyword is used to exit a loop prematurely?
   - A) break
   - B) continue
   - C) return
   - D) stop

3. How do you use an `elif` statement in Python?
   - A) After `if`
   - B) Before `else`
   - C) Between two `if` statements
   - D) At the end of a block

## Homework

1. Write a program that prints all prime numbers between 1 and 20.

2. Create a simple calculator that takes two numbers and an operator (+, -, *, /) as input from the user and performs the corresponding operation.