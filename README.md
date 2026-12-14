# Advanced University Course Registration System

**EECE2140 – Final Project**

## Group Members

- **Angel Guillen Flores – Student 1**  
  Email: guillenflores.a@northeastern.edu
- **Alex Alvarado Pinto – Student 2**  
  Email: alvaradopinto.a@northeastern.edu

## Project Overview

The Advanced University Course Registration System is an interactive, menu-driven Python application that simulates a university registration system. It allows students to view available courses, search and filter courses, view their academic information, and register for or drop courses.

The system enforces academic registration requirements while automatically updating student records, registered credits, enrollment counts, and available seats.

## Technologies Used

- Python 3
- Python standard library
- Dataclasses
- Lists and dictionaries
- Conditional statements and loops
- Functions and input validation
- String manipulation
- Object-oriented programming
- Git and GitHub

## Individual Contributions

### Student 1 – Angel Guillen Flores

**Part 1: Course and Student Information Management (Tasks 1–3)**

**Task 1 – Display Available Courses**
- Implemented a formatted table displaying course information.
- Automatically calculated remaining seats based on enrollment and capacity.
- Added FULL markers for courses that reached maximum capacity.
- Displayed course schedules and prerequisites.

**Task 2 – Manage Student Information**
- Implemented student lookup using unique student IDs.
- Validated student IDs before allowing registration operations.
- Displayed student information, completed courses, registered courses, and total registered credits.
- Implemented case-insensitive ID matching.

**Task 3 – Search and Filter Courses**
- Implemented course searches by course ID and name.
- Supported partial and case-insensitive searches.
- Added filters for available seats, credit hours, and meeting days.
- Allowed users to combine multiple search filters.

Primary file: `catalog.py`

### Student 2 – Alex Alvarado Pinto

**Part 2: Course Registration and Academic Rules (Tasks 4–7)**

**Task 4 – Register for a Course**
- Implemented course registration and validation of academic requirements.
- Prevented students from registering for nonexistent, completed, duplicate, or full courses.
- Enforced the maximum limit of 13 registered credits.
- Integrated prerequisite and scheduling conflict checks.
- Implemented error messages that display multiple registration violations when applicable.
- Updated both student and course records after successful registration.

**Task 5 – Check Course Prerequisites**
- Implemented a function that verifies whether a student has completed all required prerequisites.
- Supported courses with no prerequisites, one prerequisite, or multiple prerequisites.
- Prevented registration when any required prerequisite was missing.

**Task 6 – Detect Scheduling Conflicts**
- Implemented a function that converts course meeting times into minutes since midnight.
- Detected overlapping meeting times on the same day.
- Allowed back-to-back courses without treating them as scheduling conflicts.
- Allowed courses with overlapping times on different days.

**Task 7 – Drop a Registered Course**
- Verified that a student was registered for a course before allowing them to drop it.
- Removed dropped courses from the student's registration record.
- Updated the student's total registered credits and the course's enrollment count.
- Made freed seats immediately available.
- Ensured dropped courses were not added to completed courses.

Primary file: `registration.py`

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Main menu and integration of the system's functionality |
| `models.py` | Course and Student dataclasses |
| `catalog.py` | Course and student management, searching, and filtering |
| `registration.py` | Registration, prerequisites, scheduling conflicts, and dropping courses |
| `sample_data.py` | Sample courses and student records |
| `README.md` | Project documentation and reflection |

## Additional Features

Beyond the basic requirements, our system includes:

- Formatted course tables with full-course indicators.
- Partial and case-insensitive course searches.
- Multiple simultaneous search filters.
- Support for multiple course prerequisites.
- Multiple error messages for rejected registrations.
- Accurate handling of back-to-back courses.
- Case-insensitive student and course ID validation.
- Automatic updates to enrollment and credit information.

## Project Reflection

Throughout this project, we applied the Python programming concepts learned in EECE2140 to develop a functional university course registration system. We divided the project into two main sections so that each group member could focus on different responsibilities while maintaining a consistent structure.

Angel focused on managing and displaying course and student information, while Alex focused on implementing registration operations and enforcing academic requirements. Using shared dataclasses allowed the different sections of the program to work with the same data structures.

One of the main challenges was handling edge cases, such as registering for a full course, exceeding the credit limit, missing prerequisites, detecting overlapping schedules, and dropping courses that a student was not registered for. These situations demonstrated the importance of input validation, conditional statements, and maintaining consistent information across multiple objects.

This project helped us strengthen our understanding of Python, modular programming, problem-solving, and software development. It also demonstrated the importance of communication and teamwork when developing different components of the same application.

Overall, we developed a university course registration system that combines course management, student management, searching, filtering, and academic registration rules into one interactive application.
