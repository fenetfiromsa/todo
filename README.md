OOP-Based Todo App (CLI)
 Overview

This project is a simple yet functional Command Line Todo application built using Object-Oriented Programming (OOP) in Python.
It allows users to manage their daily tasks directly from the terminal, with all data safely stored in a local JSON file so nothing is lost when the program is closed.

The main focus of this project is to demonstrate clean OOP design, file handling, and JSON serialization/deserialization without using any external databases.

 Features

Add new todo tasks

View all saved tasks in a clear format

Update task titles and mark tasks as completed or not completed

Delete tasks using their unique ID

Automatically saves all data to a local JSON file 

Reloads all tasks when the program restarts

How to Run the Application

Clone this repository to your local machine

Open a terminal and navigate to the project directory

Run the following command:

python todoapp.py


The application will start and display a menu where you can manage your todos interactively.

 How Data Persistence Works

Each task is represented as an object in the program.
When the app saves data, these objects are converted into a JSON-friendly format and written to todos.json.
When the app starts again, the JSON data is read and converted back into task objects, ensuring all previously created tasks are restored.

Technologies Used

Python

Object-Oriented Programming (OOP)

JSON for local data storage

Command Line Interface (CLI)
