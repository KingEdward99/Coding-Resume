# Design Specification: CMRC Room-mate Matching System

## 1. Introduction
This document describes the technical design and architecture for the CMRC Room-mate Matching System.

## 2. System Architecture
The system was designed using an Object-Oriented approach in Python. 

The architecture is centered around two primary classes, which separates the data model from the application logic:

    "Student" Class: A data class that encapsulates all information and validation rules for a single student profile.

    "Matcher" Class: A service class that contains the core business logic, manages the collection of all student profiles, and performs the matching calculation

## 3. Class & Data Model Design
Both classes are separated into the following variables and functions

### 3.1 Class "Student"

**name**: string
- The first name of the student (e.g Jane, Joe, Bob)

**major**: string
- The major of the student (e.g. Computer Science, Nursing, Business)

**classification**: string
- The classification of the student (e.g.Freshman, Sophomore, Junior, Senior)

**id**: integer
- The student's ID

**init()**
- The intitializer of the student's object

**get_id()**
- A safe way to get the student's ID

**repr()**
- Information about the student
 
### 3.2 Class "Matcher"

**student_database: list (Student)**
- Database that holds the student's information as objects within a list

**create_account_interactively()**
- Function that allows the user to create an account

**find_matches()**
- Function that ranks the best matches for the user

**view_all_students()**
- Allows the user to see all the students within the app

**score_to_description()**
- Converts the numerical match score to a simple description, "High", "Medium", or "Low"

**main_menu()**
- Allows the user to interact with the application as a CLI

## 4. Algorithm Design
The pseudocode logic behind matching the users and other students, which results in O(n) time
    
    Function find_matches(user_student, student):
    
    //Initialize a score for this specific pair
    SET match_points TO 0
    
    // Compare majors
    IF student1.major is equal to student2.major 
    THEN INCREMENT match_points by 1 
    END IF
    
    // Compare classification
    IF user_student.classification is equal to student.classification
    THEN INCREMENT match_points by 1
    END IF
    
    //Determine the match level based on the final score
    IF match_points is equal to 2
    THEN RETURN “High”
    
    IF match_points is equal to 1
    THEN RETURN "Medium"

    ELSE
    RETURN "Low"