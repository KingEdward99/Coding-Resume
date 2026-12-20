/*
    This program allows the user to add, delete, show and search a student records

    Student recrods include the following information:
    - Student Name
    - Student ID
    - Student GPA
    - Student Major

    The program will use linked lists to store the student information
*/
#include <iostream>
#include <string>
using namespace std;

//Functions for our program
class nodeType {
    public: 
        string info; // store the first name
        nodeType *link; // pointer to the next node

};     

class StudentRecord {
    private:
        nodeType *first, *last; // pointers to the first and last nodes
    public:
        StudentRecord () {
            first = NULL;
            last = NULL;
        }
        void createRecords(string& name); //initialize the records
        void transversingRecords(); // transversing the records
        void addRecord(); // add a record
        void deleteRecord(string& name); // delete a record
        void printRecords(); // print the records
        bool searchRecord(); // search for a record
};

int main () {

    StudentRecord Students; // create a student record object
    string name;
    int choice = 0;
    //Introducing different program options 
    cout << "Welcome to the Student Record Program" << endl;
    cout << "Please select an option from the following: " << endl;
    cout << "1. Add a student record" << endl;
    cout << "2. Delete a student record" << endl;
    cout << "3. Search for a student record" << endl;
    cout << "4. Print all student records" << endl;
    cout << "5. Exit the program" << endl;
    cin >> choice; // get the user's choice

    while (choice != 5) {
        if (choice == 1)
        {
            cout << "Enter the name of the student: " << endl;
            cout << "Enter 'done' when you are finished entering names" << endl;
            cin >> name;

            while(name != "done") {
                Students.createRecords(name);
                cin >> name;
            }

            cout << endl;
            cout << "The student names are: " << endl;
            Students.printRecords();
        }
        else if (choice == 2)
        {
            Students.deleteRecord(name);
        }
        else if (choice == 3)
        {
            Students.searchRecord();
        }
        else if (choice == 4)
        {
            Students.printRecords();
        }
        else if (choice == 5)
        {
            cout << "Exiting the program" << endl;
        }
    cout << "What else do you want to do ?" << endl;
    cin >> choice;
    }
    
}

void StudentRecord::createRecords(string& name) { 
    nodeType *current; // pointer to create a new node
    nodeType *trailCurrent; // pointer to trail the current node
    nodeType *newNode; // pointer to create a new node
    

    bool found; // boolean to check if the name is found

    newNode = new nodeType; // create a new node
    newNode -> info = name; // set the info of the new node
    newNode -> link = NULL; // set the link of the new node to NULL

    if(first == NULL) {
        first = newNode;
        last = newNode;
    } else {
        current = first; 
        found = false; 

        while (current != NULL && !found) {
            if (current->info >= name) {
                found = true;
            } else {
                trailCurrent = current;
                current = current->link;
            }
        }
        
        if(current == first) {
            newNode->link = first;
            first = newNode;
        } 
        else {
            trailCurrent->link = newNode;
            newNode->link = current;
            if(current == NULL) {
                last = newNode;
            }
        }
    }
}

void StudentRecord::printRecords() {
    nodeType *current = first; // pointer to traverse the list
    while(current != NULL) {
        cout << current->info << " ";
        current = current->link;
    }
    cout << endl; 
}

void StudentRecord::transversingRecords() {
    nodeType *current; // pointer to traverse the list
    //current = head;  set current to point to the first node
    while (current != NULL) {
        cout << current->info << " ";
        current = current->link;
    }
}

void StudentRecord::deleteRecord(string& name) {
    nodeType *current, *trailCurrent, *first, *last; // pointers to delete a node
    bool found;  
    

    if (first == NULL) {
        cout << "Cannot delete from an empty list" << endl;
    }
    else 
    {
        current = first;
        found = false;

        while(current  != NULL && !found) {
            if (current->info == name) {
                found = true;
            } else {
                trailCurrent = current;
                current = current->link;
            }
        }
        if(current == NULL ) {
            cout << "The name to be deleted is not in the list" << endl;
        }
        else if (current -> info == name) {
            if (first == current) {
                first = first->link;
                if (first == NULL) {
                    last = NULL;
                }
                delete current;
            } else {
                trailCurrent->link = current->link;
                if (current == last) {
                    last = trailCurrent;
                }
                delete current;
            }
            
        }
        else {
                cout << "The name to be deleted is not in the list" << endl;
        }

    }
}

bool StudentRecord::searchRecord() {
    nodeType *current; // pointer to traverse the list
    nodeType *first, *last;
    bool found; 
    string name; 
    cout << "Enter the name you want to search for: " << endl;
    cin >> name;
    if (first == NULL) {
        cout << "Cannot search an empty list" << endl;
    }
    else 
    {
        current = first;
        found = false;

        while(current  != NULL && !found) {
            if (current->info == name) {
                found = true;
            } else {
                current = current->link;
            }
        }
        if (found) {
            cout << "The name is in the list" << endl;
        } else {
            cout << "The name is not in the list" << endl;
        }
    }
    return found;
}