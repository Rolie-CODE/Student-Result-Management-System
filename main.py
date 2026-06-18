from menu import *
from credentials import *

first_menu()
request = input("")

while True:

    if request == "1":
        sign_up()
        print ("Account created successfully")

    elif request == "2":
        sign_in_menu()
        request = input("")

        if request == "1":
            sign_in_administrator()
            print("Signed in successfully")

        elif request == "2":
            sign_in_student()
            print("Student signed in successfully")

        elif request == "3":
            break

    elif request == "3":
        print("Thank you for using the Royal Student Management System")
        break

    
#hello