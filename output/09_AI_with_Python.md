# Lesson: Introduction to AI with Python

## Overview

Artificial Intelligence (AI) is an exciting field that involves the development of intelligent machines capable of performing tasks that typically require human intelligence. This lesson will introduce you to basic concepts in AI using Python, one of the most popular programming languages for machine learning and data science.

## Explanation

### What is AI?

AI refers to the simulation of human intelligence in machines that are programmed to think and learn like humans. It includes various techniques such as:

- **Machine Learning**: The ability of a machine to automatically improve its performance on a task by learning from data.
- **Deep Learning**: A subset of machine learning that uses neural networks with many layers to model complex patterns in data.

### Why Python?

Python is a powerful programming language for AI and data science because it has:

- A simple and readable syntax
- A vast ecosystem of libraries (e.g., TensorFlow, PyTorch, Scikit-learn)
- An active community

## Examples

Let's start with a basic example using Python to perform machine learning. We'll use the popular `scikit-learn` library to build a simple linear regression model.

python
# Import necessary libraries
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Generate some sample data
np.random.seed(0)
X = 2 * np.random.rand(100, 1)  # 100 samples, 1 feature
y = 4 + 3 * X + np.random.randn(100, 1)  # Linear relationship with noise

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a linear regression model
model = LinearRegression()

# Train the model on the training data
model.fit(X_train, y_train)

# Make predictions on the test data
y_pred = model.predict(X_test)

# Evaluate the model's performance
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")


### Explanation:

1. **Data Generation**: We generate some synthetic data with a linear relationship.
2. **Train-Test Split**: We split the data into training and testing sets to evaluate the model's performance on unseen data.
3. **Model Creation and Training**: We create a linear regression model and train it on the training data.
4. **Prediction and Evaluation**: We make predictions on the test data and evaluate the model using Mean Squared Error (MSE).

## Exercises

1. **Modify the Data Generation**: Change the relationship between `X` and `y` to be quadratic (e.g., `y = 4 + 3 * X^2 + noise`). How does this affect the linear regression model?
2. **Feature Engineering**: Add a new feature to `X`, such as `X^2`. Re-run the model with the additional feature. What impact does it have on the performance?

## Quiz

1. What is the purpose of train-test splitting in machine learning?
   - A) To make the data more linear
   - B) To evaluate the model's performance on unseen data
   - C) To increase the complexity of the model
   - D) To reduce overfitting

2. Which library in Python is commonly used for deep learning?
   - A) NumPy
   - B) Pandas
   - C) TensorFlow
   - D) Scikit-learn

3. What does MSE (Mean Squared Error) measure?
   - A) The accuracy of the model
   - B) The difference between predicted and actual values
   - C) The complexity of the model
   - D) The speed of the model

## Homework

1. **Implement a Decision Tree Model**: Use `scikit-learn` to implement a decision tree classifier on the Iris dataset (available in `sklearn.datasets`). Evaluate its performance using accuracy and confusion matrix.
2. **Explore Deep Learning with Keras**: Build a simple neural network for a classification task using TensorFlow's Keras API. Experiment with different architectures (e.g., adding more layers or changing activation functions).

By completing this lesson, you'll have a foundational understanding of AI concepts using Python and be ready to explore more advanced topics in machine learning and data science.