from storage import student, save_data,load_data
from admin_config import ADMIN_USERNAME, ADMIN_PIN

def sign_up():
    student_id = input("Enter student id: ")
    pin = input("Enter pin: ")
    student[student_id] = {
        "pin" : pin
    }
    save_data()
    return "Account created successfully"


def sign_in_student():
    load_data()
    student_id = (input("Enter student id: "))

    while True:
        if student_id not in student:
            return "Account does not exist"
        
        else:
            pin = input("Enter 4 digit pin: ")

            if pin != student[student_id]["pin"]:
                return "Incorrect pin, try again!"
            

            else:
                return "Signed In Successfully"
            
def sign_in_administrator():
    admin_id = input("Enter admin id: ")
    if admin_id == ADMIN_USERNAME:
        
        admin_pin = input("Enter 4 digit pin: ")
        if admin_pin == ADMIN_PIN:
            return "Logged in successfully"
        
        else:
            return "Invalid Pin"
    
    else:
        return "Invalid ID"


