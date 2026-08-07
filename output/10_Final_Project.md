# Python Final Project: Building a Simple To-Do List Application

## Explanation

In this final project, we will create a simple to-do list application using Python. This project will help you practice basic concepts such as functions, lists, loops, and user input.

A to-do list is a tool used to keep track of tasks or activities that need to be completed. It's a great way to stay organized and manage your time effectively. For this project, we'll create a simple console-based to-do list application where users can add, view, update, and delete items from their list.

## Examples

Let's start by writing some example code snippets that demonstrate the basic functionality of our to-do list application.

### Adding Items

python
# Initialize an empty list to store tasks
tasks = []

# Function to add a task
def add_task(task):
    tasks.append(task)
    print(f"Task added: {task}")

# Example usage
add_task("Buy groceries")


### Viewing Tasks

python
# Function to view all tasks
def view_tasks():
    if not tasks:
        print("No tasks found.")
    else:
        for index, task in enumerate(tasks):
            print(f"{index + 1}: {task}")

# Example usage
view_tasks()


### Updating Tasks

python
# Function to update a task
def update_task(index, new_task):
    if 0 <= index < len(tasks):
        tasks[index] = new_task
        print(f"Task updated: {new_task}")
    else:
        print("Invalid task index.")

# Example usage
update_task(0, "Buy fresh groceries")


### Deleting Tasks

python
# Function to delete a task
def delete_task(index):
    if 0 <= index < len(tasks):
        removed_task = tasks.pop(index)
        print(f"Task deleted: {removed_task}")
    else:
        print("Invalid task index.")

# Example usage
delete_task(0)


## Exercises

1. **Add a function to clear all tasks**:
   - Create a function `clear_tasks()` that removes all items from the `tasks` list and prints "All tasks cleared."

2. **Modify the `add_task()` function**:
   - Update the `add_task()` function to add multiple tasks at once if the user enters a comma-separated list of tasks.

3. **Add error handling for invalid inputs**:
   - Modify the `view_tasks()`, `update_task()`, and `delete_task()` functions to handle cases where the task index is out of range or negative.

## Quiz

1. What is the purpose of the `tasks` list in our to-do list application?
2. How do you add a new task to the `tasks` list using the provided code?
3. Write the Python code to delete all tasks from the `tasks` list.
4. What will happen if you try to update or delete a task with an index that is out of range?

## Homework

Create a complete to-do list application based on what you've learned in this lesson. Your application should include:

- Functions for adding, viewing, updating, deleting, and clearing tasks.
- Proper error handling for invalid inputs.
- A user-friendly interface where users can interact with the to-do list using simple commands.

Here is a template to get you started:

python
# Initialize an empty list to store tasks
tasks = []

# Add your functions here

def main():
    while True:
        print("\nOptions:")
        print("1. Add task")
        print("2. View tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Clear all tasks")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            # Add task code here
            pass
        elif choice == '2':
            # View tasks code here
            pass
        elif choice == '3':
            # Update task code here
            pass
        elif choice == '4':
            # Delete task code here
            pass
        elif choice == '5':
            # Clear all tasks code here
            pass
        elif choice == '6':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


Implement the missing parts of the `main()` function and any other required functions to create a fully functional to-do list application.

Good luck, and have fun with your project!