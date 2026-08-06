# Beginner-Friendly Python Lesson: Understanding Resources in Python

## Introduction
In this lesson, we will explore how to manage and utilize resources effectively in Python. Managing resources is crucial for writing efficient and maintainable code. We'll cover basic concepts like file handling, which is a common task when dealing with external data.

## Explanation

### File Handling
File handling is the process of reading from or writing to files on your computer. Python provides built-in functions to handle files easily. The most commonly used functions are `open()`, `read()`, `write()`, and `close()`.

#### Opening a File
To open a file, you use the `open()` function, which takes two parameters: the file path and the mode (e.g., 'r' for reading, 'w' for writing).

python
# Open a file in read mode
file = open('example.txt', 'r')


#### Reading from a File
Once a file is opened, you can read its contents using methods like `read()`, `readline()`, or `readlines()`.

python
# Read the entire content of the file
content = file.read()
print(content)


#### Writing to a File
To write to a file, open it in 'w' mode (write mode). If the file already exists, its contents will be overwritten.

python
# Open a file in write mode and write some content
file = open('example.txt', 'w')
file.write("Hello, world!")


#### Closing a File
It's important to close the file after you're done with it. You can do this using the `close()` method or by using a context manager (`with` statement), which automatically closes the file.

python
# Using the with statement to handle files
with open('example.txt', 'r') as file:
    content = file.read()
    print(content)


## Examples

### Example 1: Reading from a File
Create a text file named `data.txt` with some sample data. Then, read and print its contents.

python
# Read from data.txt
with open('data.txt', 'r') as file:
    data = file.read()
    print(data)


### Example 2: Writing to a File
Write some text to a new file named `output.txt`.

python
# Write to output.txt
with open('output.txt', 'w') as file:
    file.write("This is a sample text.")


## Exercises

1. Create a new Python script and write code to read from a file named `info.txt` and print its contents.
2. Write a function that takes a filename and writes "Hello, [filename]!" to that file.
3. Modify the previous exercise so that it appends the text instead of overwriting.

## Quiz

1. What mode should you use to open a file for reading?
   - A) 'w'
   - B) 'r'
   - C) 'a'

2. Which method is used to close a file in Python?
   - A) `close()`
   - B) `end()`
   - C) `finish()`

3. What does the `with` statement do when working with files?
   - A) It opens the file but does not close it.
   - B) It automatically manages opening and closing of the file.
   - C) It writes to the file without reading.

## Homework

1. Write a Python script that reads a text file named `students.txt` containing names of students, one per line. The script should count how many students are listed and print this number.
2. Create a function that takes two filenames as arguments: one for reading and one for writing. The function should read from the first file, reverse each line, and write it to the second file.

## Correct Python Code

Here is the correct code for some of the exercises:

python
# Exercise 1
with open('info.txt', 'r') as file:
    content = file.read()
    print(content)

# Exercise 2
def write_to_file(filename, text):
    with open(filename, 'w') as file:
        file.write(text)

write_to_file('example.txt', "Hello, example.txt!")

# Exercise 3 (modified)
def append_to_file(filename, text):
    with open(filename, 'a') as file:
        file.write(text + '\n')

append_to_file('example.txt', "Appended text.")


## Conclusion
This lesson has covered the basics of file handling in Python. You now know how to open, read, write, and close files using both manual methods and context managers. Practice these concepts by working on the exercises and homework to reinforce your understanding.