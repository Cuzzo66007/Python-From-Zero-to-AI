# Lesson 05: Data Structures in Python

Welcome to the fifth lesson of your Python journey! In this lesson, we will explore one of the most essential topics in programming - **Data Structures**. Data structures allow you to store and organize data efficiently so that it can be accessed and manipulated effectively. We'll cover some fundamental data structures in Python.

## Explanation

### What are Data Structures?

Data structures are collections or organizations of data that enable efficient access and modifications. In Python, there are several built-in data structures such as lists, tuples, dictionaries, sets, and more.

#### 1. Lists
A list is an ordered collection of items which can be of mixed types. Lists are mutable, meaning you can change their content.

python
# Creating a list
my_list = [1, 2, 3, 'apple', 'banana']

# Accessing elements
print(my_list[0])  # Output: 1

# Modifying elements
my_list[1] = 'orange'
print(my_list)  # Output: [1, 'orange', 3, 'apple', 'banana']


#### 2. Tuples
A tuple is similar to a list but immutable (cannot be changed after creation). Tuples are often used for data that should not change.

python
# Creating a tuple
my_tuple = (1, 2, 3)

# Accessing elements
print(my_tuple[0])  # Output: 1

# Trying to modify an element (will raise an error)
# my_tuple[1] = 'orange'


#### 3. Dictionaries
A dictionary is a collection of key-value pairs. Dictionaries are mutable and allow for fast data retrieval.

python
# Creating a dictionary
my_dict = {'name': 'Alice', 'age': 25}

# Accessing elements by key
print(my_dict['name'])  # Output: Alice

# Modifying elements
my_dict['age'] = 26
print(my_dict)  # Output: {'name': 'Alice', 'age': 26}


#### 4. Sets
A set is an unordered collection of unique items. Sets are mutable and are useful for operations like unions, intersections, and differences.

python
# Creating a set
my_set = {1, 2, 3, 3}  # Duplicate values are automatically removed
print(my_set)  # Output: {1, 2, 3}

# Adding an element
my_set.add(4)
print(my_set)  # Output: {1, 2, 3, 4}


## Examples

1. **List Example**
   python
   fruits = ['apple', 'banana', 'cherry']
   print("Original list:", fruits)

   fruits.append('date')  # Add an item to the end of the list
   print("Updated list:", fruits)
   

2. **Tuple Example**
   python
   coordinates = (10, 20)
   print("Coordinates:", coordinates)

   # Accessing elements
   x, y = coordinates
   print("x:", x, "y:", y)
   

3. **Dictionary Example**
   python
   student_info = {'name': 'Bob', 'age': 22, 'major': 'Math'}
   print("Student Info:", student_info)

   # Adding a new key-value pair
   student_info['gpa'] = 3.5
   print("Updated Student Info:", student_info)
   

4. **Set Example**
   python
   colors = {'red', 'green', 'blue'}
   print("Colors:", colors)

   colors.add('yellow')
   print("Updated Colors:", colors)
   

## Exercises

1. Create a list of five favorite fruits and print the list.
2. Convert the list into a tuple and print it.
3. Create a dictionary with keys as student names and values as their grades. Add three entries and print the dictionary.
4. Create a set of unique numbers from 1 to 5 and add the number 6 to the set. Print the updated set.

## Quiz

1. What is the difference between lists and tuples?
2. How do you access elements in a dictionary?
3. What operation can be performed on sets that cannot be performed on lists or tuples?

## Homework

1. Write a Python program that takes user input to create a list of three numbers, sorts the list, and prints the sorted list.
2. Create a dictionary where keys are employee IDs and values are employee names. Add five entries and write a function that accepts an employee ID and returns the corresponding name.

## Correct Python Code

Here is the correct code for the exercises:

1. **List Creation**
   python
   fruits = ['apple', 'banana', 'cherry']
   print(fruits)
   

2. **Tuple Conversion**
   python
   fruit_tuple = tuple(fruits)
   print(fruit_tuple)
   

3. **Dictionary Creation**
   python
   student_grades = {'Alice': 90, 'Bob': 85, 'Charlie': 78}
   print(student_grades)
   

4. **Set Creation and Modification**
   python
   unique_numbers = {1, 2, 3, 4, 5}
   unique_numbers.add(6)
   print(unique_numbers)
   

This completes our lesson on Data Structures in Python. Practice regularly to become more comfortable with these essential tools for organizing your data!