## Lesson: 07_Files_and_Exceptions

### Introduction

In this lesson, we'll learn how to work with files in Python and how to handle exceptions that may occur during file operations. We'll cover reading from and writing to files, handling different types of errors, and using try-except blocks to make our code more robust.

### Explanation

#### Reading from a File

To read the contents of a file in Python, you can use the `open()` function along with the `read()`, `readline()`, or `readlines()` methods. The `with` statement is also used to ensure that the file is properly closed after its suite finishes.

python
# Open and read from a file
with open('example.txt', 'r') as file:
    content = file.read()
    print(content)


#### Writing to a File

To write data to a file, you can use the `write()` or `writelines()` methods. The mode `'w'` opens the file for writing and will overwrite any existing content.

python
# Write to a file
with open('example.txt', 'w') as file:
    file.write("Hello, world!")


#### Handling Exceptions

Exceptions are errors that occur during execution. To handle exceptions, you can use `try`, `except`, `else`, and `finally` blocks.

python
# Handle exceptions when working with files
try:
    with open('nonexistent_file.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("The file was not found.")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print(content)
finally:
    print("Finished trying to read the file.")


### Examples

1. **Reading a File Line by Line**

python
with open('example.txt', 'r') as file:
    for line in file:
        print(line.strip())


2. **Writing Multiple Lines**

python
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open('example.txt', 'w') as file:
    file.writelines(lines)


### Exercises

1. Write a Python script that reads the contents of `data.txt` and prints each line prefixed with its line number.
2. Create a Python program that appends text to an existing file called `log.txt`.
3. Modify the code from example 2 to handle exceptions that may occur if `log.txt` does not exist.

### Quiz

1. What mode should you use in `open()` when you want to append data to a file?
   - A) 'r'
   - B) 'w'
   - C) 'a'

2. Which block is used to handle exceptions that may occur during file operations?
   - A) if
   - B) try
   - C) while

3. What does the `finally` block do in a try-except-finally structure?
   - A) Executes only if no exception was raised.
   - B) Always executes, regardless of whether an exception was raised or not.
   - C) Executed when a specific exception is caught.

### Homework

1. Write a Python program that reads a file named `grades.txt` containing student grades separated by spaces on each line. Calculate and print the average grade for each student.
2. Create a script that copies the contents of one file to another, handling any potential exceptions that may occur during the process.

### Correct Python Code

#### Exercise 1 Solution

python
with open('data.txt', 'r') as file:
    lines = file.readlines()
    for i, line in enumerate(lines):
        print(f"{i+1}: {line.strip()}")


#### Exercise 2 Solution

python
try:
    with open('log.txt', 'a') as file:
        file.write("New log entry.\n")
except Exception as e:
    print(f"An error occurred: {e}")


#### Homework 1 Solution

python
def calculate_average_grades(filename):
    try:
        with open(filename, 'r') as file:
            for line in file:
                grades = list(map(float, line.split()))
                average = sum(grades) / len(grades)
                print(f"Average grade: {average}")
    except FileNotFoundError:
        print("The file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

calculate_average_grades('grades.txt')


#### Homework 2 Solution

python
def copy_file(src, dest):
    try:
        with open(src, 'r') as src_file, open(dest, 'w') as dest_file:
            dest_file.write(src_file.read())
    except FileNotFoundError:
        print("One or both of the files were not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

copy_file('source.txt', 'destination.txt')


Congratulations on completing this lesson! You should now be comfortable reading from and writing to files in Python, handling exceptions, and using try-except blocks to make your code more robust.