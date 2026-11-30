# Student Record and Academic Management System

## 📌 Project Overview

The **Student Record and Academic Management System** is a simple console-based Python application designed to manage student academic information.

The system allows users to add student records, display records, search for students, calculate average marks, and determine grades.

This project is developed as part of **Computational Thinking and Basic Programming – Unit 1**.

## 🎯 Objectives

* Store student information systematically.
* Manage student academic records.
* Calculate average marks.
* Determine student grades.
* Search student records easily.
* Practice Python programming concepts such as variables, data types, functions, conditional statements, loops, lists, and dictionaries.

## ⚙️ Features

The application provides the following menu options:

1. **Add Student**

   * Enter roll number
   * Enter student name
   * Enter department
   * Enter semester
   * Enter attendance percentage
   * Enter subject marks

2. **Display Student Records**

   * Displays all stored student records.
   * Shows average marks and grade.

3. **Search Student**

   * Search using roll number or student name.
   * Displays complete student details.

4. **Calculate Average Marks**

   * Calculates the average of the student's subject marks.

5. **Display Grade**

   * Calculates and displays the student's grade based on average marks.

6. **Exit**

   * Safely exits the application.

## 🛠️ Technologies Used

* **Python 3**
* Console / Terminal
* Lists
* Dictionaries
* Functions
* Conditional Statements
* Loops
* Exception Handling

## 📁 Project Structure

```text
Student-Management-System/
│
├── student_management.py
└── README.md
```

## ▶️ How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

Check the installation using:

```bash
python --version
```

### 2. Download or Clone the Repository

Clone the GitHub repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Then open the project folder.

### 3. Run the Program

Execute:

```bash
python student_management.py
```

The main menu will appear in the terminal.

## 📋 Sample Menu

```text
===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====
1. Add Student
2. Display Student Records
3. Search Student
4. Calculate Average Marks
5. Display Grade
6. Exit

Enter your choice (1-6):
```

## 🧮 Grade Calculation

The system calculates grades according to the student's average marks:

| Average Marks | Grade |
| ------------- | ----- |
| 90–100        | A+    |
| 80–89         | A     |
| 70–79         | B     |
| 60–69         | C     |
| 50–59         | D     |
| 40–49         | E     |
| Below 40      | F     |

## 🔒 Input Validation

The program performs basic validation to improve reliability:

* Duplicate roll numbers are not accepted.
* Marks must be between 0 and 100.
* Attendance must be between 0 and 100.
* Number of subjects must be greater than zero.
* Invalid numerical input is handled using error messages.
* Invalid menu choices are rejected.

## 🧪 Testing

The program can be tested using:

* **Normal test cases** – valid student information.
* **Boundary test cases** – marks such as 0 and 100.
* **Invalid input tests** – letters where numbers are expected.
* **Duplicate record tests** – entering an existing roll number.
* **Search tests** – searching using valid and invalid student details.

## 📚 Learning Outcomes

Through this project, the following programming concepts are practiced:

* Problem understanding
* Algorithm design
* Pseudocode
* Flowcharts
* Python variables and data types
* Lists and dictionaries
* Functions
* Conditional statements
* Loops
* Input and output
* Error handling
* Testing and debugging
* Basic software development methodology

## 👨‍💻 Project

**Project:** Student Record and Academic Management System
**Language:** Python
**Type:** Console-Based Application
**Course:** Computational Thinking and Basic Programming
