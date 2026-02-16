# Python Data Structures Lab: Student Data Management System

## What is this project?

This is a beginner-friendly lab to help you learn about Python data structures. You'll build a simple system to manage student information using lists, tuples, sets, and other Python tools. By the end, you'll understand how to store, filter, and process data efficiently.

## What you'll learn

- How to use lists and tuples to store data
- List comprehensions for filtering data quickly
- Generator expressions for handling large amounts of data without using too much memory
- Sets for keeping track of unique items
- How to organize your code into different files (modules)

## Before you start

You need:
- Python installed on your computer (version 3.6 or higher)
- Basic knowledge of Python (like variables, loops, and functions)

## Getting started

### Step 1: Get the code

1. Download or clone this project to your computer.
2. Open a terminal and go to the project folder. Use the cd command to navigate to the folder.

### Step 2: Set up the environment

1. Install the required tools. Run pipenv install in your terminal.
2. Activate the virtual environment. Run pipenv shell in your terminal.

### Step 3: Run the tests

To check if everything is working, run the tests. Use pytest -x in your terminal.

## Project structure

- lib/ - The main code files
  - student_data.py - Stores student information
  - filters.py - Functions to filter students
  - data_processing.py - Functions to format and display data
  - set_operations.py - Functions using sets
  - data_generator.py - Functions to generate data
- testing/ - Test files to check your code

## Tasks to complete

Follow these steps to build the system. Each step builds on the last.

### Task 1: Set up student data

In lib/student_data.py, you'll see a list of students. Each student is a tuple with an ID, name, and major. You can change the data if you want.

### Task 2: Filter students by major

In lib/filters.py, complete the filter_students_by_major function. It should take a list of students and a major, and return only the students in that major. Use a list comprehension.

### Task 3: Format student data

In lib/data_processing.py, complete the format_student_data function. It should take one student (a tuple) and return a string like: ID: 101 | Name: Alice Johnson | Major: Computer Science

### Task 4: Display all students

In lib/data_processing.py, complete the display_students function. It should loop through all students and print each one's formatted data using the function from Task 3.

### Task 5: Find unique majors

In lib/set_operations.py, complete the unique_majors function. It should take a list of students and return a set of all unique majors.

### Task 6: Create a generator for students by major

In lib/data_generator.py, complete the student_generator function. It should return a generator that yields students of a specific major.

## Testing your code

After each task, run the tests to see if your code works. Use pytest -x in your terminal.

If a test fails, check the error message and fix your code.

## Tips

- Read the comments in the code files for hints.
- Start with small changes and test often.
- If you're stuck, look at Python documentation for lists, tuples, sets, etc.
- Use print statements to see what your code is doing.

## What next?

Once you finish all tasks, you'll have a working student data system. You can add more features like searching by name or adding new students. This will help you in real projects where you need to manage data.

## Contributing

If you find issues or want to improve this lab, check the CONTRIBUTING.md file for how to help.