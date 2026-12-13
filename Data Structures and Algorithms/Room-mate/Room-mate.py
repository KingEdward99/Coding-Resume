import random

# CLASS 1: The Student Class (Data and Validation)
class Student:
    """
    Represents a single student profile. This class is responsible for
    holding student data and validating it upon creation.
    """
    
    VALID_CLASSIFICATIONS = ["Freshman", "Sophomore", "Junior", "Senior"]
    VALID_MAJORS = ["Computer Science", "Nursing", "Business", "Criminal Justice"]
    
    def __init__(self, name, major, classification):
        # --- Validation Logic ---
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty.")
        if major not in self.VALID_MAJORS:
            raise ValueError(f"'{major}' is not a valid major.")
        if classification not in self.VALID_CLASSIFICATIONS:
            raise ValueError(f"'{classification}' is not a valid classification.")
        
        # --- Attribute Assignment ---
        self.name = name.strip()
        self.major = major
        self.classification = classification
        self._id = random.randint(1000, 9999) # The ID is private and auto-generated

    def get_id(self):
        """A public method to safely get the private ID."""
        return self._id
    
    def __repr__(self):
        """A developer-friendly representation of the object."""
        return f"Student(ID: {self._id}, Name: {self.name})"

# CLASS 2: The Matcher Class (Application Logic)
class Matcher:
    """
    The main application engine. It manages the collection of Student objects
    and contains the matching logic.
    """

    def __init__(self):

        # The database stores a list of Student objects.
        self._student_database = [
            Student("Eddy", "Computer Science", "Senior"),
            Student("Jeremiah", "Business", "Freshman"),
            Student("Maya", "Criminal Justice", "Sophomore"),
        ]
        
    def create_account_interactively(self):
        """Creates a new Student object via user input and adds it to the database."""
        print("\n--- Create New Student Profile ---")
        while True:
            name = input("Please enter your first name: ")
            major = input(f"Please enter your major ({', '.join(Student.VALID_MAJORS)}): ")
            classification = input(f"Please enter your classification ({', '.join(Student.VALID_CLASSIFICATIONS)}): ")

            try:
                # The Student's __init__ method will automatically handle validation.
                new_student = Student(name, major, classification)
                self._student_database.append(new_student)
                print(f"\nAccount created successfully for {new_student.name} with ID {new_student.get_id()}!")
                return new_student
            except ValueError as e:
                # This catches the validation error raised from the Student class
                print(f"\nError: {e}\nPlease try again.\n")

    def find_matches(self, current_user):
        """Finds matches for a given student."""
        potential_matches = []

        for student_in_db in self._student_database:
            #Using object methods and attributes (.get_id(), .major)
            if current_user.get_id() == student_in_db.get_id():
                continue

            score = 0
            if current_user.major == student_in_db.major:
                score += 1
            
            if current_user.classification == student_in_db.classification:
                score += 1

            potential_matches.append({"name": student_in_db.name, "score": score})

        return sorted(potential_matches, key=lambda x: x['score'], reverse=True)

    def view_all_students(self):

        """Prints details for all students in the database."""
        print("\n---All the students ---")

        for student in self._student_database:
            print(f"- Name: {student.name}, Major: {student.major}, Classification: {student.classification}")

# ====================================================================
# Main Application Flow 
# ====================================================================

def score_to_description(score):
    if score == 2: 
        return "High"
    
    if score == 1: 
        return "Medium"
    
    return "Low"

 

def main_menu():
    application = Matcher()
    current_user = None # This variable holds a Student object

    while True:
        print("\n===== CMRC Roommate Matching System =====")
        #menu options
        
        print("Press 1 to create a new account\n ")
        print("Press 2 to view everyone looking for a roommate\n")
        print("Press 3 to find a potential match\n")
        print("Press 4 to exit")

        choice = input("Please select an option: ")

        if choice == '1':
            current_user = application.create_account_interactively()
        elif choice == '2':
            application.view_all_students()
        elif choice == '3':
            if current_user:
                matches = application.find_matches(current_user)
                
                print(f"\n--- Top Matches for {current_user.name} ---")

                for match in matches:
                    description = score_to_description(match['score'])
                    print(f"  - Name: {match['name']}, Match Level: {description}")

            else:
                print("\nError: Please create an account (Option 1) first.")
        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

# --- Starting the program---
if __name__ == "__main__":
    main_menu()