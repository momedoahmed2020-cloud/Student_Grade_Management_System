# Student Grade Management System

## 1. Project Description

I developed this Student Grade Management System using Python. It helps users manage student information and keep track of their grades.

The program allows users to add students, enter grades, display and search for student records, calculate averages, sort students and save their information in a file.

While working on this project, I used classes, objects and inheritance to organise the code. I also used file handling so that student records can be saved and loaded again.

## 2. Objectives

The main aims of my project are to:

- Create a program that stores student information and grades.
- Allow users to add students and enter their grades.
- Calculate each student's average.
- Check that grades are within the accepted range of 0 to 100.
- Sort students according to their average grades.
- Save student records and load them when the program starts.
- Use Python classes and functions to organise the program.

## 3. System Features

The program includes the following features:

- **Add Students:** Add a new student with their name, ID and other details.
- **Enter Grades:** Add grades for students and check that they are between 0 and 100.
- **Display Students:** Show the saved student information and grades.
- **Search Students:** Find a student using their ID.
- **Calculate Averages:** Calculate the average grade for each student.
- **Sort Students:** Arrange students from the lowest average to the highest.
- **Save Records:** Save student information in a file.
- **Load Records:** Load previously saved student information when the program starts.
- **Handle Errors:** Deal with invalid grades and situations where a file cannot be found.

## 4. Technologies Used

I used the following tools and technologies:

- **Python:** The programming language used to develop the system.
- **Visual Studio Code:** Used to write and run the Python code.
- **GitHub:** Used to store the project and track changes.
- **Git:** Used to commit and manage updates to the project.
- **unittest:** Used to test the main functions of the program.
- **JSON:** Used to store student records in a structured format.
- **LabEx Linux Simulator:** Used to practise running Python code in a Linux terminal.

## 5. Code Breakdown

### 5.1 Student Class

The `Student.py` file contains the main student classes.

**Student**

This is the base class. It stores the following information:

- `name` – The student's name.
- `student_id` – The student's identification number.
- `__grades` – A private list used to store the student's grades.

The class also contains the following methods:

- `add_grades()` – Adds a grade to the student's record after checking that it is between 0 and 100.
- `get_grades()` – Returns a copy of the student's grades.
- `calculate_average()` – Calculates the student's average grade.
- `calculate_grade()` – Returns the student's average grade by calling `calculate_average()`.
- `display_info()` – Displays the student's information, grades and average.

### 5.2 Student Subclasses

Two subclasses are used to represent different student categories.

The Student class is the base class used for regular students, while UndergraduateStudent and GraduateStudent extend it with additional information.

**UndergraduateStudent**

This class inherits from `Student` and has an additional attribute:

- `major` – The student's academic major.

**GraduateStudent**

This class also inherits from `Student` and has an additional attribute:

- `program_title` – The name of the graduate programme.

Both subclasses use the common attributes and methods from the base `Student` class.

The project also demonstrates polymorphism through the display_info() method. Both UndergraduateStudent and GraduateStudent override this method to display their specific information while using the common display functionality from the base Student class.

### 5.3 File Handling

The program uses Python's built-in `json` module to save and retrieve student records. The JSON-formatted data is stored in a file named `students.txt`.

Two main functions are used:

- `save_students(students, filename=DATA_FILE)` – Converts student information and grades into JSON format and saves them to the specified file.
- `read_students(filename=DATA_FILE)` – Reads the saved JSON data and recreates the appropriate student objects.

The program uses `students.txt` as its default data file through the `DATA_FILE` variable.

When the application starts, the `main()` function automatically calls `read_students()` to load previously saved records from the default `students.txt` file. 

This allows users to continue working with existing student records without having to enter them again. If the file does not exist, the application starts with an empty student list.

The application also handles file-related errors, including missing files, invalid JSON data and problems accessing the file. If the file cannot be read, the application returns an empty student list.

### 5.4 Student Management Functions

The application includes several functions to manage student records:

- `find_student()` – Finds a student using their ID.
- `add_student()` – Adds a new student to the system.
- `add_student_grades()` – Adds grades to an existing student's record.
- `display_students()` – Displays all registered students.
- `search_student()` – Searches for and displays a student's information.
- `calculate_student_average()` – Calculates an individual student's average grade.
- `Grades_sort(students)` – Returns a new list of students sorted by their average grades in ascending order.
- `sort_students()` – Displays students in sorted order.

### 5.5 Main Program and Menu

The `main()` function runs the application and displays the menu.

The menu has eight options:

1. Add a student.
2. Add grades.
3. Display all students.
4. Search for a student.
5. Calculate student average.
6. Sort students by average.
7. Save student records.
8. Exit.

Each option allows the user to perform a different operation. Student records can be saved using the save option.

The application also automatically saves student records when the user selects the exit option.

## 6. Project Structure and File Descriptions

The project contains the following main files:

- `Student.py` – Contains the main Python application, including the Student classes, subclasses, file-handling functions, student management functions and main menu.
- `test_student.py` – Contains the nine unit tests used to check different parts of the program.
- `students_demo.txt` – Contains example student records.
- `requirements.txt` – Lists the external packages needed for the project. No additional packages are currently required.
- `.gitignore` – Lists files and folders that should not be uploaded to GitHub.
- `README.md` – Explains the project, how to run it and how it was tested.
- `screenshots/` – Contains screenshots showing the project and test results.

## 7. Installation and Setup Instructions


### Step 1: Clone the Repository

Open a terminal and enter:

```bash
git clone https://github.com/momedoahmed2020-cloud/Student_Grade_Management_System.git
```

### Step 2: Open the Project Directory

```bash
cd Student_Grade_Management_System
```

