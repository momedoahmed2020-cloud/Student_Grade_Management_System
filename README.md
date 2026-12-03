# Student Grade Management System

## 1. Project Description

The Student Grade Management System is a Python-based application developed to manage student information and academic grades.

The system allows users to register students, enter grades, display and search student records, calculate average grades, sort students and save records for future use.

The application uses Object-Oriented Programming (OOP), inheritance, encapsulation and file handling to organise and manage student records.

## 2. Objectives

- Develop an application to manage student information and academic grades.
- Apply Object-Oriented Programming concepts in a practical project.
- Use inheritance to support different student categories.
- Validate student grades to ensure they are between 0 and 100.
- Calculate and sort student average grades.
- Implement file handling to save and retrieve student records.
- Test the application to verify its functionality.
- Deploy and verify the application on a Raspberry Pi.

## 3. System Features

- Register different student categories.
- Add and validate student grades (0–100).
- Display all student records.
- Search for students using their student ID.
- Calculate student average grades.
- Sort students according to their average grades in ascending order.
- Save student records to a file.
- Retrieve previously saved student records.
- Handle invalid inputs and missing files.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Git | Version control |
| GitHub | Remote repository and project backup |
| Raspberry Pi | Target deployment platform |
| unittest | Software testing |

## 5. Code Breakdown

### 5.1 Student Class

The `student.py` file contains the student classes.

**Student Class**

The base class contains the following attributes:

- `name` – Student's name.
- `student_id` – Student identification.
- `__grades` – Private list containing student grades.

Main methods:

- `add_grades()` – Adds grades to a student.
- `get_grades()` – Retrieves student grades.
- `calculate_average()` – Calculates the average grade.
- `display_info()` – Displays student information.

### 5.2 Student Subclasses

The system uses inheritance to support different student categories.

**UndergraduateStudent**

Inherits from `Student` and includes an additional attribute:

- `major` – Student's academic major.

**GraduateStudent**

Inherits from `Student` and includes an additional attribute:

- `program_title` – Graduate programme title.

Both subclasses inherit common student information and behaviour from the `Student` class.

### 5.3 File Handling

The system uses JSON to store and retrieve student records.

The main file-handling functions are:

- `save_students(students, filename)` – Saves student information and grades.
- `read_students(filename)` – Reads saved records and recreates the appropriate student objects.

The system handles missing files by returning an empty list.

### 5.4 Student Management Functions

The application includes functions for managing student records:

- `find_student()` – Searches for a student using their ID.
- `add_student()` – Registers a new student.
- `add_student_grades()` – Adds grades to an existing student.
- `display_students()` – Displays registered students.
- `search_student()` – Searches and displays a student record.
- `calculate_student_average()` – Calculates an individual student's average.
- `Grades_sort(students)` – Sorts students according to their average grades.
- `sort_students()` – Displays the sorted student records.

### 5.5 Main Program and Menu

The `main()` function controls the application and displays the interactive menu.

The menu contains eight options:

1. Add a student.
2. Add grades.
3. Display all students.
4. Search for a student.
5. Calculate student average.
6. Sort students by average.
7. Save student records.
8. Exit.

The application also saves student records when the user exits.

### 5.6 Testing

The `test_student.py` file contains five unit tests using Python's `unittest` framework.

The tests cover:

- Average calculation with valid grades.
- Rejection of invalid grades.
- Average calculation when a student has no grades.
- Saving and reading student records.
- Handling a missing file.

## 6. Project Structure

The project repository contains the following files:

```text
Student_Grade_Management_System/
│
├── student.py
├── test_student.py
├── requirements.txt
├── students_demo.txt
├── hello.py
├── Yosso.ipynb
├── .gitignore
└── README.md
```

The `students.txt` file is created when student records are saved.

## 7. Installation Instructions

**Step 1: Clone the repository**

Open the terminal and execute:

```bash
git clone https://github.com/momedoahmed2020-cloud/Student_Grade_Management_System.git
```

**Step 2: Navigate to the project directory**

```bash
cd Student_Grade_Management_System
```

**Step 3: Check Python installation**

```bash
python --version
```

Python 3 is required to run the application.

No additional third-party packages are required because the application uses Python standard-library modules.

## 8. How to Run the Program

Open the terminal inside the project directory and execute:

```bash
python student.py
```

The main menu will appear and allow the user to select the required operation.

## 9. Usage Examples

### Adding a Student

1. Select option 1.
2. Enter the student's name and ID.
3. Select the student category.
4. Enter the major or programme title if required.

### Entering Grades

1. Select option 2.
2. Enter the student's ID.
3. Enter the required grades.

The system validates the grades before accepting them.

### Displaying Student Records

Select option 3 to display all registered students.

### Searching for a Student

Select option 4 and enter the student's ID.

### Calculating the Average

Select option 5 and enter the student's ID.

### Sorting Students

Select option 6 to display students sorted by average grades in ascending order.

### Saving Records

Select option 7 to save student information and grades.

## 10. Testing

The project uses Python's built-in `unittest` framework.

To execute the tests, run:

```bash
python -m unittest -v test_student
```

The tests verify the main student operations, grade validation, average calculations and file handling.

The completed local test run passed all five tests.

## 11. Linux Terminal Testing and Deployment Preparation

The Student Grade Management System was tested using a Linux terminal environment through LabEx.

The following steps describe how to prepare the Linux environment, access the project and verify the application's operation.

**Step 1: Prepare the Raspberry Pi**

- Install Raspberry Pi OS.
- Connect the Raspberry Pi to a network.
- Open the terminal.

**Step 2: Check the Installed Tools**

```bash
python3 --version
git --version
```

**Step 3: Clone the GitHub Repository**

```bash
git clone https://github.com/momedoahmed2020-cloud/Student_Grade_Management_System.git
```

**Step 4: Navigate to the Project Directory**

```bash
cd Student_Grade_Management_System
```

**Step 5: Run the Application**

```bash
python3 student.py
```

**Step 6: Execute the Unit Tests**

```bash
python3 -m unittest -v test_student
```

**Step 7: Verify System Operation**

Verify that the application can:

- Register different student categories.
- Enter and validate grades.
- Display and search student records.
- Calculate student averages.
- Sort student records.
- Save and retrieve student information.
- Handle missing files correctly.

The application must be tested on the physical Raspberry Pi to verify its operation under the target operating conditions.

## 12. Screenshots

Screenshots are included to demonstrate the application and its testing process.

The screenshots include:

- Main application menu.
- Adding a student.
- Entering student grades.
- Displaying student records.
- Calculating student averages.
- Sorting student records.
- Successful unit test execution.
- Linux terminal execution and application testing using LabEx.

Screenshots are stored in a project folder named `screenshots/` and linked below when available.

## 13. Contributors

**Mohamed Ahmed** – Developer.

## 14. License

No open-source license has been specified for this project.
