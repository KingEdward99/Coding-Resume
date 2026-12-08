"""
    This program allows students to find their perfect roommate
    The program presents the user with potential roommates based on name and major
"""
from multiprocessing import Value
import random 

#Student database 
studentDatabase = [
    {"name": "Eddy", "major": "Computer Science", "classification": "Senior"},
    {"name": "Jeremiah", "major": "Business", "classification": "Freshman"},
    {"name": "Maya", "major": "Criminal Justice", "classification": "Sophomore"},
]
#Student class to hold the main attributes
class Student:

    def __init__(self, name, major, classification):
        """
        Creating the self instance
        """
        self.name = name
        self.major = major
        self.classificaiton = classification
    
    def accountCreation():
        """
        Creating an account and inserting it into the database
        """

        #Having the user enter their info
        print("Welcome to the CMRC Room-mate. We will help you find the ideal roommate.")
        name = input("Please enter your first name: ")
        major = input("Please enter your major: ")
        classification = input("Please enter your classification: ")

        #Making sure the classification is the correct one
        proper_classification = ["Freshman", "Sophomore", "Junior", "Senior"]

        while classification not in proper_classification:
            raise ValueError (
            f"{classification} is not a valid choice. \n "
            "Please pick either Freshman, Sophomore, Junior, or Senior"
        )

        #Making sure the major is the correct one
        proper_major = ["Computer Science", "Nursing", "Business", "Criminal Justice"]
        while major not in proper_major:
            raise ValueError (
            f"{major} is not a valid choice. \n "
            "Please pick either Computer Science, Nursing, Business, or Criminal Justice"
        )

        newAccount = [name, major, classification]

        studentDatabase.append(newAccount)

class Matching:
    #scratch algorithm 
    newAccount = Student.accountCreation()

    def scratch_match(newAccount,studentDatabase):
        potential_matches = []
        for students in studentDatabase:
            """
                New algorithm to match the users together
            """

            score = 0 
            if newAccount["major"] == studentDatabase["major"]:
                score += 1
            if newAccount["classification"] == studentDatabase["classification"]:
                score += 1
        
        potential_matches.append({"name":studentDatabase["name"], "score":score})
        
        return sorted(potential_matches, key = lambda x: x['score'], reverse = True)

    def matching_level():
        """
            Calculates the matching level between two students 
            Returns 'High', 'Medium' or 'Low'
        """
        student1 = Student("","","",0000)
        
        match = 0
        for i in range(studentDatabase):
            if student1.major == studentDatabase[(4*i)+1]:
                match += 1
            if student1.classificaiton == studentDatabase[(4*i)+3]:
                match += 1
        
        if match == 2:
            return "High"
        elif match == 1:
            return "Medium"
        else:
            return "Low"


def menu():
    while True:
        print("Welcome to the CMRC Roommate Matching System")
        print("If you want to create an account, press 1")
        print("If you want to view the list of potential roommates, press 2")
        print("If you want to exit the program, press -1")

        try:
            menu_choice = int(input("What option do you want to pick"))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if(menu_choice == 1):
            Student.accountCreation()
        elif(menu_choice == 2):
            print(studentDatabase)
        elif(menu_choice == 3):
            print("Rank them")
        elif(menu_choice == -1):
            print("Ending the program")
            break
        else:
            print("Invalid option. Please choose either -1, 1, 2, or 3")

#Creating an object
newStudent = Student("","","")
newStudent = Matching()

menu()