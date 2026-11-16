"""
    This program allows students to find their perfect roommate
    The program presents the user with potential roommates based on name and major
"""
from time import time
import random 

#Student class to hold the main attributes
class Student:

    def __init__(self, name, major, classification,_id):
        """
        Creating the self instance
        """
        self.name = name
        self.major = major
        self.classificaiton = classification
        self._id = random.randint(1000,5000)
    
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

        newAccount = [name, major, classification,id]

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
            if newAccount["id"] == studentDatabase["id"]:
                continue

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

#Student Database, using a list for easier traversal and accessibility
studentDatabase = [
    {"name": "Eddy", "major": "Computer Science", "classification": "Senior", "id": 1267},
    {"name": "Jeremiah", "major": "Business", "classification": "Freshman", "id": 4356},
    {"name": "Maya", "major": "Criminal Justice", "classification": "Sophomore", "id": 8790},
]

def menu():
        menu_choice = 0
        
        print ("Welcome to the CMRC Room-mate matching system")
        print("If you want to create an account, press 1")
        print("If you want to view the list of potential roommmates, press 2")

        menu_choice = int(input("What option do you want to pick: "))

        if (menu_choice == 1):
            Student.accountCreation()
        elif(menu_choice == 2):
            print(studentDatabase)
        elif(menu_choice == 3):
            print("Rank them")

#Creating an object
newStudent = Student("","","",0000)
newStudent = Matching()

menu()