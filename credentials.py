from storage import student

def sign_up():
    student_id = input("Enter student id: ")
    pin = input("Enter pin: ")
    student[student_id] = {
        "pin" : pin
    }
    print("Account created successfully")


def sign_in_student():
    student_id = input("Enter student id: ")

    while True:
        if student_id != student[student_id]:
            print("Account does not exist")
            break
        
        else:
            pin = input("Enter 4 digit pin: ")

            if pin != student_id[student_id]["pin"]:
                print("Incorrect pin, try again!")
                continue

            else:
                print("Signed In Successfully")

