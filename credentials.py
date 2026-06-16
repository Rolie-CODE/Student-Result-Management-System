from storage import student, save_data,load_data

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

