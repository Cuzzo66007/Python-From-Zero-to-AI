# Lesson 08: Introduction to Automation with Python

## Overview

In this lesson, you will learn the basics of using Python to automate repetitive tasks. You will explore how to write scripts that can perform actions like file manipulation, web scraping, and sending emails.

## Explanation

**Automation** refers to the process of creating scripts or programs that carry out tasks automatically without manual intervention. Python is an excellent tool for automation due to its simplicity, wide range of libraries, and extensive community support.

### Key Concepts

- **Libraries**: Python has numerous libraries that simplify various tasks. For example, `os` and `shutil` for file operations, `requests` for web scraping, and `smtplib` for sending emails.
- **File Handling**: Ability to read from and write to files using Python's built-in functions or third-party libraries.
- **Web Scraping**: Extracting information from websites using HTTP requests and parsing HTML content.
- **Sending Emails**: Automating the process of sending emails through SMTP servers.

## Examples

### Example 1: File Manipulation

python
import os

# Create a new directory if it doesn't exist
directory = 'new_folder'
if not os.path.exists(directory):
    os.makedirs(directory)

# Copy a file to the new directory
file_to_copy = 'example.txt'
shutil.copy(file_to_copy, directory)


### Example 2: Web Scraping

python
import requests
from bs4 import BeautifulSoup

url = 'https://example.com'
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
title = soup.title.string

print(f"Title of the webpage is: {title}")


### Example 3: Sending Emails

python
import smtplib
from email.mime.text import MIMEText

sender_email = "your_email@example.com"
receiver_email = "receiver_email@example.com"
password = "your_password"

message = MIMEText("Hello, this is a test email sent from Python.")
message['From'] = sender_email
message['To'] = receiver_email
message['Subject'] = "Test Email"

server = smtplib.SMTP('smtp.example.com', 587)
server.starttls()
server.login(sender_email, password)

server.sendmail(sender_email, receiver_email, message.as_string())
server.quit()


## Exercises

1. Write a Python script to copy all `.txt` files from one directory to another.
2. Create a simple web scraper that extracts the headers (h1, h2) from any given webpage.
3. Write a Python script that sends an email with an attachment.

## Quiz

**Question 1**: What is the purpose of the `requests` library in Python?

- A) File manipulation
- B) Web scraping
- C) Sending emails
- D) Database management

**Answer**: B) Web scraping

**Question 2**: How do you send an email using Python?

- A) Using the `email` module and SMTP server
- B) Directly through the web browser
- C) Through a command line tool
- D) None of the above

**Answer**: A) Using the `email` module and SMTP server

## Homework

1. Create a script that reads a text file, counts the number of words, and writes the count to another file.
2. Develop a web scraper that extracts all links from a given webpage.
3. Automate the process of backing up important files by copying them to an external drive.