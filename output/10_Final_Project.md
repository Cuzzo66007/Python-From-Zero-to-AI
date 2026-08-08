# Lesson 10: Final Project - Building a Simple Text-Based Adventure Game

## Introduction

Congratulations! You've made it to the final lesson of our Python course. In this project, you will create a simple text-based adventure game using Python. This project will help you apply all the concepts you've learned in the previous lessons, including loops, conditionals, functions, and file handling.

## Explanation

A text-based adventure game is an interactive fiction game where players navigate through a world by typing commands. The game describes what they see, hear, and experience based on the choices they make.

Here's a step-by-step guide to building your own simple text-based adventure game:

1. **Define the Game World**: Create a map of the game world with different locations.
2. **Create Player Movement**: Allow the player to move between locations.
3. **Add Descriptions**: Provide descriptions for each location.
4. **Implement Choices**: Let the player make choices that affect the story.
5. **End the Game**: Define how the game ends based on the player's actions.

## Examples

Let's start with a simple example of defining locations and allowing movement between them:

```python
# Define the game world
locations = {
    "town": "You are in the middle of a small town.",
    "forest": "You are deep in a dense forest.",
    "castle": "You have reached an ancient castle."
}

# Player's starting location
current_location = "town"

# Game loop
while True:
    print(locations[current_location])
    
    # Get player input
    move = input("Where do you want to go? (north/east/south/west): ").lower()
    
    if move == "north":
        current_location = "castle"
    elif move == "south":
        current_location = "forest"
    else:
        print("You can't go that way.")
```

## Exercises

1. **Extend the Game World**: Add more locations to the game world and connect them with different directions.
2. **Add Descriptions**: Write detailed descriptions for each location.
3. **Implement Choices**: Allow the player to make choices at certain points in the game.

## Quiz

1. What is a text-based adventure game?
   - A game where players navigate through a world by typing commands.
   - A game played on a computer screen with graphics.
   - A game played with physical controllers.

2. Which Python construct allows you to create an endless loop until a specific condition is met?
   - `while True`
   - `for i in range()`
   - `if statement`

3. How do you get input from the player in Python?
   - `input("Your prompt here")`
   - `print("Your message here")`
   - `raw_input("Your prompt here")` (only available in Python 2)

## Homework

Create a simple text-based adventure game with at least three locations and allow the player to make choices that lead to different endings. Here's an example of what your homework might look like:

```python
# Define the game world
locations = {
    "forest": "You are deep in a dense forest. There is a path leading north.",
    "river": "You have reached a river. You can cross it or follow it downstream.",
    "village": "You have arrived at a small village."
}

# Player's starting location
current_location = "forest"

# Game loop
while True:
    print(locations[current_location])
    
    # Get player input
    if current_location == "forest":
        move = input("Do you want to go north (n) or stay in the forest (s)? ").lower()
        if move == "n":
            current_location = "river"
        elif move == "s":
            print("You decide to stay and enjoy the peace.")
            break
    elif current_location == "river":
        move = input("Do you want to cross the river (c) or follow it downstream (d)? ").lower()
        if move == "c":
            current_location = "village"
        elif move == "d":
            print("You follow the river and find a hidden treasure!")
            break
    elif current_location == "village":
        print("The village people welcome you warmly. You have completed your adventure.")
        break

print("Thank you for playing!")
```

## Conclusion

Congratulations on completing this final project! You now have a working text-based adventure game that demonstrates the use of loops, conditionals, and functions in Python. Feel free to expand upon your game by adding more locations, descriptions, and choices to make it even more engaging.

Remember, practice makes perfect. Keep coding and creating amazing projects!

Happy coding!