### Step 3: Check the Python Version

```bash
python --version
```

Python 3 is required to run the application.

No additional packages need to be installed because the application uses Python's built-in modules.

## 8. Running the Application

After downloading the project, follow these steps to start the program.

Open a terminal in the project directory and run:

```bash
python Student.py
```

For Linux environments, use:

```bash
python3 Student.py
```

The application menu will appear, allowing the user to enter a number to select an operation.

## 9. User Guide and Program Operations

When the program starts, a menu appears with different options. Enter the number of the option you want to use and follow the instructions shown on the screen.

### Adding a Student

1. Select option 1.
2. Enter the student's name and ID.
3. Choose the student category.
4. Enter the major or programme title when requested.

### Entering Grades

1. Select option 2.
2. Enter the student's ID.
3. Enter the grades.
4. The program checks the grades before accepting them.

### Displaying Students

Select option 3 to view all registered students.

### Searching for a Student

Select option 4 and enter the student's ID.

### Calculating an Average

Select option 5 and enter the student's ID to calculate their average.

### Sorting Students

Select option 6 to display students sorted by their average grades in ascending order.

### Saving Records

Select option 7 to save student information and grades.

## 10. Unit Testing and Test Results

The test file is called `test_student.py` and contains nine unit tests.

The tests check:

- Calculating a student's average.
- Rejecting invalid grades.
- Handling students with no grades.
- Saving and reading student records.
- Handling a missing file.
- Sorting students by average grade in ascending order.
- Keeping the original order when averages are equal.
- Sorting an empty student list.
- Sorting a list containing only one student.

To run the tests, open a terminal in the project directory and enter:

```bash
python -m unittest discover -v
```

For Linux environments, use:

```bash
python3 -m unittest discover -v
```

All nine tests passed during my local test run, with no failures or errors.

## 11. Linux Terminal Testing and Deployment Preparation

The project was tested in a Linux environment using the LabEx Linux simulator with Python 3.10.12.

As part of the Linux testing process, I created and executed a Python file named `Student.py` to demonstrate that the student information and grade calculations could run successfully in a Linux terminal.

The following steps were completed:

### Step 1: Open the Linux Environment
- Open the LabEx Linux simulator.
- Start the terminal.

### Step 2: Check the Python Version

```bash
python3 --version
```

### Step 3: Create the Python File

```bash
nano Student.py
```

### Step 4: Check Python Compilation

```bash
python3 -m py_compile Student.py
```

### Step 5: Run the Program

```bash
python3 Student.py
```

### Step 6: Verify the Output

The program successfully displayed:
- Student name and ID.
- Student grades.
- Calculated average.
- Final grade.

This test demonstrated that a Python program displaying student information and calculating grades could be compiled and executed successfully in the LabEx Linux environment. 

It provided practical experience with Python execution and basic testing in a Linux terminal.


## 12. Screenshots

The screenshots below show the program's menu, its main operations, saving student records, the unit test results and testing in the LabEx Linux terminal.

### 12.1 Main Application Menu

<img width="777" height="376" alt="main_menu png" src="https://raw.githubusercontent.com/momedoahmed2020-cloud/Student_Grade_Management_System/refs/heads/main/screenshots/main_menu.png.png" />

### 12.2 Adding a Student

<img width="427" height="448" alt="add_student png" src="https://github.com/user-attachments/assets/02b724c8-4a9c-4ed6-a0e6-8a251a250245" />

### 12.3 Entering Student Grades

<img width="467" height="733" alt="Add grades png" src="https://github.com/user-attachments/assets/f2fd2571-d885-4798-875f-c66c9ce7a82e" />

<img width="422" height="732" alt="Add grades png (2)" src="https://github.com/user-attachments/assets/8375a6e3-1f98-44bd-9e9b-72c78715ae18" />


### 12.4 Displaying Student Records

<img width="421" height="696" alt="Display Students png" src="https://github.com/user-attachments/assets/b1efe14d-1143-433c-af05-bd9ae8fce4c5" />

### 12.5 Calculating Student Averages

<img width="426" height="336" alt="calculate_average png" src="https://github.com/user-attachments/assets/b75095ba-d7ea-4b0c-8723-8553c8c8aef3" />

### 12.6 Sorting Students

<img width="526" height="440" alt="sort_students png" src="https://github.com/user-attachments/assets/e4959ab5-cf9c-4a60-b457-9e29fc89db8f" />

### 12.7 Saving Student Records

<img width="700" alt="Saving student records" src="https://raw.githubusercontent.com/momedoahmed2020-cloud/Student_Grade_Management_System/refs/heads/main/screenshots/save_students.png.png" />


<img width="700" alt="Student records saved successfully" src="https://raw.githubusercontent.com/momedoahmed2020-cloud/Student_Grade_Management_System/refs/heads/main/screenshots/Save_Successful.png.png" />


### 12.8 Successful Unit Tests

<img width="1067" height="347" alt="unit_tests_passed png" src="https://raw.githubusercontent.com/momedoahmed2020-cloud/Student_Grade_Management_System/refs/heads/main/screenshots/unit_tests_passed.png.png" />

### 12.9 Linux Terminal Testing

<img width="992" height="634" alt="labex_linux png" src="https://github.com/user-attachments/assets/f5b98e95-27ab-41eb-9cb5-cb38ad5540e9" />

## 13. Contributors

**Mohamed Ahmed** – Developer of the project.

## 14. License

No open-source licence has been specified for this project.


## 15. GitHub Repository

The complete project, including the Python source code, unit tests and screenshots, is available on GitHub:

[Student Grade Management System](https://github.com/momedoahmed2020-cloud/Student_Grade_Management_System/blob/main/README.md)

