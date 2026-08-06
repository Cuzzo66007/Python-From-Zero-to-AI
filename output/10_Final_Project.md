# Final Project: Building Your First Python Application

## Overview
Congratulations on reaching the final project of this Python course! In this comprehensive lesson, you'll build a simple but functional application that combines all the skills you've learned so far. This project will help solidify your understanding of basic concepts and prepare you for more advanced topics.

### Goals:
- Understand how to structure a simple Python application.
- Practice file handling, loops, conditionals, functions, and error handling.
- Apply what you've learned in a practical scenario.

## Project Description
You are tasked with creating a **Personal Finance Tracker**. This application will allow users to log their income, expenses, and view their net balance.

### Features:
1. **Add Income**
2. **Add Expense**
3. **View Balance**

## Explanation

### 1. Setting Up the Environment
Before you start coding, ensure you have Python installed on your machine. You can download it from [python.org](https://www.python.org/downloads/).

### 2. File Structure
Organize your project as follows:

finance_tracker/
│
├── finance_app.py
└── data/
    └── transactions.txt


- **transactions.txt**: This file will store the income and expenses.

### 3. Main Functionality
Let's break down the main functionalities:

#### a. Adding Income/Expense
Users should be able to input their income or expense, along with a description.

python
def add_transaction(description, amount):
    with open('data/transactions.txt', 'a') as file:
        file.write(f"{description},{amount}\n")


#### b. Viewing Balance
The application should calculate the net balance by reading from `transactions.txt`.

python
def view_balance():
    income = 0
    expense = 0
    with open('data/transactions.txt', 'r') as file:
        for line in file:
            description, amount = line.strip().split(',')
            if float(amount) > 0:
                income += float(amount)
            else:
                expense -= float(amount)
    net_balance = income - expense
    print(f"Income: ${income:.2f}, Expenses: ${expense:.2f}, Net Balance: ${net_balance:.2f}")


### 4. User Interaction
Create a simple menu to interact with the user.

python
def main():
    while True:
        print("\nPersonal Finance Tracker")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            description = input("Enter income description: ")
            amount = float(input("Enter income amount: "))
            add_transaction(description, amount)
        elif choice == '2':
            description = input("Enter expense description: ")
            amount = -float(input("Enter expense amount (negative value): "))
            add_transaction(description, amount)
        elif choice == '3':
            view_balance()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")


## Exercises

1. **Enhance the Error Handling**: Modify the `add_transaction` function to handle cases where the input amount is not a valid number.
2. **Add Transaction Type**: Introduce a field for specifying whether the transaction is an income or expense when adding a new entry.

## Quiz

1. What does the 'with' statement do in Python?
   - A) Opens a file without closing it
   - B) Automatically handles file opening and closing
   - C) Reads only text files
2. How can you modify the `view_balance` function to display each transaction separately?
3. Why is error handling important when dealing with user input?

## Homework

1. **Expand Functionality**: Add a feature to delete transactions.
2. **User Authentication**: Implement a simple authentication system so that different users have their own separate data files.

## Correct Python Code

Here is the complete `finance_app.py` code for your reference:

python
def add_transaction(description, amount):
    with open('data/transactions.txt', 'a') as file:
        file.write(f"{description},{amount}\n")

def view_balance():
    income = 0
    expense = 0
    with open('data/transactions.txt', 'r') as file:
        for line in file:
            description, amount = line.strip().split(',')
            if float(amount) > 0:
                income += float(amount)
            else:
                expense -= float(amount)
    net_balance = income - expense
    print(f"Income: ${income:.2f}, Expenses: ${expense:.2f}, Net Balance: ${net_balance:.2f}")

def main():
    while True:
        print("\nPersonal Finance Tracker")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            description = input("Enter income description: ")
            amount = float(input("Enter income amount: "))
            add_transaction(description, amount)
        elif choice == '2':
            description = input("Enter expense description: ")
            amount = -float(input("Enter expense amount (negative value): "))
            add_transaction(description, amount)
        elif choice == '3':
            view_balance()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()


That's it! You've completed your first Python application. Remember, practice is key to becoming proficient in programming. Feel free to enhance and expand this project based on your own ideas!