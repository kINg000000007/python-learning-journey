# Welcome to Python Learning Journey! 🐍
# This file contains examples of various Python concepts

# ==========================================
# 1. BASIC SYNTAX AND VARIABLES
# ==========================================

print("Hello, Python World! 🌍")

# Variables and data types
name = "Python Learner"
age = 25
height = 5.8
is_student = True

print(f"My name is {name}, I'm {age} years old, {height} feet tall, and I'm a student: {is_student}")

# ==========================================
# 2. LISTS, TUPLES, AND DICTIONARIES
# ==========================================

# Lists (mutable)
fruits = ["apple", "banana", "orange"]
fruits.append("grape")
print(f"Fruits: {fruits}")

# Tuples (immutable)
coordinates = (10, 20)
print(f"Coordinates: {coordinates}")

# Dictionaries
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(f"Person: {person}")

# ==========================================
# 3. CONTROL FLOW
# ==========================================

# If-else statements
temperature = 75
if temperature > 80:
    print("It's hot!")
elif temperature > 60:
    print("It's nice!")
else:
    print("It's cold!")

# Loops
print("\nCounting from 1 to 5:")
for i in range(1, 6):
    print(i, end=" ")
print()

# While loop
print("\nCounting down from 5:")
count = 5
while count > 0:
    print(count, end=" ")
    count -= 1
print()

# ==========================================
# 4. FUNCTIONS
# ==========================================

def greet(name):
    """This function greets a person"""
    return f"Hello, {name}! 👋"

def calculate_area(length, width):
    """Calculate area of a rectangle"""
    return length * width

# Using functions
print(greet("Python Learner"))
print(f"Area of rectangle (5x3): {calculate_area(5, 3)}")

# ==========================================
# 5. LIST COMPREHENSIONS
# ==========================================

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# Filter even numbers
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers: {even_numbers}")

# ==========================================
# 6. ERROR HANDLING
# ==========================================

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero!"
    except TypeError:
        return "Please provide numbers!"

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")

# ==========================================
# 7. WORKING WITH FILES
# ==========================================

# Writing to a file
with open("sample.txt", "w") as file:
    file.write("Hello from Python!\n")
    file.write("This is a sample file.")

# Reading from a file
try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print(f"\nFile content:\n{content}")
except FileNotFoundError:
    print("File not found!")

# ==========================================
# 8. CLASSES AND OBJECTS
# ==========================================

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"
    
    def start_engine(self):
        return "Vroom! 🚗"

# Creating objects
my_car = Car("Toyota", "Camry", 2020)
print(f"\nMy car: {my_car.display_info()}")
print(f"Starting engine: {my_car.start_engine()}")

# ==========================================
# 9. MODULES AND IMPORTS
# ==========================================

import math
import random
from datetime import datetime

# Using math module
print(f"\nSquare root of 16: {math.sqrt(16)}")
print(f"Pi: {math.pi}")

# Using random module
print(f"Random number (1-10): {random.randint(1, 10)}")

# Using datetime
current_time = datetime.now()
print(f"Current time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")

# ==========================================
# 10. PRACTICAL EXAMPLE: TODO LIST
# ==========================================

class TodoList:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})
        print(f"Added task: {task}")
    
    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            print(f"Completed: {self.tasks[index]['task']}")
        else:
            print("Invalid task index!")
    
    def show_tasks(self):
        if not self.tasks:
            print("No tasks!")
            return
        
        print("\n📋 TODO LIST:")
        for i, task in enumerate(self.tasks):
            status = "✅" if task["completed"] else "⏳"
            print(f"{i+1}. {status} {task['task']}")

# Using the TodoList
todo = TodoList()
todo.add_task("Learn Python basics")
todo.add_task("Practice coding")
todo.add_task("Build a project")
todo.complete_task(0)
todo.show_tasks()

print("\n🎉 Congratulations! You've completed the Python basics tour!")
print("Next steps:")
print("1. Practice these concepts")
print("2. Try building small projects")
print("3. Explore the installed packages (numpy, pandas, flask, etc.)")
print("4. Check out Jupyter notebooks for interactive learning")
